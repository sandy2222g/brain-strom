"""Pure-stdlib HTTP header size checker."""

from __future__ import annotations


def check_header_size(raw_headers: str, limit_bytes: int = 8192) -> dict:
    """Compute UTF-8 byte sizes for raw HTTP header lines and compare against limit."""
    if limit_bytes < 1:
        raise ValueError("limit_bytes must be >= 1")

    total_bytes = 0
    largest_header: str | None = None
    largest_bytes = 0

    for line in raw_headers.splitlines():
        if not line.strip():
            continue
        size = len(line.encode())
        total_bytes += size
        if size > largest_bytes:
            largest_bytes = size
            largest_header = line.split(":", 1)[0].strip() if ":" in line else line.strip()

    return {
        "ok": total_bytes <= limit_bytes,
        "total_bytes": total_bytes,
        "limit_bytes": limit_bytes,
        "largest_header": largest_header,
        "largest_bytes": largest_bytes,
    }
