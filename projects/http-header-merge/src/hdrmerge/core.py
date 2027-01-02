"""Pure-stdlib HTTP header block merger."""

from __future__ import annotations


def _parse_lines(raw: str) -> list[tuple[str, str]]:
    items: list[tuple[str, str]] = []
    for line in raw.splitlines():
        if ":" not in line:
            continue
        name, value = line.split(":", 1)
        clean_name = name.strip()
        if clean_name:
            items.append((clean_name, value.strip()))
    return items


def merge_headers(base: str, override: str) -> dict:
    """Merge two raw HTTP header blocks case-insensitively (override wins)."""
    merged: dict[str, tuple[str, str]] = {}
    order: list[str] = []

    for name, value in _parse_lines(base):
        key = name.lower()
        if key not in merged:
            order.append(key)
        merged[key] = (name, value)

    overridden: list[str] = []
    added: list[str] = []
    for name, value in _parse_lines(override):
        key = name.lower()
        if key in merged:
            if key not in overridden:
                overridden.append(key)
        else:
            order.append(key)
            if key not in added:
                added.append(key)
        merged[key] = (name, value)

    lines = [f"{merged[k][0]}: {merged[k][1]}" for k in order]
    return {
        "output": "\n".join(lines),
        "overridden": overridden,
        "added": added,
        "count": len(lines),
    }
