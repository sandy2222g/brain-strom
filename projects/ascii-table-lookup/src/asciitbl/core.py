"""Pure stdlib ASCII code lookup and text inspector."""

from __future__ import annotations

import string

_CONTROL_NAMES = {
    0: "NUL", 1: "SOH", 2: "STX", 3: "ETX", 4: "EOT", 5: "ENQ", 6: "ACK", 7: "BEL",
    8: "BS", 9: "TAB", 10: "LF", 11: "VT", 12: "FF", 13: "CR", 14: "SO", 15: "SI",
    16: "DLE", 17: "DC1", 18: "DC2", 19: "DC3", 20: "DC4", 21: "NAK", 22: "SYN", 23: "ETB",
    24: "CAN", 25: "EM", 26: "SUB", 27: "ESC", 28: "FS", 29: "GS", 30: "RS", 31: "US",
    127: "DEL",
}


def _describe_char(code: int, ch: str) -> tuple[str, str]:
    if code in _CONTROL_NAMES:
        return _CONTROL_NAMES[code], "control"
    if code == 32:
        return "SPACE", "space"
    if ch in string.digits:
        return ch, "digit"
    if ch in string.ascii_uppercase:
        return ch, "uppercase"
    if ch in string.ascii_lowercase:
        return ch, "lowercase"
    if code < 128:
        return ch, "punctuation"
    return "UNICODE", "non-ascii"


def lookup_code(code: int) -> dict:
    """Return metadata for an ASCII code point (0..127)."""
    if isinstance(code, bool) or not isinstance(code, int) or code < 0 or code > 127:
        raise ValueError("code must be an integer between 0 and 127")
    ch = chr(code)
    name, category = _describe_char(code, ch)
    return {
        "dec": code,
        "hex": f"0x{code:02X}",
        "oct": f"0o{code:03o}",
        "bin": f"{code:08b}",
        "char": ch if category != "control" else "",
        "name": name,
        "category": category,
    }


def inspect_text(text: str) -> list[dict]:
    """Return per-character ASCII/Unicode breakdown for ``text``."""
    items: list[dict] = []
    for ch in text:
        code = ord(ch)
        if code <= 127:
            items.append(lookup_code(code))
        else:
            items.append(
                {
                    "dec": code,
                    "hex": f"U+{code:04X}",
                    "oct": f"0o{code:o}",
                    "bin": bin(code)[2:],
                    "char": ch,
                    "name": "UNICODE",
                    "category": "non-ascii",
                }
            )
    return items
