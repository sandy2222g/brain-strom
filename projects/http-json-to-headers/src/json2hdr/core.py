"""Pure-stdlib JSON to HTTP headers converter."""

from __future__ import annotations


def json_to_headers(headers: dict) -> dict:
    """Format a JSON object of HTTP headers into 'Name: value' lines."""
    if not headers:
        raise ValueError("headers must not be empty")

    lines: list[str] = []
    for key, value in headers.items():
        name = str(key).strip()
        if not name:
            continue
        if isinstance(value, list):
            for item in value:
                lines.append(f"{name}: {item}")
        else:
            lines.append(f"{name}: {value}")

    if not lines:
        raise ValueError("headers must contain at least one valid header name")

    return {"raw": "\n".join(lines), "line_count": len(lines)}
