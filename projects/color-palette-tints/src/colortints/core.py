"""Pure stdlib color tint, shade, and complementary palette generator."""

from __future__ import annotations


def _parse_hex(color: str) -> tuple[int, int, int]:
    raw = color.strip().removeprefix("#")
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    if len(raw) != 6:
        raise ValueError(f"invalid hex color: {color!r}")
    try:
        return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)
    except ValueError as exc:
        raise ValueError(f"invalid hex color: {color!r}") from exc


def _to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02x}{g:02x}{b:02x}"


def _blend(rgb: tuple[int, int, int], target: tuple[int, int, int], ratio: float) -> str:
    r = round(rgb[0] + (target[0] - rgb[0]) * ratio)
    g = round(rgb[1] + (target[1] - rgb[1]) * ratio)
    b = round(rgb[2] + (target[2] - rgb[2]) * ratio)
    return _to_hex(r, g, b)


def generate_palette(hex_color: str, steps: int = 5) -> dict:
    """Generate tints, shades, and the complementary color for ``hex_color``."""
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 2 or steps > 10:
        raise ValueError("steps must be an integer between 2 and 10")

    rgb = _parse_hex(hex_color)
    base = _to_hex(*rgb)
    complementary = _to_hex(255 - rgb[0], 255 - rgb[1], 255 - rgb[2])
    tints = [_blend(rgb, (255, 255, 255), i / steps) for i in range(1, steps + 1)]
    shades = [_blend(rgb, (0, 0, 0), i / steps) for i in range(1, steps + 1)]

    return {
        "base": base,
        "rgb": list(rgb),
        "complementary": complementary,
        "tints": tints,
        "shades": shades,
    }
