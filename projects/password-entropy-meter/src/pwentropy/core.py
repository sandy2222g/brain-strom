"""Pure stdlib password entropy estimator."""

from __future__ import annotations

import math
import string


def _strength_label(bits: float) -> str:
    if bits < 28:
        return "very_weak"
    if bits < 36:
        return "weak"
    if bits < 60:
        return "fair"
    if bits < 80:
        return "strong"
    return "very_strong"


def estimate_entropy(password: str) -> dict:
    """Estimate character-pool entropy (bits) and strength for ``password``."""
    has_lower = any(ch in string.ascii_lowercase for ch in password)
    has_upper = any(ch in string.ascii_uppercase for ch in password)
    has_digits = any(ch in string.digits for ch in password)
    has_symbols = any(ch in string.punctuation for ch in password)
    has_other = any(
        ch not in string.ascii_letters and ch not in string.digits and ch not in string.punctuation
        for ch in password
    )

    pool_size = (
        (26 if has_lower else 0)
        + (26 if has_upper else 0)
        + (10 if has_digits else 0)
        + (32 if has_symbols else 0)
        + (64 if has_other else 0)
    )
    entropy_bits = round(len(password) * math.log2(pool_size), 2) if password and pool_size else 0.0

    suggestions: list[str] = []
    if len(password) < 12:
        suggestions.append("Use at least 12 characters.")
    if not has_upper:
        suggestions.append("Add uppercase letters.")
    if not has_lower:
        suggestions.append("Add lowercase letters.")
    if not has_digits:
        suggestions.append("Add digits.")
    if not has_symbols:
        suggestions.append("Add symbols.")

    return {
        "length": len(password),
        "pool_size": pool_size,
        "entropy_bits": entropy_bits,
        "strength": _strength_label(entropy_bits),
        "classes": {
            "lower": has_lower,
            "upper": has_upper,
            "digits": has_digits,
            "symbols": has_symbols,
            "other": has_other,
        },
        "suggestions": suggestions,
    }
