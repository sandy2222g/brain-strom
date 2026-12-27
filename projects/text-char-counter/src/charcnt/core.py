from __future__ import annotations

import string

_PUNCTUATION = frozenset(string.punctuation)


def count_chars(text: str) -> dict[str, int]:
    """Count characters by category, lines, and UTF-8 byte length."""
    total = len(text)
    whitespace = sum(1 for ch in text if ch.isspace())
    letters = sum(1 for ch in text if ch.isalpha())
    digits = sum(1 for ch in text if ch.isdigit())
    punctuation = sum(1 for ch in text if ch in _PUNCTUATION)
    uppercase = sum(1 for ch in text if ch.isupper())
    lowercase = sum(1 for ch in text if ch.islower())
    ascii_count = sum(1 for ch in text if ch.isascii())
    non_ascii = total - ascii_count
    lines = len(text.splitlines()) if text else 0
    utf8_bytes = len(text.encode("utf-8"))

    return {
        "total": total,
        "no_spaces": total - whitespace,
        "letters": letters,
        "digits": digits,
        "whitespace": whitespace,
        "punctuation": punctuation,
        "uppercase": uppercase,
        "lowercase": lowercase,
        "ascii": ascii_count,
        "non_ascii": non_ascii,
        "lines": lines,
        "utf8_bytes": utf8_bytes,
    }
