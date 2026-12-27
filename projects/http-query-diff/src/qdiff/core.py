"""Core logic for diffing URL query parameters."""

from __future__ import annotations

from typing import Any
from urllib.parse import parse_qs, urlsplit


def _extract_params(raw: str) -> dict[str, list[str]]:
    text = raw.strip()
    if not text:
        return {}
    if "://" in text or "?" in text:
        query = urlsplit(text).query
    else:
        query = text
    return parse_qs(query, keep_blank_values=True)


def diff_queries(left_url: str, right_url: str) -> dict[str, Any]:
    """Compare query parameters between two URLs or bare query strings."""
    left = _extract_params(left_url)
    right = _extract_params(right_url)

    all_keys = sorted(set(left) | set(right))
    added: dict[str, list[str]] = {}
    removed: dict[str, list[str]] = {}
    changed: list[dict[str, Any]] = []
    unchanged: list[str] = []

    for key in all_keys:
        if key not in left:
            added[key] = right[key]
        elif key not in right:
            removed[key] = left[key]
        elif left[key] != right[key]:
            changed.append({"key": key, "left": left[key], "right": right[key]})
        else:
            unchanged.append(key)

    equal = not added and not removed and not changed
    return {
        "equal": equal,
        "added": added,
        "removed": removed,
        "changed": changed,
        "unchanged": unchanged,
    }
