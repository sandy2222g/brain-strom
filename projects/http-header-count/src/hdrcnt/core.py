"""Pure-stdlib HTTP header counter."""

from __future__ import annotations


def count_headers(raw_headers: str) -> dict:
    """Count HTTP header lines and unique header names (ignoring blanks and status line)."""
    total = 0
    seen: list[str] = []
    seen_set: set[str] = set()

    for line in raw_headers.splitlines():
        stripped = line.strip()
        if not stripped or stripped.upper().startswith("HTTP/") or ":" not in stripped:
            continue
        name = stripped.split(":", 1)[0].strip().lower()
        if not name:
            continue
        total += 1
        if name not in seen_set:
            seen_set.add(name)
            seen.append(name)

    return {"total_lines": total, "unique_names": len(seen), "names": seen}
