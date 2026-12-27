from __future__ import annotations

import re

_MULTI_SPACE_RE = re.compile(r"[ \t]+")


def clean_whitespace(
    text: str,
    trim_lines: bool = True,
    collapse_spaces: bool = False,
    collapse_blanks: bool = True,
) -> dict[str, str | int]:
    """Trim line whitespace, optionally collapsing repeated spaces and blank lines."""
    original_chars = len(text)
    if not text:
        return {
            "output": "",
            "original_chars": 0,
            "cleaned_chars": 0,
            "removed_chars": 0,
        }

    lines = text.splitlines()
    processed: list[str] = []
    prev_blank = False

    for line in lines:
        current = line.strip() if trim_lines else line
        if collapse_spaces:
            current = _MULTI_SPACE_RE.sub(" ", current)
        is_blank = current.strip() == ""
        if collapse_blanks and is_blank:
            if prev_blank:
                continue
            prev_blank = True
            processed.append("")
        else:
            prev_blank = False
            processed.append(current)

    output = "\n".join(processed)
    cleaned_chars = len(output)
    return {
        "output": output,
        "original_chars": original_chars,
        "cleaned_chars": cleaned_chars,
        "removed_chars": original_chars - cleaned_chars,
    }
