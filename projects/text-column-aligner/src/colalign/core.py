"""Pure stdlib text column aligner."""

from __future__ import annotations


def align_columns(text: str, delimiter: str = "=") -> dict:
    """Align lines containing ``delimiter`` around its first occurrence."""
    if not delimiter:
        raise ValueError("delimiter must not be empty")

    raw_lines = text.splitlines()
    parsed: list[tuple[str, str] | None] = []
    max_left = 0

    for line in raw_lines:
        if delimiter in line:
            left, right = line.split(delimiter, 1)
            left_clean = left.rstrip()
            right_clean = right.lstrip()
            max_left = max(max_left, len(left_clean))
            parsed.append((left_clean, right_clean))
        else:
            parsed.append(None)

    out_lines: list[str] = []
    aligned_count = 0
    for orig, split_pair in zip(raw_lines, parsed, strict=True):
        if split_pair is None:
            out_lines.append(orig)
        else:
            aligned_count += 1
            left_clean, right_clean = split_pair
            out_lines.append(f"{left_clean.ljust(max_left)} {delimiter} {right_clean}")

    return {
        "output": "\n".join(out_lines),
        "aligned_lines": aligned_count,
        "total_lines": len(raw_lines),
    }
