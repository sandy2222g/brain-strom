"""Pure-stdlib HTTP Access-Control-Allow-Headers builder."""

from __future__ import annotations


def build_allow_headers(headers: list[str]) -> dict:
    """Trim, deduplicate case-insensitively preserving order, and format header."""
    seen: set[str] = set()
    cleaned: list[str] = []
    for raw in headers:
        item = raw.strip()
        if item and item.lower() not in seen:
            seen.add(item.lower())
            cleaned.append(item)

    if not cleaned:
        raise ValueError("headers must contain at least one non-empty header name")

    wildcard = "*" in cleaned
    if wildcard:
        cleaned = ["*"]

    return {
        "header": f"Access-Control-Allow-Headers: {', '.join(cleaned)}",
        "headers": cleaned,
        "wildcard": wildcard,
        "count": len(cleaned),
    }
