"""Pure stdlib SI/IEC byte size converter."""

from __future__ import annotations

import math

_SI_UNITS = (
    ("KB", 1000**1),
    ("MB", 1000**2),
    ("GB", 1000**3),
    ("TB", 1000**4),
)

_IEC_UNITS = (
    ("KiB", 1024**1),
    ("MiB", 1024**2),
    ("GiB", 1024**3),
    ("TiB", 1024**4),
)

_LOOKUP: dict[str, int] = {"b": 1}
for _label, _factor in _SI_UNITS + _IEC_UNITS:
    _LOOKUP[_label.lower()] = _factor


def _human(byte_count: int, units: tuple[tuple[str, int], ...]) -> str:
    if byte_count < units[0][1]:
        return f"{byte_count} B"
    chosen_label, chosen_factor = units[0]
    for label, factor in units:
        if byte_count >= factor:
            chosen_label, chosen_factor = label, factor
    return f"{round(byte_count / chosen_factor, 2)} {chosen_label}"


def convert_bytes(value: float, unit: str = "B") -> dict:
    """Convert ``value`` in ``unit`` into exact bytes plus SI and IEC tables."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("value must be a number")
    if not math.isfinite(value) or value < 0:
        raise ValueError("value must be finite and >= 0")

    key = unit.strip().lower()
    if key not in _LOOKUP:
        raise ValueError(f"unknown unit: {unit!r}")

    total_bytes = round(value * _LOOKUP[key])
    si = {label: round(total_bytes / factor, 4) for label, factor in _SI_UNITS}
    iec = {label: round(total_bytes / factor, 4) for label, factor in _IEC_UNITS}

    return {
        "bytes": total_bytes,
        "si": si,
        "iec": iec,
        "human_si": _human(total_bytes, _SI_UNITS),
        "human_iec": _human(total_bytes, _IEC_UNITS),
    }
