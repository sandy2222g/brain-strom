"""Pure stdlib palindrome and anagram checker."""

from __future__ import annotations


def _normalize(text: str) -> str:
    return "".join(ch.lower() for ch in text if ch.isalnum())


def check_palindrome(text: str) -> dict:
    """Check whether ``text`` reads the same forwards and backwards."""
    norm = _normalize(text)
    if not norm:
        raise ValueError("text must contain at least one alphanumeric character")
    rev = norm[::-1]
    return {
        "is_palindrome": norm == rev,
        "normalized": norm,
        "reversed": rev,
    }


def check_anagram(left: str, right: str) -> dict:
    """Check whether ``left`` and ``right`` are anagrams."""
    left_norm = _normalize(left)
    right_norm = _normalize(right)
    if not left_norm or not right_norm:
        raise ValueError("both inputs must contain at least one alphanumeric character")
    return {
        "is_anagram": sorted(left_norm) == sorted(right_norm),
        "left_normalized": left_norm,
        "right_normalized": right_norm,
    }
