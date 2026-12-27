from __future__ import annotations

import math


class CableError(ValueError):
    """Invalid cable run."""


def plan_cable(
    segments: list[dict[str, float | int]],
    slack_pct: float = 10.0,
    waste_pct: float = 5.0,
    bend_allowance: float = 0.25,
    spool_len: float = 50.0,
) -> dict[str, object]:
    if not segments:
        raise CableError("segments must not be empty")
    if not math.isfinite(slack_pct) or slack_pct < 0 or not math.isfinite(waste_pct) or waste_pct < 0:
        raise CableError("percentages must be non-negative")
    if not math.isfinite(bend_allowance) or bend_allowance < 0 or not math.isfinite(spool_len) or spool_len <= 0:
        raise CableError("invalid allowance or spool length")
    base = 0.0
    total_bends = 0
    for s in segments:
        ln = float(s["len"])
        bends = int(s.get("bends", 0))
        if not math.isfinite(ln) or ln <= 0 or bends < 0:
            raise CableError("segment length must be positive and bends non-negative")
        base += ln
        total_bends += bends
    with_bends = base + total_bends * bend_allowance
    with_slack = with_bends * (1.0 + slack_pct / 100.0)
    cut_length = with_slack * (1.0 + waste_pct / 100.0)
    spools = math.ceil(cut_length / spool_len)
    return {
        "base_length": round(base, 2),
        "bend_total": round(total_bends * bend_allowance, 2),
        "cut_length": round(cut_length, 2),
        "spool_count": spools,
    }
