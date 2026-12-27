"""Core logic for sorting text lines."""

from __future__ import annotations

from typing import Any

VALID_MODES = {"alpha", "length", "numeric"}


def sort_lines(
    text: str,
    mode: str = "alpha",
    reverse: bool = False,
    unique: bool = False,
    ignore_case: bool = True,
    drop_blank: bool = True,
) -> dict[str, Any]:
    """Sort lines of text according to mode and options."""
    if mode not in VALID_MODES:
        msg = f"Invalid mode '{mode}'. Choose from: alpha, length, numeric."
        raise ValueError(msg)

    raw_lines = text.splitlines()
    input_lines = len(raw_lines)
    lines = [line for line in raw_lines if line.strip() != ""] if drop_blank else list(raw_lines)

    removed_duplicates = 0
    if unique:
        seen: set[str] = set()
        deduped: list[str] = []
        for line in lines:
            key = line.lower() if ignore_case else line
            if key in seen:
                removed_duplicates += 1
                continue
            seen.add(key)
            deduped.append(line)
        lines = deduped

    if mode == "alpha":
        lines.sort(key=(lambda s: s.lower()) if ignore_case else None, reverse=reverse)
    elif mode == "length":
        lines.sort(key=len, reverse=reverse)
    else:
        numeric_pairs: list[tuple[float, str]] = []
        for line in lines:
            try:
                num = float(line.strip())
            except ValueError as exc:
                msg = f"Non-numeric line in numeric mode: {line!r}"
                raise ValueError(msg) from exc
            numeric_pairs.append((num, line))
        numeric_pairs.sort(key=lambda pair: pair[0], reverse=reverse)
        lines = [line for _, line in numeric_pairs]

    return {
        "output": "\n".join(lines),
        "input_lines": input_lines,
        "output_lines": len(lines),
        "removed_duplicates": removed_duplicates,
    }
