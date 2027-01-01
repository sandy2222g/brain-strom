from __future__ import annotations


def ascii_ratio(text: str) -> dict[str, int | float]:
    """Count ASCII vs non-ASCII characters and compute ASCII percentage."""
    total = len(text)
    if total == 0:
        return {
            "total": 0,
            "ascii_count": 0,
            "non_ascii_count": 0,
            "ascii_pct": 100.0,
        }

    ascii_count = sum(1 for ch in text if ch.isascii())
    non_ascii_count = total - ascii_count
    return {
        "total": total,
        "ascii_count": ascii_count,
        "non_ascii_count": non_ascii_count,
        "ascii_pct": round((ascii_count / total) * 100.0, 2),
    }
