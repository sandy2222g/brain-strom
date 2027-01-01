from __future__ import annotations

import string
from typing import Any

_VOWELS = "aeiou"
_VOWEL_SET = frozenset(_VOWELS)
_ALPHA_SET = frozenset(string.ascii_lowercase)


def count_vowels(text: str) -> dict[str, Any]:
    """Count ASCII vowels (total and per vowel) and ASCII consonants case-insensitively."""
    by_vowel = dict.fromkeys(_VOWELS, 0)
    consonants = 0

    for ch in text.lower():
        if ch in _VOWEL_SET:
            by_vowel[ch] += 1
        elif ch in _ALPHA_SET:
            consonants += 1

    return {
        "vowels": sum(by_vowel.values()),
        "consonants": consonants,
        "by_vowel": by_vowel,
    }
