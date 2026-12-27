"""Pure stdlib radix converter (bases 2..36)."""

from __future__ import annotations

_DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _encode_base(num: int, base: int) -> str:
    if num == 0:
        return "0"
    neg = num < 0
    n = -num if neg else num
    chars: list[str] = []
    while n:
        n, rem = divmod(n, base)
        chars.append(_DIGITS[rem])
    if neg:
        chars.append("-")
    return "".join(reversed(chars))


def convert_base(value: str, from_base: int = 10, to_base: int = 16) -> dict:
    """Convert ``value`` from ``from_base`` to ``to_base`` (2..36)."""
    if isinstance(from_base, bool) or not isinstance(from_base, int) or not (2 <= from_base <= 36):
        raise ValueError("from_base must be an integer between 2 and 36")
    if isinstance(to_base, bool) or not isinstance(to_base, int) or not (2 <= to_base <= 36):
        raise ValueError("to_base must be an integer between 2 and 36")

    raw = value.strip()
    if not raw:
        raise ValueError("value must not be empty")

    try:
        dec = int(raw, from_base)
    except ValueError as exc:
        raise ValueError(f"invalid base-{from_base} integer: {value!r}") from exc

    return {
        "input": raw,
        "decimal": dec,
        "converted": _encode_base(dec, to_base),
        "binary": _encode_base(dec, 2),
        "octal": _encode_base(dec, 8),
        "hex": _encode_base(dec, 16),
    }
