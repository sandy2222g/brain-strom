"""Pure stdlib helpers for parsing and diffing .env files."""

from __future__ import annotations


def parse_env(text: str) -> tuple[dict[str, str], list[str]]:
    """Parse KEY=VALUE lines into a mapping and list of duplicate keys."""
    mapping: dict[str, str] = {}
    duplicates: list[str] = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        if key in mapping:
            duplicates.append(key)
        mapping[key] = value

    return mapping, duplicates


def diff_env(left_text: str, right_text: str) -> dict:
    """Compare two .env payloads and return structured diff details."""
    left_map, left_dups = parse_env(left_text)
    right_map, right_dups = parse_env(right_text)

    left_keys = set(left_map)
    right_keys = set(right_map)

    added = sorted(right_keys - left_keys)
    removed = sorted(left_keys - right_keys)
    changed = [
        {"key": key, "left": left_map[key], "right": right_map[key]}
        for key in sorted(left_keys & right_keys)
        if left_map[key] != right_map[key]
    ]
    unchanged = [
        key
        for key in sorted(left_keys & right_keys)
        if left_map[key] == right_map[key]
    ]
    empty_values = sorted(
        key for key, value in right_map.items() if value == ""
    )

    return {
        "added": added,
        "removed": removed,
        "changed": changed,
        "unchanged": unchanged,
        "left_duplicates": left_dups,
        "right_duplicates": right_dups,
        "empty_values": empty_values,
    }
