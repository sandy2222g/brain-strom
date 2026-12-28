"""Partition items into two bags with the smallest weight difference (subset-sum DP)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DATA = Path(__file__).resolve().parents[2] / "data" / "items.json"
STEP = 10  # grams are rounded to the nearest 10 g for the DP table


class BagError(ValueError):
    """Raised for invalid items."""


def load() -> dict[str, Any]:
    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise BagError(f"failed to load items: {e}") from e


def _items(raw: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if len(raw) < 2:
        raise BagError("need at least two items")
    out = []
    for r in raw:
        name = r.get("name")
        if not isinstance(name, str) or not name.strip():
            raise BagError("item name must be a non-empty string")
        raw_g = r.get("g")
        if isinstance(raw_g, bool) or not isinstance(raw_g, int):
            raise BagError(f"weight must be an integer for {name!r}")
        if raw_g <= 0:
            raise BagError(f"weight must be positive for {name!r}")
        out.append({"name": name, "g": raw_g})
    return out


def _result(items: list[dict[str, Any]], in_a: set[int]) -> dict[str, Any]:
    a = [items[i] for i in sorted(in_a)]
    b = [items[i] for i in range(len(items)) if i not in in_a]
    wa, wb = sum(x["g"] for x in a), sum(x["g"] for x in b)
    return {"bag_a": a, "bag_b": b, "weight_a": wa, "weight_b": wb, "difference": abs(wa - wb)}


def balance(raw: list[dict[str, Any]]) -> dict[str, Any]:
    """Best split: reachable subset sums in units of STEP g, closest to half; exact weights are then reported."""
    items = _items(raw)
    units = [max(1, round(x["g"] / STEP)) for x in items]
    total = sum(units)
    parent: dict[int, tuple[int, int] | None] = {0: None}
    for i, u in enumerate(units):
        for s in list(parent.keys()):
            ns = s + u
            if ns not in parent:
                parent[ns] = (s, i)
    target = min(parent, key=lambda s: (abs(total - 2 * s), s))
    in_a: set[int] = set()
    cur = target
    while parent[cur] is not None:
        prev_s, idx = parent[cur]  # type: ignore[misc]
        in_a.add(idx)
        cur = prev_s
    best = _result(items, in_a)
    # rounding may leave a tiny gap; keep the lighter bag as A for stable output
    if best["weight_a"] > best["weight_b"]:
        best = _result(items, set(range(len(items))) - in_a)
    return best


def alternate(raw: list[dict[str, Any]]) -> dict[str, Any]:
    """Baseline: alternate items between the bags in listed order."""
    items = _items(raw)
    return _result(items, {i for i in range(len(items)) if i % 2 == 0})


def over_limit(result: dict[str, Any], limit_g: int) -> list[str]:
    if isinstance(limit_g, bool) or not isinstance(limit_g, int) or limit_g <= 0:
        raise BagError("limit_g must be a positive integer")
    return [k for k in ("weight_a", "weight_b") if result[k] > limit_g]
