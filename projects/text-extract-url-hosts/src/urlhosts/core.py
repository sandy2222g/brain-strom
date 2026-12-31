from __future__ import annotations

import re
from collections import Counter
from typing import Any
from urllib.parse import urlsplit

_URL_RE = re.compile(r"https?://[^\s<>\"']+")
_TRAILING_PUNCT = ".,;:)"


def count_url_hosts(text: str) -> dict[str, Any]:
    """Extract HTTP/HTTPS URLs and count occurrences per lowercased hostname."""
    counts: Counter[str] = Counter()
    total = 0

    for raw in _URL_RE.findall(text):
        cleaned = raw.rstrip(_TRAILING_PUNCT)
        host = (urlsplit(cleaned).hostname or "").lower()
        if not host:
            continue
        counts[host] += 1
        total += 1

    hosts = [
        {"host": host, "count": count}
        for host, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    ]
    return {
        "hosts": hosts,
        "total_urls": total,
        "unique_hosts": len(hosts),
    }
