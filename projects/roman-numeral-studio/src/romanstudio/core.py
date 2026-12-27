"""Pure stdlib canonical Roman numeral converter."""

from __future__ import annotations

_INT_TO_ROMAN = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)

_ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def int_to_roman(n: int) -> str:
    """Convert an integer ``1 <= n <= 3999`` to its canonical Roman numeral."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 1 or n > 3999:
        raise ValueError("n must be between 1 and 3999")

    remaining = n
    parts: list[str] = []
    for value, symbol in _INT_TO_ROMAN:
        count, remaining = divmod(remaining, value)
        if count:
            parts.append(symbol * count)
    return "".join(parts)


def roman_to_int(text: str) -> int:
    """Convert a canonical Roman numeral string to an integer."""
    upper = text.strip().upper()
    if not upper:
        raise ValueError("roman numeral must not be empty")
    if any(ch not in _ROMAN_VALUES for ch in upper):
        raise ValueError(f"invalid characters in Roman numeral: {text!r}")

    total = 0
    prev = 0
    for ch in reversed(upper):
        val = _ROMAN_VALUES[ch]
        if val < prev:
            total -= val
        else:
            total += val
            prev = val

    if total < 1 or total > 3999 or int_to_roman(total) != upper:
        raise ValueError(f"non-canonical Roman numeral: {text!r}")
    return total
