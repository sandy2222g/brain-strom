"""Pure-stdlib HTTP header name case normalizer."""

from __future__ import annotations

ALLOWED_STYLES = frozenset({"title", "lower", "upper"})


def _convert(name: str, style: str) -> str:
    if style == "lower":
        return name.lower()
    if style == "upper":
        return name.upper()
    return "-".join(part.capitalize() for part in name.split("-"))


def normalize_header_names(raw_headers: str, style: str = "title") -> dict:
    """Normalize HTTP header name casing before ':' on each line."""
    clean_style = style.strip().lower()
    if clean_style not in ALLOWED_STYLES:
        raise ValueError(f"unsupported style: {style}")

    out_lines: list[str] = []
    count = 0
    for line in raw_headers.splitlines():
        if not line.strip():
            continue
        if ":" in line:
            name, value = line.split(":", 1)
            out_lines.append(f"{_convert(name.strip(), clean_style)}:{value}")
            count += 1
        else:
            out_lines.append(line)

    return {"output": "\n".join(out_lines), "count": count, "style": clean_style}
