"""Pure functions for recipe scaling and unit conversion. Standard library only."""

from __future__ import annotations

import math

# Mass units, expressed in grams.
_MASS_G = {
    "g": 1.0,
    "kg": 1000.0,
    "oz": 28.3495,
    "lb": 453.592,
}

# Volume units, expressed in millilitres.
_VOLUME_ML = {
    "ml": 1.0,
    "l": 1000.0,
    "cup": 240.0,
    "tbsp": 15.0,
    "tsp": 5.0,
}


def _check_servings(servings: int, name: str) -> None:
    if isinstance(servings, bool) or not isinstance(servings, (int, float)):
        raise ValueError(f"{name} must be a number")
    if not math.isfinite(servings) or servings < 1:
        raise ValueError(f"{name} must be a finite number of at least 1")


def scale(amount: float, from_servings: int, to_servings: int) -> float:
    """Return ``amount`` scaled from ``from_servings`` to ``to_servings``."""
    if not math.isfinite(amount):
        raise ValueError("amount must be finite")
    _check_servings(from_servings, "from_servings")
    _check_servings(to_servings, "to_servings")
    return amount * to_servings / from_servings


def convert(amount: float, from_unit: str, to_unit: str) -> float:
    """Convert ``amount`` from ``from_unit`` to ``to_unit``.

    Mass converts to mass and volume to volume. Mixing the two, or using an
    unknown unit, raises ``ValueError``.
    """
    if not math.isfinite(amount):
        raise ValueError("amount must be finite")

    if from_unit in _MASS_G and to_unit in _MASS_G:
        base = amount * _MASS_G[from_unit]
        return base / _MASS_G[to_unit]

    if from_unit in _VOLUME_ML and to_unit in _VOLUME_ML:
        base = amount * _VOLUME_ML[from_unit]
        return base / _VOLUME_ML[to_unit]

    known = set(_MASS_G) | set(_VOLUME_ML)
    for unit in (from_unit, to_unit):
        if unit not in known:
            raise ValueError(f"unknown unit: {unit!r}")

    raise ValueError(f"cannot convert between mass and volume: {from_unit!r} to {to_unit!r}")


def format_amount(x: float) -> str:
    """Format ``x`` with up to 2 decimals and no trailing zeros."""
    if not math.isfinite(x):
        raise ValueError("amount must be finite")
    text = f"{round(x, 2):.2f}".rstrip("0").rstrip(".")
    if text in ("-0", ""):
        return "0"
    return text
