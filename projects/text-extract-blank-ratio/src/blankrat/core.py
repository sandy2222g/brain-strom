from __future__ import annotations


def blank_line_ratio(text: str) -> dict[str, int | float]:
    """Count total, blank, and non-blank lines and compute blank-line percentage."""
    if not text:
        return {
            "total_lines": 0,
            "blank_lines": 0,
            "non_blank_lines": 0,
            "blank_pct": 0.0,
        }

    lines = text.splitlines()
    total_lines = len(lines)
    blank_lines = sum(1 for line in lines if not line.strip())
    non_blank_lines = total_lines - blank_lines
    return {
        "total_lines": total_lines,
        "blank_lines": blank_lines,
        "non_blank_lines": non_blank_lines,
        "blank_pct": round((blank_lines / total_lines) * 100.0, 2),
    }
