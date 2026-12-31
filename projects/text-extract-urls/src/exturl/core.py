from __future__ import annotations

import re
from typing import Any
from urllib.parse import urlsplit

_URL_RE = re.compile(r"https?://[^\s<>\"']+")
_TRAILING_PUNCT = ".,;:)"


def extract_urls(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract HTTP/HTTPS URLs from text, stripping trailing punctuation."""
    urls: list[str] = []
    seen_urls: set[str] = set()

    for raw in _URL_RE.findall(text):
        cleaned = raw.rstrip(_TRAILING_PUNCT)
        if not cleaned:
            continue
        if unique:
            if cleaned in seen_urls:
                continue
            seen_urls.add(cleaned)
        urls.append(cleaned)

    hosts: list[str] = []
    seen_hosts: set[str] = set()
    for url in urls:
        host = (urlsplit(url).hostname or "").lower()
        if host and host not in seen_hosts:
            seen_hosts.add(host)
            hosts.append(host)

    return {
        "urls": urls,
        "count": len(urls),
        "hosts": hosts,
    }
