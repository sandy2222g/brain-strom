from __future__ import annotations

import math


class CutError(ValueError):
    """Invalid cutlist input."""


def pack_cuts(stock_lengths: list[float], cuts: list[float], kerf: float = 0.0) -> dict[str, object]:
    if not stock_lengths or not cuts:
        raise CutError("stock_lengths and cuts must not be empty")
    if not math.isfinite(kerf) or kerf < 0:
        raise CutError("kerf must be non-negative")
    if any(not math.isfinite(s) or s <= 0 for s in stock_lengths) or any(not math.isfinite(c) or c <= 0 for c in cuts):
        raise CutError("lengths must be positive")
    stocks = sorted(stock_lengths)
    if max(cuts) > max(stocks):
        raise CutError("a cut exceeds the longest stock board")
    bins: list[dict[str, object]] = []
    for c in sorted(cuts, reverse=True):
        placed = False
        for b in bins:
            needed = c + (kerf if b["cuts"] else 0.0)
            if float(b["remaining"]) >= needed:  # type: ignore[arg-type]
                b["cuts"].append(c)  # type: ignore[attr-defined]
                b["remaining"] = round(float(b["remaining"]) - needed, 3)  # type: ignore[arg-type]
                placed = True
                break
        if not placed:
            pick = next(s for s in stocks if s >= c)
            bins.append({"stock": pick, "cuts": [c], "remaining": round(pick - c, 3)})
    total_waste = round(sum(float(b["remaining"]) for b in bins), 3)  # type: ignore[arg-type]
    return {"bins": bins, "boards": len(bins), "total_waste": total_waste}
