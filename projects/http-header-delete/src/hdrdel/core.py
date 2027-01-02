"""Pure-stdlib HTTP header deleter."""

from __future__ import annotations


def delete_header(raw_headers: str, name: str) -> dict:
    """Remove all HTTP header lines matching name case-insensitively."""
    target = name.strip().lower()
    if not target:
        raise ValueError("name must not be empty")

    kept: list[str] = []
    removed = 0
    for line in raw_headers.splitlines():
        if not line.strip():
            continue
        if ":" in line and line.split(":", 1)[0].strip().lower() == target:
            removed += 1
        else:
            kept.append(line)

    return {"output": "\n".join(kept), "removed_count": removed, "remaining_count": len(kept)}
