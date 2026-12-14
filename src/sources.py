from __future__ import annotations

import asyncio
import base64
import re

import aiohttp

from .models import SUPPORTED_SCHEMES


LINK_RE = re.compile(
    r"(?:" + "|".join(re.escape(s) for s in SUPPORTED_SCHEMES) + r")[^\s\"'<>]+"
)

# الگوی استخراج href از HTML خام (برای کانال‌های تلگرام)
HREF_RE = re.compile(r'href="([^"]+)"', re.IGNORECASE)


def _maybe_base64_decode(text: str) -> str:
    """اگر متن شبیه اشتراک Base64 بود، دیکد کن؛ در غیر این صورت همان را برگردان."""
    stripped = text.strip()
    if not stripped:
        return text
    if any(s in stripped for s in SUPPORTED_SCHEMES):
        return text
    try:
        padded = stripped + "=" * (-len(stripped) % 4)
        decoded = base64.b64decode(padded).decode("utf-8", errors="ignore")
        if any(s in decoded for s in SUPPORTED_SCHEMES):
            return decoded
    except Exception:
        pass
    return text


def extract_links(text: str) -> list[str]:
    """استخراج لینک‌های کانفیگ از یک متن (با پشتیبانی خودکار از Base64)."""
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
    """جمع‌آوری لینک‌ها از صفحه‌ی پیش‌نمایش عمومی کانال (t.me/s/<channel>)."""
    url = f"https://t.me/s/{channel.lstrip('@')}"
    html = await _get(session, url, user_agent)
    if not html:
        print(f"[tg] {channel}: failed or empty")
        return []

    links: list[str] = []

    # ۱) لینک‌های داخل href
    for m in HREF_RE.finditer(html):
        href = m.group(1)
        # تلگرام گاهی href را HTML-encode می‌کند
        href = (
            href.replace("&amp;", "&")
            .replace("&#39;", "'")
            .replace("&quot;", '"')
        )
        if any(href.startswith(s) for s in SUPPORTED_SCHEMES):
            links.append(href.strip())

    # ۲) لینک‌های خام داخل متن پیام‌ها
    links.extend(extract_links(html))

    # حذف تکراری‌های داخل همین کانال با حفظ ترتیب
    seen: set[str] = set()
    unique_links: list[str] = []
    for l in links:
        l = l.strip().rstrip(".,;)")
        if l and l not in seen:
            seen.add(l)
            unique_links.append(l)

    print(f"[tg] {channel}: {len(unique_links)} links")
    return unique_links


async def collect_all(config: dict) -> list[str]:
    """اجرای همه‌ی منابع به‌صورت موازی و بازگرداندن لیست لینک‌های خام."""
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
