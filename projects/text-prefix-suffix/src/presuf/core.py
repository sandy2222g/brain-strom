from __future__ import annotations


def wrap_lines(
    text: str,
    prefix: str = "",
    suffix: str = "",
    skip_blank: bool = True,
    trim: bool = False,
) -> dict[str, str | int]:
    """Apply prefix and suffix to each line of text."""
    if not text:
        return {"output": "", "modified_lines": 0, "total_lines": 0}

    lines = text.splitlines()
    out: list[str] = []
    modified = 0

    for line in lines:
        if skip_blank and not line.strip():
            out.append(line)
            continue
        body = line.strip() if trim else line
        new_line = f"{prefix}{body}{suffix}"
        if new_line != line:
            modified += 1
        out.append(new_line)

    return {
        "output": "\n".join(out),
        "modified_lines": modified,
        "total_lines": len(lines),
    }
