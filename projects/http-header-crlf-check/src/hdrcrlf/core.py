"""Pure-stdlib HTTP header CRLF/NUL injection checker."""

from __future__ import annotations

_BAD_CHARS = (("\r", "CR"), ("\n", "LF"), ("\x00", "NUL"))


def check_header_injection(value: str) -> dict:
    """Detect CR, LF, or NUL characters that could enable HTTP header injection."""
    found = [label for ch, label in _BAD_CHARS if ch in value]
    sanitized = value.replace("\r", "").replace("\n", "").replace("\x00", "")
    return {"safe": not found, "found": found, "sanitized": sanitized}
