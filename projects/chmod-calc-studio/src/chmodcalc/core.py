"""Pure stdlib Unix chmod permission converter."""

from __future__ import annotations

_SCOPES = ("owner", "group", "other")


def _build_result(digits: list[int], prefix: str = "") -> dict:
    parts: list[str] = []
    matrix: dict[str, dict[str, bool]] = {}
    for scope, d in zip(_SCOPES, digits, strict=True):
        r = bool(d & 4)
        w = bool(d & 2)
        x = bool(d & 1)
        parts.append(("r" if r else "-") + ("w" if w else "-") + ("x" if x else "-"))
        matrix[scope] = {"read": r, "write": w, "execute": x}

    octal_str = prefix + "".join(str(d) for d in digits)
    return {
        "octal": octal_str,
        "symbolic": "".join(parts),
        "owner": parts[0],
        "group": parts[1],
        "other": parts[2],
        "matrix": matrix,
    }


def from_octal(octal: str) -> dict:
    """Parse a 3-digit or 4-digit Unix octal permission string."""
    text = octal.strip()
    if len(text) not in (3, 4) or any(ch not in "01234567" for ch in text):
        raise ValueError("octal must be 3 or 4 digits between 0 and 7")
    if len(text) == 4:
        prefix = text[0]
        digits = [int(ch) for ch in text[1:]]
    else:
        prefix = ""
        digits = [int(ch) for ch in text]
    return _build_result(digits, prefix=prefix)


def from_symbolic(symbolic: str) -> dict:
    """Parse a 9-char or 10-char Unix symbolic permission string."""
    text = symbolic.strip()
    if len(text) == 10:
        if text[0] not in "-dlcbps":
            raise ValueError("invalid file type prefix in symbolic permission")
        perms = text[1:]
    elif len(text) == 9:
        perms = text
    else:
        raise ValueError("symbolic permission must be 9 or 10 characters")

    digits: list[int] = []
    for i in range(0, 9, 3):
        chunk = perms[i : i + 3]
        if chunk[0] not in ("r", "-") or chunk[1] not in ("w", "-") or chunk[2] not in ("x", "-"):
            raise ValueError(f"invalid permission triplet: {chunk!r}")
        value = (4 if chunk[0] == "r" else 0) + (2 if chunk[1] == "w" else 0) + (1 if chunk[2] == "x" else 0)
        digits.append(value)
    return _build_result(digits)
