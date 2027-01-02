"""Pure-stdlib HTTP header lookup."""

from __future__ import annotations


def lookup_header(raw_headers: str, name: str) -> dict:
    """Find all values matching an HTTP header name case-insensitively."""
    target = name.strip().lower()
    if not target:
        raise ValueError("name must not be empty")

    values: list[str] = []
    for line in raw_headers.splitlines():
        if ":" not in line:
            continue
        hdr_name, hdr_value = line.split(":", 1)
        if hdr_name.strip().lower() == target:
            values.append(hdr_value.strip())

    return {
        "found": bool(values),
        "name": name.strip(),
        "values": values,
        "count": len(values),
    }
