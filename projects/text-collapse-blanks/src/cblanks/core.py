from __future__ import annotations


def collapse_blanks(text: str, max_consecutive: int = 1) -> dict[str, str | int]:
    """Collapse consecutive blank lines to at most max_consecutive."""
    if max_consecutive < 0:
        raise ValueError("max_consecutive must be >= 0.")

    if not text:
        return {
            "output": "",
            "removed_lines": 0,
            "original_lines": 0,
            "output_lines": 0,
        }

    lines = text.splitlines()
    out: list[str] = []
    blank_run = 0

    for line in lines:
        if not line.strip():
            blank_run += 1
            if blank_run <= max_consecutive:
                out.append("")
        else:
            blank_run = 0
            out.append(line)

    return {
        "output": "\n".join(out),
        "removed_lines": len(lines) - len(out),
        "original_lines": len(lines),
        "output_lines": len(out),
    }
