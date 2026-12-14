from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from .models import Config, Stats


def _write(path: str, lines: list[str]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        f.write("\n".join(lines) + ("\n" if lines else ""))


def export_all(configs: list[Config], stats: Stats) -> None:
    # Group by scheme
    by_scheme: dict[str, list[Config]] = defaultdict(list)
    for c in configs:
        by_scheme[c.scheme].append(c)

    # all_configs.txt
    _write("all_configs.txt", [c.link for c in configs])

    # Per-scheme files
    for scheme, items in by_scheme.items():
        _write(f"{scheme}_configs.txt", [c.link for c in items])

    # Structured JSON for dashboard
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "count": len(configs),
        "stats": {
            "fetched": stats.fetched,
            "unique": stats.unique,
            "alive": stats.alive,
            "dead": stats.dead,
            "cache_hits": stats.cache_hits,
            "by_scheme": {s: len(items) for s, items in by_scheme.items()},
        },
        "configs": [c.to_dict() for c in configs],
    }
    Path("configs.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def touch_heartbeat(path: str = "heartbeat.txt") -> None:
    Path(path).write_text(datetime.now(timezone.utc).isoformat(), encoding="utf-8")
