"""Food table, per-item scaling, day totals and target progress."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DATA = Path(__file__).resolve().parents[2] / "data" / "foods.json"
MEALS = ("breakfast", "lunch", "dinner", "snacks")
MACROS = ("kcal", "protein_g", "carb_g", "fat_g")
DEFAULT_TARGETS = {"kcal": 2000.0, "protein_g": 100.0, "carb_g": 250.0, "fat_g": 70.0}
MAX_GRAMS = 5000.0


class TallyError(ValueError):
    """Raised for an unknown meal, an unknown food or a bad amount."""


@dataclass(frozen=True)
class Food:
    id: str
    name: str
    category: str
    kcal: float
    protein_g: float
    carb_g: float
    fat_g: float


def load_foods(path: Path = DATA) -> dict[str, Food]:
    rows = json.loads(path.read_text(encoding="utf-8"))
    return {row["id"]: Food(**row) for row in rows}


def search(foods: dict[str, Food], query: str, limit: int = 20) -> list[Food]:
    """Names starting with the query come first, then names containing it."""
    needle = query.strip().lower()
    ordered = sorted(foods.values(), key=lambda f: f.name)
    if not needle:
        return ordered[:limit]
    starts = [f for f in ordered if f.name.lower().startswith(needle)]
    inside = [f for f in ordered if needle in f.name.lower() and f not in starts]
    return (starts + inside)[:limit]


def scale(food: Food, grams: float) -> dict[str, float]:
    """Macros for a portion, from the per-100 g values."""
    k = grams / 100
    return {"kcal": round(food.kcal * k, 1), "protein_g": round(food.protein_g * k, 1),
            "carb_g": round(food.carb_g * k, 1), "fat_g": round(food.fat_g * k, 1)}


def sum_rows(rows: list[dict[str, Any]]) -> dict[str, float]:
    return {m: round(sum(r[m] for r in rows), 1) for m in MACROS}


def energy_split(totals: dict[str, float]) -> dict[str, float]:
    """Share of energy from protein (4 kcal/g), carbs (4) and fat (9)."""
    p, c, f = 4 * totals["protein_g"], 4 * totals["carb_g"], 9 * totals["fat_g"]
    whole = p + c + f
    if whole <= 0:
        return {"protein_pct": 0.0, "carb_pct": 0.0, "fat_pct": 0.0}
    return {"protein_pct": round(100 * p / whole, 1), "carb_pct": round(100 * c / whole, 1),
            "fat_pct": round(100 * f / whole, 1)}


def progress(totals: dict[str, float], targets: dict[str, float]) -> dict[str, dict[str, float]]:
    out = {}
    for m in MACROS:
        target = targets[m]
        pct = min(100.0, round(100 * totals[m] / target, 1)) if target > 0 else 0.0
        out[m] = {"target": target, "eaten": totals[m], "remaining": round(target - totals[m], 1), "pct": pct}
    return out


class DayLog:
    """In-memory log for one day. Resets when the process restarts."""

    def __init__(self, foods: dict[str, Food]) -> None:
        self.foods = foods
        self.items: list[dict[str, Any]] = []
        self.targets = dict(DEFAULT_TARGETS)
        self._next_id = 1

    def add(self, meal: str, food_id: str, grams: float) -> dict[str, Any]:
        if meal not in MEALS:
            raise TallyError(f"unknown meal: {meal}")
        food = self.foods.get(food_id)
        if food is None:
            raise TallyError(f"unknown food: {food_id}")
        if not 0 < grams <= MAX_GRAMS:
            raise TallyError(f"grams must be above 0 and at most {MAX_GRAMS:g}")
        item = {"id": self._next_id, "meal": meal, "food_id": food_id, "name": food.name,
                "grams": grams, **scale(food, grams)}
        self._next_id += 1
        self.items.append(item)
        return item

    def remove(self, item_id: int) -> bool:
        for i, item in enumerate(self.items):
            if item["id"] == item_id:
                del self.items[i]
                return True
        return False

    def set_targets(self, new: dict[str, float]) -> None:
        for m in MACROS:
            if not 0 < new[m] <= 10000:
                raise TallyError(f"target {m} must be above 0 and at most 10000")
        self.targets = {m: float(new[m]) for m in MACROS}

    def view(self) -> dict[str, Any]:
        meals = {}
        for m in MEALS:
            rows = [i for i in self.items if i["meal"] == m]
            meals[m] = {"items": rows, "totals": sum_rows(rows)}
        totals = sum_rows(self.items)
        return {"meals": meals, "totals": totals, "targets": self.targets,
                "progress": progress(totals, self.targets), "energy_split": energy_split(totals)}
