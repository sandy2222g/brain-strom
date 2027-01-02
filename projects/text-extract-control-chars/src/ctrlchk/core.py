from __future__ import annotations

from typing import Any


def _is_disallowed_control(ch: str) -> bool:
    code = ord(ch)
    return (code < 32 and ch not in "\t\n\r") or code == 127


def check_control_chars(text: str) -> dict[str, Any]:
    """Detect disallowed ASCII control characters and return stripped text."""
    codes: list[int] = []
    kept: list[str] = []

    for ch in text:
        if _is_disallowed_control(ch):
            codes.append(ord(ch))
        else:
            kept.append(ch)

    return {
        "clean": len(codes) == 0,
        "count": len(codes),
        "codes": codes,
        "stripped": "".join(kept),
    }
