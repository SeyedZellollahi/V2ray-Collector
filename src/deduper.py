from __future__ import annotations

import asyncio
import time

from .models import Config


def _valid_basic(c: Config) -> bool:
    if not c.host:
        return False
    if c.port is None or not (0 < c.port < 65536):
        return False
    return True


async def _tcp_check(host: str, port: int, timeout: float) -> bool:
    try:
        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(host, port), timeout=timeout
        )
        try:
            writer.close()
            await writer.wait_closed()
        except Exception:
            pass
        return True
    except (asyncio.TimeoutError, ConnectionRefusedError, OSError):
        return False


async def screen_and_validate(
    configs: list[Config],
    tcp_concurrency: int = 60,
    tcp_timeout: float = 3.5,
) -> list[Config]:
    """
    1) Filter obviously invalid configs.
    2) Deduplicate by identity.
    3) Quick TCP check to drop unreachable servers.
    """
    # Step 1 + 2: validate + dedupe
    seen: dict[str, Config] = {}
    for c in configs:
        if not _valid_basic(c):
            continue
        if c.identity not in seen:
            seen[c.identity] = c

    candidates = list(seen.values())

    # Step 3: TCP check
    sem = asyncio.Semaphore(tcp_concurrency)
    alive: list[Config] = []

    async def check(c: Config):
        if not c.host or not c.port:
            return
        async with sem:
            ok = await _tcp_check(c.host, c.port, tcp_timeout)
        if ok:
            c.is_alive = True
            c.last_checked = time.time()
            alive.append(c)

    await asyncio.gather(*(check(c) for c in candidates))
    alive.sort(key=lambda x: (x.scheme, x.host or "", x.port or 0))
    return alive
