from __future__ import annotations

import math


class AspectError(ValueError):
    """Invalid dimension input."""


def scale_dimensions(
    width: int, height: int, target_width: int | None = None, target_height: int | None = None
) -> dict[str, object]:
    if width <= 0 or height <= 0:
        raise AspectError("width and height must be positive")
    g = math.gcd(width, height)
    rw, rh = width // g, height // g
    out_w, out_h = width, height
    if target_width is not None:
        if target_width <= 0:
            raise AspectError("target_width must be positive")
        out_w = target_width
        out_h = round(target_width * height / width)
    elif target_height is not None:
        if target_height <= 0:
            raise AspectError("target_height must be positive")
        out_h = target_height
        out_w = round(target_height * width / height)
    return {"ratio": f"{rw}:{rh}", "width": out_w, "height": out_h}
