from __future__ import annotations

import re
from http import HTTPStatus
from typing import Any

_CODE_RE = re.compile(r"\b([1-5]\d{2})\b")
_VALID_CODES = frozenset(status.value for status in HTTPStatus)


def extract_http_codes(text: str) -> dict[str, Any]:
    """Extract valid HTTP status codes from text and count them by class (1xx-5xx)."""
    codes: list[int] = []
    by_class: dict[str, int] = {"1xx": 0, "2xx": 0, "3xx": 0, "4xx": 0, "5xx": 0}

    for raw in _CODE_RE.findall(text):
        code = int(raw)
        if code not in _VALID_CODES:
            continue
        codes.append(code)
        by_class[f"{code // 100}xx"] += 1

    return {
        "codes": codes,
        "count": len(codes),
        "by_class": by_class,
    }
