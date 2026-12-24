from __future__ import annotations

import math


class RunwayError(ValueError):
    """Invalid runway input."""


def compute_runway(savings: float, monthly_costs: list[float], cuts: list[float] | None = None) -> dict[str, object]:
    if not math.isfinite(savings) or savings < 0:
        raise RunwayError("savings must be non-negative")
    if not monthly_costs or any(not math.isfinite(c) or c < 0 for c in monthly_costs):
        raise RunwayError("monthly_costs must be non-empty non-negative numbers")
    burn = sum(monthly_costs)
    if burn <= 0:
        raise RunwayError("total monthly cost must be positive")
    scenarios = []
    for cut in cuts or []:
        if not math.isfinite(cut) or cut < 0:
            raise RunwayError("cut must be non-negative")
        adj = max(0.0, burn - cut)
        months = round(savings / adj, 2) if adj > 0 else None
        scenarios.append({"cut": round(cut, 2), "burn": round(adj, 2), "months": months})
    return {"burn": round(burn, 2), "months": round(savings / burn, 2), "scenarios": scenarios}
