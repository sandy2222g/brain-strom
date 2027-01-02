"""Pure-stdlib HTTP header sorter."""

from __future__ import annotations


def sort_headers(raw_headers: str, reverse: bool = False) -> dict:
    """Sort HTTP header lines alphabetically by lowercased header name."""
    lines = [line for line in raw_headers.splitlines() if ":" in line and line.strip()]
    ordered = sorted(lines, key=lambda s: s.split(":", 1)[0].strip().lower(), reverse=reverse)
    return {"output": "\n".join(ordered), "count": len(ordered)}
