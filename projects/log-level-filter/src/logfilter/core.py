"""Pure stdlib log severity filter and counter."""

from __future__ import annotations

import re
from collections import Counter

_LEVEL_RANK = {
    "DEBUG": 10,
    "INFO": 20,
    "WARN": 30,
    "WARNING": 30,
    "ERROR": 40,
    "CRITICAL": 50,
    "FATAL": 50,
}

_CANONICAL = {
    "DEBUG": "DEBUG",
    "INFO": "INFO",
    "WARN": "WARNING",
    "WARNING": "WARNING",
    "ERROR": "ERROR",
    "CRITICAL": "CRITICAL",
    "FATAL": "CRITICAL",
}

_LEVEL_RE = re.compile(r"\b(DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL|FATAL)\b", re.IGNORECASE)


def filter_logs(text: str, min_level: str = "DEBUG", query: str = "") -> dict:
    """Filter log lines by minimum severity level and optional substring query."""
    norm_min = min_level.strip().upper()
    if norm_min not in _LEVEL_RANK:
        raise ValueError(f"unknown min_level: {min_level!r}")
    min_rank = _LEVEL_RANK[norm_min]
    q = query.strip().lower()

    counts: Counter[str] = Counter()
    matched_lines: list[dict] = []
    raw_lines = text.splitlines()

    for line_no, line in enumerate(raw_lines, start=1):
        match = _LEVEL_RE.search(line)
        if match:
            level = _CANONICAL[match.group(1).upper()]
            rank = _LEVEL_RANK[level]
        else:
            level = "UNKNOWN"
            rank = 0
        counts[level] += 1

        if rank >= min_rank and (not q or q in line.lower()):
            matched_lines.append({"line_no": line_no, "level": level, "text": line})

    return {
        "counts": dict(counts),
        "matched_count": len(matched_lines),
        "total_lines": len(raw_lines),
        "filtered_text": "\n".join(item["text"] for item in matched_lines),
        "lines": matched_lines,
    }
