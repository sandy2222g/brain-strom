"""Pure-stdlib HTTP header include/exclude filter."""

from __future__ import annotations

ALLOWED_MODES = frozenset({"include", "exclude"})


def filter_headers(raw_headers: str, names: list[str], mode: str = "include") -> dict:
    """Include or exclude HTTP header lines matching names case-insensitively."""
    clean_mode = mode.strip().lower()
    if clean_mode not in ALLOWED_MODES:
        raise ValueError(f"unsupported mode: {mode}")

    targets = {n.strip().lower() for n in names if n.strip()}
    kept_lines: list[str] = []
    removed = 0

    for line in raw_headers.splitlines():
        if ":" not in line:
            continue
        header_name = line.split(":", 1)[0].strip().lower()
        matched = header_name in targets
        keep = matched if clean_mode == "include" else not matched
        if keep:
            kept_lines.append(line)
        else:
            removed += 1

    return {"output": "\n".join(kept_lines), "kept": len(kept_lines), "removed": removed}
