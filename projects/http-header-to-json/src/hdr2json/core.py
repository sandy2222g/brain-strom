"""Pure-stdlib HTTP headers to JSON converter."""

from __future__ import annotations

import json


def headers_to_json(raw_headers: str, lowercase_keys: bool = True) -> dict:
    """Parse raw HTTP headers into a dict (repeated keys become lists) and JSON string."""
    parsed: dict[str, str | list[str]] = {}
    count = 0
    for line in raw_headers.splitlines():
        if ":" not in line:
            continue
        name, value = line.split(":", 1)
        key = name.strip()
        if not key:
            continue
        if lowercase_keys:
            key = key.lower()
        val = value.strip()
        if key in parsed:
            existing = parsed[key]
            if isinstance(existing, list):
                existing.append(val)
            else:
                parsed[key] = [existing, val]
        else:
            parsed[key] = val
        count += 1

    return {
        "headers": parsed,
        "json": json.dumps(parsed, indent=2),
        "count": count,
    }
