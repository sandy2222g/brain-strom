"""Pure-stdlib HTTP header diff tool."""

from __future__ import annotations


def _parse_headers(raw: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" not in line:
            continue
        name, value = line.split(":", 1)
        key = name.strip().lower()
        if key:
            parsed[key] = value.strip()
    return parsed


def diff_headers(left: str, right: str) -> dict:
    """Compare two raw HTTP header blocks case-insensitively."""
    a = _parse_headers(left)
    b = _parse_headers(right)

    added = {k: b[k] for k in sorted(b.keys() - a.keys())}
    removed = {k: a[k] for k in sorted(a.keys() - b.keys())}
    changed: list[dict[str, str]] = []
    unchanged: list[str] = []

    for k in sorted(a.keys() & b.keys()):
        if a[k] != b[k]:
            changed.append({"name": k, "left": a[k], "right": b[k]})
        else:
            unchanged.append(k)

    return {
        "added": added,
        "removed": removed,
        "changed": changed,
        "unchanged": unchanged,
    }
