from __future__ import annotations

import asyncio
from datetime import datetime, timezone

from .config import load_cache, load_config, save_cache
from .deduper import screen_and_validate
from .exporter import export_all, touch_heartbeat
from .models import Stats
from .parser import parse_link
from .sources import collect_all


async def async_main() -> Stats:
    stats = Stats()
    config = load_config()
    settings = config.get("settings", {})

    print(f"[main] start at {datetime.now(timezone.utc).isoformat()}")

    # 1) Collect raw links
    raw_links = await collect_all(config)
    stats.fetched = len(raw_links)
    print(f"[main] fetched {stats.fetched} raw links")

    # 2) Parse
    parsed = []
    for link in raw_links:
        # Infer source heuristically (prefix of link)
        src = "aggregated"
        c = parse_link(link, source=src)
        if c:
            parsed.append(c)
    print(f"[main] parsed {len(parsed)} configs")

    # 3) Screen + dedupe + TCP validate
    alive = await screen_and_validate(
        parsed,
        tcp_concurrency=int(settings.get("tcp_check_concurrency", 60)),
        tcp_timeout=float(settings.get("tcp_check_timeout", 3.5)),
    )

    stats.unique = len({c.identity for c in parsed})
    stats.alive = len(alive)
    stats.dead = stats.unique - stats.alive
    print(f"[main] unique={stats.unique} alive={stats.alive} dead={stats.dead}")

    # 4) Export
    export_all(alive, stats)
    touch_heartbeat("heartbeat.txt")

    print(f"[main] done. {stats.summary()}")
    return stats


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()
