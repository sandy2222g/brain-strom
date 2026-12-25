"""Pure stdlib HTTP status code distribution analyzer."""

from __future__ import annotations

import re
from collections import Counter

_CODE_RE = re.compile(r"\b([1-5]\d{2})\b")


def analyze_statuses(raw_text: str) -> dict:
    """Extract 3-digit HTTP status codes and compute distribution metrics."""
    codes = [int(m) for m in _CODE_RE.findall(raw_text)]
    if not codes:
        raise ValueError("input must contain at least one valid HTTP status code (100-599)")

    total = len(codes)
    classes = {f"{c}xx": 0 for c in range(1, 6)}
    for code in codes:
        classes[f"{code // 100}xx"] += 1

    client_and_server_errors = classes["4xx"] + classes["5xx"]
    error_rate = round((client_and_server_errors / total) * 100.0, 2)
    server_error_rate = round((classes["5xx"] / total) * 100.0, 2)

    top_codes = [
        {"code": code, "count": count, "percent": round((count / total) * 100.0, 2)}
        for code, count in Counter(codes).most_common(10)
    ]
    return {
        "total": total,
        "classes": classes,
        "error_rate": error_rate,
        "server_error_rate": server_error_rate,
        "top_codes": top_codes,
    }
