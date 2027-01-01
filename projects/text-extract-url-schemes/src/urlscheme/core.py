from __future__ import annotations

import re
from collections import Counter
from typing import Any

_SCHEME_RE = re.compile(r"\b([A-Za-z][A-Za-z0-9+.-]*)://[^\s<>\"']+")


def count_url_schemes(text: str) -> dict[str, Any]:
    """Extract URLs (scheme://...) and count occurrences per lowercased scheme."""
    counts: Counter[str] = Counter(match.lower() for match in _SCHEME_RE.findall(text))
    schemes = {scheme: counts[scheme] for scheme in sorted(counts)}
    return {"schemes": schemes, "total": sum(counts.values())}
