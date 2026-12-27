"""Pure stdlib SVG status badge renderer."""

from __future__ import annotations

import html
import re

NAMED_COLORS: dict[str, str] = {
    "green": "#16a34a",
    "blue": "#2563eb",
    "red": "#dc2626",
    "orange": "#ea580c",
    "yellow": "#ca8a04",
    "purple": "#7c3aed",
    "gray": "#4b5563",
}

_HEX_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


def _resolve_color(color: str) -> str:
    raw = color.strip().lower()
    if raw in NAMED_COLORS:
        return NAMED_COLORS[raw]
    if _HEX_RE.match(raw):
        return raw
    raise ValueError(f"unsupported color: {color!r}")


def render_badge_svg(label: str, message: str, color: str = "blue") -> dict:
    """Render a flat SVG status badge and return its markup and dimensions."""
    clean_label = label.strip()
    clean_msg = message.strip()
    if not clean_label or not clean_msg:
        raise ValueError("label and message must not be empty")

    color_hex = _resolve_color(color)
    label_w = max(40, len(clean_label) * 7 + 16)
    msg_w = max(40, len(clean_msg) * 7 + 16)
    total_w = label_w + msg_w
    height = 20

    esc_label = html.escape(clean_label)
    esc_msg = html.escape(clean_msg)
    label_x = label_w / 2
    msg_x = label_w + msg_w / 2

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{height}" role="img" '
        f'aria-label="{esc_label}: {esc_msg}">'
        f'<rect width="{label_w}" height="{height}" fill="#374151"/>'
        f'<rect x="{label_w}" width="{msg_w}" height="{height}" fill="{color_hex}"/>'
        f'<g fill="#ffffff" text-anchor="middle" font-family="Verdana,Geneva,sans-serif" font-size="11">'
        f'<text x="{label_x:.1f}" y="14">{esc_label}</text>'
        f'<text x="{msg_x:.1f}" y="14">{esc_msg}</text>'
        f"</g></svg>"
    )
    return {"svg": svg, "width": total_w, "height": height, "color_hex": color_hex}
