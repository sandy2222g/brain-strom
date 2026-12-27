"""Pure stdlib compound duration parser."""

from __future__ import annotations

import re

_UNIT_SECONDS = {
    "d": 86400.0,
    "h": 3600.0,
    "m": 60.0,
    "s": 1.0,
    "ms": 0.001,
}

_TOKEN_RE = re.compile(r"(\d+(?:\.\d+)?)\s*(ms|d|h|m|s)", re.IGNORECASE)


def parse_duration(text: str) -> dict:
    """Parse a compound duration string into multiple representations."""
    raw = text.strip()
    if not raw:
        raise ValueError("duration text must not be empty")

    pos = 0
    total_seconds = 0.0
    matched_any = False
    for match in _TOKEN_RE.finditer(raw):
        if raw[pos : match.start()].strip():
            raise ValueError(f"unexpected token near {raw[pos : match.start()]!r}")
        value = float(match.group(1))
        unit = match.group(2).lower()
        total_seconds += value * _UNIT_SECONDS[unit]
        pos = match.end()
        matched_any = True

    if not matched_any or raw[pos:].strip():
        raise ValueError(f"invalid duration: {text!r}")

    total_ms = round(total_seconds * 1000)
    whole_secs = int(total_seconds)
    days, rem = divmod(whole_secs, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, seconds = divmod(rem, 60)
    millis = total_ms % 1000

    human_parts: list[str] = []
    if days:
        human_parts.append(f"{days}d")
    if hours:
        human_parts.append(f"{hours}h")
    if minutes:
        human_parts.append(f"{minutes}m")
    if seconds or not human_parts and not millis:
        human_parts.append(f"{seconds}s")
    if millis:
        human_parts.append(f"{millis}ms")

    iso_date = f"{days}D" if days else ""
    iso_time_parts: list[str] = []
    if hours:
        iso_time_parts.append(f"{hours}H")
    if minutes:
        iso_time_parts.append(f"{minutes}M")
    if seconds or millis or (not iso_date and not iso_time_parts):
        if millis:
            sec_str = f"{seconds + millis / 1000:.3f}".rstrip("0").rstrip(".")
            iso_time_parts.append(f"{sec_str}S")
        else:
            iso_time_parts.append(f"{seconds}S")
    iso8601 = f"P{iso_date}" + (f"T{''.join(iso_time_parts)}" if iso_time_parts else "")

    total_hours = whole_secs // 3600
    clock = f"{total_hours:02d}:{minutes:02d}:{seconds:02d}"

    return {
        "total_seconds": round(total_seconds, 6),
        "total_ms": total_ms,
        "human": " ".join(human_parts),
        "iso8601": iso8601,
        "clock": clock,
    }
