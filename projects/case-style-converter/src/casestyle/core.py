"""Pure stdlib identifier case-style converter."""

from __future__ import annotations

import re

_BOUNDARY_RE = re.compile(r"([A-Z]+)([A-Z][a-z])|([a-z0-9])([A-Z])")
_TOKEN_RE = re.compile(r"[a-zA-Z0-9]+")


def split_words(text: str) -> list[str]:
    """Split an identifier or phrase into lowercase word tokens."""
    expanded = _BOUNDARY_RE.sub(lambda m: f"{m.group(1) or m.group(3)} {m.group(2) or m.group(4)}", text)
    return [tok.lower() for tok in _TOKEN_RE.findall(expanded)]


def convert_all(text: str) -> dict[str, str]:
    """Convert ``text`` into common programming and prose case styles."""
    words = split_words(text)
    if not words:
        raise ValueError("input must contain at least one alphanumeric word")
    return {
        "snake_case": "_".join(words),
        "camelCase": words[0] + "".join(w.capitalize() for w in words[1:]),
        "PascalCase": "".join(w.capitalize() for w in words),
        "kebab-case": "-".join(words),
        "CONSTANT_CASE": "_".join(w.upper() for w in words),
        "Title Case": " ".join(w.capitalize() for w in words),
    }
