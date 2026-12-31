from __future__ import annotations

import re

_VALID_TARGETS = frozenset({"snake", "camel", "kebab", "pascal"})
_SEP_RE = re.compile(r"[_-]+")
_CAMEL_1 = re.compile(r"([A-Z]+)([A-Z][a-z])")
_CAMEL_2 = re.compile(r"([a-z0-9])([A-Z])")


def _split_words(token: str) -> list[str]:
    spaced = _SEP_RE.sub(" ", token)
    spaced = _CAMEL_1.sub(r"\1 \2", spaced)
    spaced = _CAMEL_2.sub(r"\1 \2", spaced)
    return [w.lower() for w in spaced.split() if w]


def _convert_one(token: str, target: str) -> str:
    words = _split_words(token)
    if not words:
        return token
    if target == "snake":
        return "_".join(words)
    if target == "kebab":
        return "-".join(words)
    if target == "pascal":
        return "".join(w.capitalize() for w in words)
    return words[0] + "".join(w.capitalize() for w in words[1:])


def convert_identifiers(text: str, target: str = "snake") -> dict[str, str | int]:
    """Convert each whitespace-separated identifier to snake, camel, kebab, or pascal case."""
    if target not in _VALID_TARGETS:
        raise ValueError(
            f"Unsupported target: {target!r}. Expected one of: {', '.join(sorted(_VALID_TARGETS))}."
        )

    tokens = text.split()
    converted = [_convert_one(tok, target) for tok in tokens]
    return {
        "output": " ".join(converted),
        "target": target,
        "count": len(converted),
    }
