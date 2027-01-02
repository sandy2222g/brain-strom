"""Pure-stdlib HTTP header line classifier and counter."""

from __future__ import annotations


def count_header_lines(raw_headers: str) -> dict:
    """Classify and count total, header, blank, comment, and invalid lines."""
    lines = raw_headers.splitlines()
    header_lines = 0
    blank_lines = 0
    comment_lines = 0
    invalid_lines = 0

    for line in lines:
        stripped = line.strip()
        if not stripped:
            blank_lines += 1
        elif stripped.startswith("#"):
            comment_lines += 1
        elif ":" in stripped and stripped.split(":", 1)[0].strip():
            header_lines += 1
        else:
            invalid_lines += 1

    return {
        "total_lines": len(lines),
        "header_lines": header_lines,
        "blank_lines": blank_lines,
        "comment_lines": comment_lines,
        "invalid_lines": invalid_lines,
    }
