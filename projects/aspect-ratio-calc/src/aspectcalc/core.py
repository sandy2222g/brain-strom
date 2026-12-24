"""Pure stdlib aspect ratio and proportional resize calculator."""

from __future__ import annotations

import math


def _check_pos_int(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be an integer >= 1")


def compute_ratio(
    width: int,
    height: int,
    target_width: int | None = None,
    target_height: int | None = None,
) -> dict:
    """Compute simplified aspect ratio and optional proportional resize."""
    _check_pos_int(width, "width")
    _check_pos_int(height, "height")
    if target_width is not None:
        _check_pos_int(target_width, "target_width")
    if target_height is not None:
        _check_pos_int(target_height, "target_height")

    divisor = math.gcd(width, height)
    ratio_w = width // divisor
    ratio_h = height // divisor

    if width > height:
        orientation = "landscape"
    elif height > width:
        orientation = "portrait"
    else:
        orientation = "square"

    resized: dict[str, int] | None = None
    if target_width is not None and target_height is None:
        resized = {
            "width": target_width,
            "height": max(1, round(target_width * height / width)),
        }
    elif target_height is not None and target_width is None:
        resized = {
            "width": max(1, round(target_height * width / height)),
            "height": target_height,
        }
    elif target_width is not None and target_height is not None:
        resized = {"width": target_width, "height": target_height}

    return {
        "width": width,
        "height": height,
        "ratio": f"{ratio_w}:{ratio_h}",
        "ratio_w": ratio_w,
        "ratio_h": ratio_h,
        "decimal": round(width / height, 4),
        "orientation": orientation,
        "css": f"{ratio_w} / {ratio_h}",
        "resized": resized,
    }
