from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
import time


SUPPORTED_SCHEMES = ("vless://", "vmess://", "trojan://", "ss://", "ssr://", "hysteria2://", "hy2://", "tuic://")


@dataclass(slots=True)
class Config:
    scheme: str          # vless, vmess, trojan, ss, ssr, hysteria2, tuic
    link: str            # original share link
    identity: str        # dedup identity (without tag)
    host: str | None = None
    port: int | None = None
    security: str | None = None  # tls, reality, none
    source: str = "unknown"
    is_alive: bool = False
    last_checked: float | None = None

    def to_dict(self) -> dict:
        return {
            "scheme": self.scheme,
            "link": self.link,
            "host": self.host,
            "port": self.port,
            "security": self.security,
            "source": self.source,
            "is_alive": self.is_alive,
            "last_checked": (
                datetime.fromtimestamp(self.last_checked, tz=timezone.utc).isoformat()
                if self.last_checked
                else None
            ),
        }


@dataclass(slots=True)
class Stats:
    fetched: int = 0
    unique: int = 0
    alive: int = 0
    dead: int = 0
    cache_hits: int = 0
    started_at: float = field(default_factory=time.time)

    def summary(self) -> str:
        elapsed = time.time() - self.started_at
        return (
            f"fetched={self.fetched} unique={self.unique} "
            f"alive={self.alive} dead={self.dead} "
            f"cache_hits={self.cache_hits} elapsed={elapsed:.1f}s"
        )
