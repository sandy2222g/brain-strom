from __future__ import annotations


def count_letter_case(text: str) -> dict[str, int | float]:
    """Count uppercase and lowercase letters and compute uppercase percentage."""
    uppercase = sum(1 for ch in text if ch.isupper())
    lowercase = sum(1 for ch in text if ch.islower())
    total_letters = uppercase + lowercase
    upper_pct = round((uppercase / total_letters) * 100.0, 2) if total_letters > 0 else 0.0
    return {
        "total_letters": total_letters,
        "uppercase": uppercase,
        "lowercase": lowercase,
        "upper_pct": upper_pct,
    }
