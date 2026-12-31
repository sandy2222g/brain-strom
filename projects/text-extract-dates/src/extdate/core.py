from __future__ import annotations

import re
from datetime import date
from typing import Any

_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def extract_dates(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract valid YYYY-MM-DD dates from text, optionally deduplicating preserving order."""
    dates: list[str] = []
    seen: set[str] = set()

    for candidate in _DATE_RE.findall(text):
        try:
            date.fromisoformat(candidate)
        except ValueError:
            continue
        if unique:
            if candidate in seen:
                continue
            seen.add(candidate)
        dates.append(candidate)

    return {"dates": dates, "count": len(dates)}
