"""Pure-stdlib HTTP Access-Control-Expose-Headers builder."""

from __future__ import annotations


def build_expose_headers(headers: list[str]) -> dict:
    """Trim, deduplicate (preserving order), and format Access-Control-Expose-Headers."""
    seen: set[str] = set()
    cleaned: list[str] = []
    for raw in headers:
        item = raw.strip()
        if item and item.lower() not in seen:
            seen.add(item.lower())
            cleaned.append(item)

    if not cleaned:
        raise ValueError("headers must contain at least one non-empty header name")

    return {
        "header": f"Access-Control-Expose-Headers: {', '.join(cleaned)}",
        "headers": cleaned,
        "count": len(cleaned),
    }
