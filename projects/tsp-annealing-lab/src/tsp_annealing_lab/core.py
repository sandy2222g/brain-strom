"""2D Euclidean TSP with Nearest Neighbor, 2-Opt, and Simulated Annealing."""

from __future__ import annotations

import math
import random
from typing import Any


def _dist(a: dict[str, float], b: dict[str, float]) -> float:
    return math.hypot(a["x"] - b["x"], a["y"] - b["y"])


def tour_length(cities: list[dict[str, float]], tour: list[int]) -> float:
    n = len(tour)
    if n < 2:
        return 0.0
    return sum(_dist(cities[tour[i]], cities[tour[(i + 1) % n]]) for i in range(n))


def solve_tsp(
    cities: list[dict[str, float]],
    algorithm: str = "annealing",
    seed: int = 42,
    t_start: float = 100.0,
    cooling_rate: float = 0.995,
    steps: int = 800,
) -> dict[str, Any]:
    """Solve 2D Euclidean TSP using Nearest Neighbor, 2-Opt, or Simulated Annealing."""
    n = len(cities)
    if n < 3:
        tour = list(range(n))
        length = round(tour_length(cities, tour), 4)
        return {
            "tour": tour,
            "best_length": length,
            "initial_length": length,
            "trace": [],
            "stats": {"cities": n, "improvement_pct": 0.0},
        }

    rng = random.Random(seed)
    initial_tour = list(range(n))
    if algorithm != "nearest_neighbor":
        rng.shuffle(initial_tour)
    initial_len = tour_length(cities, initial_tour)
    trace: list[dict[str, Any]] = []

    if algorithm == "nearest_neighbor":
        unvisited = set(range(1, n))
        tour = [0]
        while unvisited:
            cur = tour[-1]
            nxt = min(unvisited, key=lambda idx: _dist(cities[cur], cities[idx]))
            tour.append(nxt)
            unvisited.remove(nxt)
        best_tour = tour
        best_len = tour_length(cities, best_tour)
        trace.append({"step": 1, "temperature": 0.0, "current_len": round(best_len, 3), "best_len": round(best_len, 3), "accepted_worse": False})

    elif algorithm == "two_opt":
        tour = list(initial_tour)
        best_len = tour_length(cities, tour)
        step = 0
        improved = True
        while improved and step < steps:
            improved = False
            for i in range(1, n - 1):
                for j in range(i + 1, n):
                    if j - i == 1:
                        continue
                    new_tour = tour[:i] + tour[i : j + 1][::-1] + tour[j + 1 :]
                    new_len = tour_length(cities, new_tour)
                    if new_len + 1e-9 < best_len:
                        tour = new_tour
                        best_len = new_len
                        improved = True
                        step += 1
                        trace.append({"step": step, "temperature": 0.0, "current_len": round(best_len, 3), "best_len": round(best_len, 3), "accepted_worse": False})
                        break
                if improved:
                    break
        best_tour = tour

    elif algorithm == "annealing":
        cur_tour = list(initial_tour)
        cur_len = initial_len
        best_tour = list(cur_tour)
        best_len = cur_len
        temp = t_start

        for step in range(1, steps + 1):
            i, j = sorted(rng.sample(range(n), 2))
            cand_tour = cur_tour[:i] + cur_tour[i : j + 1][::-1] + cur_tour[j + 1 :]
            cand_len = tour_length(cities, cand_tour)
            delta = cand_len - cur_len
            accepted_worse = False
            if delta < 0 or (temp > 1e-9 and rng.random() < math.exp(-delta / temp)):
                if delta > 0:
                    accepted_worse = True
                cur_tour = cand_tour
                cur_len = cand_len
                if cur_len < best_len:
                    best_len = cur_len
                    best_tour = list(cur_tour)
            temp *= cooling_rate
            if step % max(1, steps // 100) == 0 or step == steps:
                trace.append(
                    {
                        "step": step,
                        "temperature": round(temp, 4),
                        "current_len": round(cur_len, 3),
                        "best_len": round(best_len, 3),
                        "accepted_worse": accepted_worse,
                    }
                )
    else:
        raise ValueError(f"Unknown algorithm {algorithm!r}")

    imp = ((initial_len - best_len) / max(1e-9, initial_len)) * 100.0
    return {
        "tour": best_tour,
        "best_length": round(best_len, 4),
        "initial_length": round(initial_len, 4),
        "trace": trace,
        "stats": {"cities": n, "improvement_pct": round(imp, 2)},
    }


def _make_circle(n: int, r: float = 100.0) -> list[dict[str, float]]:
    return [{"x": round(150 + r * math.cos(2 * math.pi * i / n), 2), "y": round(150 + r * math.sin(2 * math.pi * i / n), 2)} for i in range(n)]


def _make_random(n: int, seed: int) -> list[dict[str, float]]:
    rng = random.Random(seed)
    return [{"x": round(rng.uniform(20, 280), 2), "y": round(rng.uniform(20, 280), 2)} for _ in range(n)]


def _make_grid(side: int) -> list[dict[str, float]]:
    return [{"x": 40.0 + c * 60.0, "y": 40.0 + r * 60.0} for r in range(side) for c in range(side)]


PRESETS: dict[str, dict[str, Any]] = {
    "circle_20": {"title": "Circle 20", "cities": _make_circle(20)},
    "random_30": {"title": "Random 30", "cities": _make_random(30, 7)},
    "grid_16": {"title": "Grid 4x4 (16)", "cities": _make_grid(4)},
}
