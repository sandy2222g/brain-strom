from __future__ import annotations

import re
from collections import Counter
from typing import Any

_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def count_email_tlds(text: str) -> dict[str, Any]:
    """Extract emails and count occurrences per lowercased top-level domain."""
    counts: Counter[str] = Counter()
    for raw in _EMAIL_RE.findall(text):
        tld = raw.rsplit(".", 1)[1].lower()
        counts[tld] += 1

    tlds = {tld: counts[tld] for tld in sorted(counts)}
    return {"tlds": tlds, "total": sum(counts.values())}
