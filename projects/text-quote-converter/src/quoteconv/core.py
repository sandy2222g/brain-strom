from __future__ import annotations

_OPEN_AFTER = frozenset(" \t\r\n([{-–—")
_STRAIGHT_MAP = {
    "\u201c": '"',
    "\u201d": '"',
    "\u2018": "'",
    "\u2019": "'",
}


def convert_quotes(text: str, style: str = "straight") -> dict[str, str | int]:
    """Convert smart/curly quotes to straight quotes, or vice versa."""
    if style not in {"straight", "curly"}:
        raise ValueError(f"Unsupported style: {style!r}. Expected 'straight' or 'curly'.")

    out: list[str] = []
    changed = 0

    if style == "straight":
        for ch in text:
            replacement = _STRAIGHT_MAP.get(ch)
            if replacement is not None:
                out.append(replacement)
                changed += 1
            else:
                out.append(ch)
    else:
        for i, ch in enumerate(text):
            if ch == '"':
                is_open = i == 0 or text[i - 1] in _OPEN_AFTER
                out.append("\u201c" if is_open else "\u201d")
                changed += 1
            elif ch == "'":
                is_open = i == 0 or text[i - 1] in _OPEN_AFTER
                out.append("\u2018" if is_open else "\u2019")
                changed += 1
            else:
                out.append(ch)

    return {
        "output": "".join(out),
        "style": style,
        "changed_count": changed,
    }
