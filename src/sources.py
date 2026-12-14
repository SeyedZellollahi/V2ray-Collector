from __future__ import annotations

import asyncio
import base64
import re

import aiohttp
from bs4 import BeautifulSoup

from .models import SUPPORTED_SCHEMES


LINK_RE = re.compile(r"(?:" + "|".join(re.escape(s) for s in SUPPORTED_SCHEMES) + r")[^\s\"'<>]+")


def _maybe_base64_decode(text: str) -> str:
    """If text looks like base64-encoded subscription, decode it. Otherwise return as-is."""
    stripped = text.strip()
    if not stripped:
        return text
    # If it already contains a share scheme, treat as plain.
    if any(s in stripped for s in SUPPORTED_SCHEMES):
        return text
    # Try base64 decode
    try:
        padded = stripped + "=" * (-len(stripped) % 4)
        decoded = base64.b64decode(padded).decode("utf-8", errors="ignore")
        if any(s in decoded for s in SUPPORTED_SCHEMES):
            return decoded
    except Exception:
        pass
    return text


def extract_links(text: str) -> list[str]:
    decoded = _maybe_base64_decode(text)
    return [m.group(0).strip().rstrip(".,;)") for m in LINK_RE.finditer(decoded)]


async def _get(session: aiohttp.ClientSession, url: str, user_agent: str) -> str | None:
    headers = {"User-Agent": user_agent}
    for attempt in range(2):
        try:
            async with session.get(
                url, headers=headers, timeout=aiohttp.ClientTimeout(total=30)
            ) as r:
                if r.status == 200:
                    return await r.text()
                if r.status in (403, 404, 429):
                    return None
        except (aiohttp.ClientError, asyncio.TimeoutError):
            if attempt == 0:
                await asyncio.sleep(1.2)
            else:
                return None
    return None


async def fetch_subscription(
    session: aiohttp.ClientSession, url: str, user_agent: str
) -> list[str]:
    text = await _get(session, url, user_agent)
    if not text:
        print(f"[sub] {url}: failed or empty")
        return []
    links = extract_links(text)
    print(f"[sub] {url}: {len(links)} links")
    return links


async def fetch_telegram_channel(
    session: aiohttp.ClientSession, channel: str, user_agent: str
) -> list[str]:
    url = f"https://t.me/s/{channel.lstrip('@')}"
    html = await _get(session, url, user_agent)
    if not html:
        print(f"[tg] {channel}: failed or empty")
        return []

    links: list[str] = []
    soup = BeautifulSoup(html, "html.parser")
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if any(href.startswith(s) for s in SUPPORTED_SCHEMES):
            links.append(href.strip())

    # Also scan raw text in case links are inside message bodies
    links.extend(extract_links(html))
    # Deduplicate within this channel
    seen = set()
    unique_links = []
    for l in links:
        if l not in seen:
            seen.add(l)
            unique_links.append(l)

    print(f"[tg] {channel}: {len(unique_links)} links")
    return unique_links


async def collect_all(config: dict) -> list[str]:
    settings = config.get("settings", {})
    user_agent = settings.get("user_agent", "V2rayCollector/1.0")
    connector = aiohttp.TCPConnector(limit=25, ssl=False)

    tasks = []
    async with aiohttp.ClientSession(connector=connector) as session:
        for url in config.get("subscription_sources") or []:
            tasks.append(fetch_subscription(session, url, user_agent))
        for ch in config.get("telegram_channels") or []:
            tasks.append(fetch_telegram_channel(session, ch, user_agent))
        for url in config.get("web_sources") or []:
            tasks.append(fetch_subscription(session, url, user_agent))

        if not tasks:
            return []

        results = await asyncio.gather(*tasks, return_exceptions=True)

    all_links: list[str] = []
    for r in results:
        if isinstance(r, list):
            all_links.extend(r)
        elif isinstance(r, Exception):
            print(f"[collect] source failed: {r}")
    return all_links
