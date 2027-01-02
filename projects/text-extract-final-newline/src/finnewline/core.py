from __future__ import annotations

from typing import Any


def check_final_newline(text: str) -> dict[str, Any]:
    """Check trailing newline status and return a string normalized to one trailing LF."""
    if not text:
        return {
            "has_final_newline": False,
            "trailing_newlines": 0,
            "ends_with_crlf": False,
            "fixed": "",
        }

    ends_with_crlf = text.endswith("\r\n")
    stripped = text.rstrip("\r\n")
    tail = text[len(stripped) :]
    trailing_newlines = tail.count("\n")
    has_final_newline = trailing_newlines >= 1
    fixed = stripped + "\n" if stripped else ""

    return {
        "has_final_newline": has_final_newline,
        "trailing_newlines": trailing_newlines,
        "ends_with_crlf": ends_with_crlf,
        "fixed": fixed,
    }
