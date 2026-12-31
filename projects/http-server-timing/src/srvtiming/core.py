"""Core logic for parsing HTTP Server-Timing headers."""

from __future__ import annotations

import re
from typing import Any

_PARAM_RE = re.compile(r'([A-Za-z0-9\-_]+)\s*=\s*(?:"([^"]*)"|([^;\s]*))')


def parse_server_timing(header: str) -> dict[str, Any]:
    """Parse an HTTP Server-Timing header value."""
    if not isinstance(header, str) or not header.strip():
        msg = "Server-Timing header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("server-timing:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Server-Timing header must contain at least one metric."
        raise ValueError(msg)

    metrics: list[dict[str, Any]] = []
    total_dur = 0.0
    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        pieces = segment.split(";", 1)
        name = pieces[0].strip()
        if not name:
            continue
        dur: float | None = None
        desc: str | None = None
        if len(pieces) == 2:
            for pmatch in _PARAM_RE.finditer(pieces[1]):
                key = pmatch.group(1).lower()
                val = pmatch.group(2) if pmatch.group(2) is not None else pmatch.group(3)
                if key == "dur":
                    try:
                        dur = float(val)
                    except ValueError as exc:
                        msg = f"Invalid dur value for metric {name!r}: {val!r}"
                        raise ValueError(msg) from exc
                    total_dur += dur
                elif key == "desc":
                    desc = val
        metrics.append({"name": name, "dur": dur, "desc": desc})

    if not metrics:
        msg = "Server-Timing header must contain at least one metric."
        raise ValueError(msg)

    return {
        "metrics": metrics,
        "total_dur_ms": round(total_dur, 3),
        "count": len(metrics),
    }
