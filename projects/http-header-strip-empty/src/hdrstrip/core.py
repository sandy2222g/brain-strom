"""Pure-stdlib HTTP empty header stripper."""

from __future__ import annotations


def strip_empty_headers(raw_headers: str) -> dict:
    """Remove HTTP header lines whose value is empty or whitespace-only."""
    kept: list[str] = []
    removed: list[str] = []

    for line in raw_headers.splitlines():
        if ":" not in line:
            continue
        name, value = line.split(":", 1)
        clean_name = name.strip()
        if not clean_name:
            continue
        if value.strip():
            kept.append(line)
        else:
            removed.append(clean_name)

    return {"output": "\n".join(kept), "removed": removed, "kept": len(kept)}
