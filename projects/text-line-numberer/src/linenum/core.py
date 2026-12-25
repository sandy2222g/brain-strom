from __future__ import annotations


def number_lines(
    text: str,
    start: int = 1,
    separator: str = ": ",
    pad: bool = True,
    skip_blank: bool = False,
) -> dict[str, str | int]:
    """Add line numbers to multiline text."""
    if not text:
        return {"output": "", "numbered_count": 0, "total_lines": 0}

    lines = text.splitlines()
    to_number = sum(1 for line in lines if not (skip_blank and not line.strip()))
    max_num = start + max(to_number - 1, 0)
    width = len(str(max_num)) if pad else 0

    out: list[str] = []
    current = start
    numbered = 0

    for line in lines:
        if skip_blank and not line.strip():
            out.append(line)
            continue
        num_str = str(current).rjust(width) if pad else str(current)
        out.append(f"{num_str}{separator}{line}")
        current += 1
        numbered += 1

    return {
        "output": "\n".join(out),
        "numbered_count": numbered,
        "total_lines": len(lines),
    }
