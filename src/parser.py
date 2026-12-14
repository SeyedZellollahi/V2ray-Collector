from __future__ import annotations

import base64
import json
from urllib.parse import urlparse, parse_qs

from .models import Config


def _decode_vmess(link: str) -> dict | None:
    """vmess:// is base64-encoded JSON."""
    try:
        payload = link[len("vmess://"):]
        padded = payload + "=" * (-len(payload) % 4)
        raw = base64.b64decode(padded).decode("utf-8", errors="ignore")
        return json.loads(raw)
    except Exception:
        return None


def parse_link(link: str, source: str = "unknown") -> Config | None:
    link = link.strip()
    if not any(link.startswith(s) for s in ("vless://", "vmess://", "trojan://", "ss://", "ssr://", "hysteria2://", "hy2://", "tuic://")):
        return None

    try:
        if link.startswith("vmess://"):
            data = _decode_vmess(link)
            if not data:
                return None
            host = data.get("add") or data.get("host")
            port = data.get("port")
            security = data.get("tls") or data.get("security") or "none"
            try:
                port = int(port) if port is not None else None
            except (ValueError, TypeError):
                port = None
            identity = f"vmess|{host}|{port}|{data.get('id')}|{data.get('net')}|{security}"
            return Config(
                scheme="vmess",
                link=link,
                identity=identity,
                host=host,
                port=port,
                security=security,
                source=source,
            )

        if link.startswith("ssr://"):
            # SSR links are base64; identity is opaque but stable
            return Config(
                scheme="ssr",
                link=link,
                identity=f"ssr|{link}",
                source=source,
            )

        # For URI-style schemes: vless://, trojan://, ss://, hysteria2://, hy2://, tuic://
        scheme = link.split("://", 1)[0]
        parsed = urlparse(link)
        qs = parse_qs(parsed.query)

        host = parsed.hostname
        port = parsed.port
        security = (qs.get("security", [None])[0] or qs.get("tls", [None])[0] or "none").lower()

        # Build a stable identity ignoring the display tag (#...)
        # For ss, parsed.username is base64(method:password) or method:password
        userinfo = parsed.username or ""
        identity_parts = [scheme, str(host), str(port), security, userinfo]
        if scheme == "vless":
            identity_parts.extend([
                qs.get("type", [""])[0],
                qs.get("flow", [""])[0],
                qs.get("pbk", [""])[0],   # reality public key
                qs.get("sid", [""])[0],   # reality short id
                qs.get("sni", [""])[0],
            ])
        elif scheme == "trojan":
            identity_parts.extend([qs.get("sni", [""])[0], qs.get("type", [""])[0]])
        elif scheme in ("hysteria2", "hy2"):
            identity_parts.extend([qs.get("sni", [""])[0], qs.get("obfs", [""])[0]])
        elif scheme == "tuic":
            identity_parts.extend([qs.get("sni", [""])[0], qs.get("congestion_control", [""])[0]])

        identity = "|".join(str(x) for x in identity_parts)

        return Config(
            scheme=scheme,
            link=link,
            identity=identity,
            host=host,
            port=port,
            security=security,
            source=source,
        )
    except Exception:
        return None
