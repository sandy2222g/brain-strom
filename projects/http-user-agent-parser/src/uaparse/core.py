"""Pure stdlib HTTP User-Agent parser."""

from __future__ import annotations

import re

_BOT_RE = re.compile(r"bot|crawler|spider|slurp|bingpreview|headlesschrome", re.IGNORECASE)
_BROWSER_PATTERNS = (
    ("Edge", re.compile(r"Edg(?:e|A|iOS)?/([\d.]+)")),
    ("Chrome", re.compile(r"(?:Chrome|CriOS)/([\d.]+)")),
    ("Firefox", re.compile(r"(?:Firefox|FxiOS)/([\d.]+)")),
    ("Safari", re.compile(r"Version/([\d.]+).*Safari/")),
    ("curl", re.compile(r"curl/([\d.]+)")),
    ("python-requests", re.compile(r"python-requests/([\d.]+)")),
    ("httpx", re.compile(r"python-httpx/([\d.]+)")),
)


def parse_user_agent(ua: str) -> dict:
    """Parse an HTTP ``User-Agent`` string into browser, OS, device, and bot flags."""
    raw = ua.strip()
    if not raw:
        raise ValueError("user_agent must not be empty")

    is_bot = bool(_BOT_RE.search(raw))
    browser = "Unknown"
    version: str | None = None
    for name, regex in _BROWSER_PATTERNS:
        match = regex.search(raw)
        if match:
            browser = name
            version = match.group(1)
            break
    if is_bot and browser == "Unknown":
        browser = "Bot"

    lower = raw.lower()
    if "windows" in lower:
        os_name = "Windows"
    elif "android" in lower:
        os_name = "Android"
    elif "iphone" in lower or "ipad" in lower or "ipod" in lower:
        os_name = "iOS"
    elif "mac os x" in lower or "macintosh" in lower:
        os_name = "macOS"
    elif "linux" in lower:
        os_name = "Linux"
    else:
        os_name = "Unknown"

    if is_bot:
        device = "bot"
    elif "ipad" in lower or "tablet" in lower:
        device = "tablet"
    elif "mobile" in lower or "iphone" in lower or "android" in lower:
        device = "mobile"
    else:
        device = "desktop"

    return {
        "user_agent": raw,
        "browser": browser,
        "browser_version": version,
        "os": os_name,
        "device": device,
        "is_bot": is_bot,
    }
