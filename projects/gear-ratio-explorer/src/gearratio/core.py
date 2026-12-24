from __future__ import annotations

import math


class GearError(ValueError):
    """Invalid drivetrain input."""


def ratio_matrix(
    chainrings: list[int], cogs: list[int], wheel_mm: float = 2105.0, cadence: float = 90.0
) -> dict[str, object]:
    if not chainrings or not cogs:
        raise GearError("chainrings and cogs must not be empty")
    if any(r <= 0 for r in chainrings) or any(g <= 0 for g in cogs):
        raise GearError("tooth counts must be positive")
    if not math.isfinite(wheel_mm) or wheel_mm <= 0 or not math.isfinite(cadence) or cadence <= 0:
        raise GearError("wheel_mm and cadence must be positive")
    rows = []
    for ring in chainrings:
        cells = []
        for cog in cogs:
            ratio = ring / cog
            kmh = ratio * (wheel_mm / 1_000_000.0) * cadence * 60.0
            cells.append({"cog": cog, "ratio": round(ratio, 2), "kmh": round(kmh, 1)})
        rows.append({"chainring": ring, "cells": cells})
    return {"chainrings": chainrings, "cogs": cogs, "rows": rows}
