"""Craig Reynolds Boids flocking simulator with Uniform Grid Spatial Hashing."""

from __future__ import annotations

import copy
import math
import random
from typing import Any


def init_flock(preset: str = "tight_flock", count: int = 40, seed: int = 42) -> dict[str, Any]:
    """Initialize a flock of boids, optional predators, and obstacles."""
    rng = random.Random(seed)
    w, h = 600.0, 400.0
    boids: list[dict[str, float]] = []
    for _ in range(count):
        ang = rng.uniform(0, 2 * math.pi)
        spd = rng.uniform(2.0, 3.5)
        boids.append(
            {
                "x": round(rng.uniform(20, w - 20), 2),
                "y": round(rng.uniform(20, h - 20), 2),
                "vx": round(spd * math.cos(ang), 3),
                "vy": round(spd * math.sin(ang), 3),
            }
        )

    predators: list[dict[str, float]] = []
    obstacles: list[dict[str, float]] = []
    if preset == "predator_chase":
        predators.append({"x": 300.0, "y": 200.0, "vx": 2.5, "vy": 1.5})
    elif preset == "obstacle_slalom":
        obstacles = [
            {"x": 200.0, "y": 140.0, "r": 25.0},
            {"x": 400.0, "y": 260.0, "r": 25.0},
            {"x": 300.0, "y": 200.0, "r": 20.0},
        ]

    return {
        "width": w,
        "height": h,
        "boids": boids,
        "predators": predators,
        "obstacles": obstacles,
        "history": [],
    }


def _toroidal_delta(dx: float, span: float) -> float:
    if dx > span * 0.5:
        dx -= span
    elif dx < -span * 0.5:
        dx += span
    return dx


def build_spatial_hash(boids: list[dict[str, float]], cell_size: float) -> dict[tuple[int, int], list[int]]:
    grid: dict[tuple[int, int], list[int]] = {}
    cs = max(1.0, cell_size)
    for idx, b in enumerate(boids):
        key = (int(b["x"] // cs), int(b["y"] // cs))
        grid.setdefault(key, []).append(idx)
    return grid


def query_neighbors_spatial(
    boids: list[dict[str, float]],
    grid: dict[tuple[int, int], list[int]],
    idx: int,
    radius: float,
    w: float,
    h: float,
) -> tuple[list[int], int]:
    """Return (neighbor_indices, checks_performed) using spatial hash."""
    cs = max(1.0, radius)
    b = boids[idx]
    cx, cy = int(b["x"] // cs), int(b["y"] // cs)
    max_cx = int(w // cs) + 1
    max_cy = int(h // cs) + 1
    r2 = radius * radius
    neighbors: list[int] = []
    checks = 0
    seen: set[int] = set()

    for ox in (-1, 0, 1):
        for oy in (-1, 0, 1):
            nx = (cx + ox) % max_cx
            ny = (cy + oy) % max_cy
            for j in grid.get((nx, ny), ()):
                if j == idx or j in seen:
                    continue
                seen.add(j)
                checks += 1
                dx = _toroidal_delta(boids[j]["x"] - b["x"], w)
                dy = _toroidal_delta(boids[j]["y"] - b["y"], h)
                if dx * dx + dy * dy <= r2:
                    neighbors.append(j)
    return neighbors, checks


def step_flock(
    state: dict[str, Any],
    params: dict[str, float] | None = None,
    steps: int = 1,
) -> dict[str, Any]:
    """Advance Boids simulation by `steps`."""
    p = params or {}
    sep_w = float(p.get("separation", 1.5))
    ali_w = float(p.get("alignment", 1.0))
    coh_w = float(p.get("cohesion", 1.0))
    radius = float(p.get("perception", 50.0))
    max_speed = float(p.get("max_speed", 4.0))

    s = copy.deepcopy(state)
    w, h = float(s["width"]), float(s["height"])
    boids = s["boids"]
    n = len(boids)
    total_checks = 0

    for _ in range(max(1, steps)):
        grid = build_spatial_hash(boids, radius)
        new_boids = []
        total_checks = 0

        for i, b in enumerate(boids):
            nbrs, checks = query_neighbors_spatial(boids, grid, i, radius, w, h)
            total_checks += checks

            sep_x = sep_y = ali_x = ali_y = coh_x = coh_y = 0.0
            if nbrs:
                for j in nbrs:
                    dx = _toroidal_delta(boids[j]["x"] - b["x"], w)
                    dy = _toroidal_delta(boids[j]["y"] - b["y"], h)
                    d = math.hypot(dx, dy) + 1e-6
                    if d < radius * 0.5:
                        sep_x -= dx / d
                        sep_y -= dy / d
                    ali_x += boids[j]["vx"]
                    ali_y += boids[j]["vy"]
                    coh_x += dx
                    coh_y += dy
                cnt = len(nbrs)
                ali_x = ali_x / cnt - b["vx"]
                ali_y = ali_y / cnt - b["vy"]
                coh_x /= cnt
                coh_y /= cnt

            # Obstacle & predator avoidance
            avoid_x = avoid_y = 0.0
            for obs in s["obstacles"]:
                dx = _toroidal_delta(b["x"] - obs["x"], w)
                dy = _toroidal_delta(b["y"] - obs["y"], h)
                d = math.hypot(dx, dy) + 1e-6
                if d < obs["r"] + 30.0:
                    avoid_x += (dx / d) * 3.0
                    avoid_y += (dy / d) * 3.0
            for pred in s["predators"]:
                dx = _toroidal_delta(b["x"] - pred["x"], w)
                dy = _toroidal_delta(b["y"] - pred["y"], h)
                d = math.hypot(dx, dy) + 1e-6
                if d < radius * 1.5:
                    avoid_x += (dx / d) * 4.0
                    avoid_y += (dy / d) * 4.0

            vx = b["vx"] + 0.05 * (sep_w * sep_x + ali_w * ali_x + coh_w * coh_x + avoid_x)
            vy = b["vy"] + 0.05 * (sep_w * sep_y + ali_w * ali_y + coh_w * coh_y + avoid_y)
            spd = math.hypot(vx, vy)
            if spd > max_speed:
                vx = (vx / spd) * max_speed
                vy = (vy / spd) * max_speed
            elif spd < 1.0:
                vx = (vx / (spd + 1e-6)) * 1.5
                vy = (vy / (spd + 1e-6)) * 1.5

            nx = (b["x"] + vx) % w
            ny = (b["y"] + vy) % h
            new_boids.append({"x": round(nx, 2), "y": round(ny, 2), "vx": round(vx, 3), "vy": round(vy, 3)})

        boids = new_boids
        for pred in s["predators"]:
            pred["x"] = (pred["x"] + pred["vx"]) % w
            pred["y"] = (pred["y"] + pred["vy"]) % h

    s["boids"] = boids
    # Compute polarization & avg speed
    sum_ux = sum_uy = sum_spd = 0.0
    for b in boids:
        spd = math.hypot(b["vx"], b["vy"])
        sum_spd += spd
        if spd > 1e-6:
            sum_ux += b["vx"] / spd
            sum_uy += b["vy"] / spd
    polarization = math.hypot(sum_ux, sum_uy) / max(1, n)
    avg_speed = sum_spd / max(1, n)

    metrics = {
        "avg_speed": round(avg_speed, 3),
        "polarization": round(polarization, 4),
        "neighbor_checks": total_checks,
        "brute_force_checks": n * (n - 1),
    }
    s["history"].append(metrics)
    if len(s["history"]) > 100:
        s["history"] = s["history"][-100:]
    return {"state": s, "metrics": metrics}


PRESETS: dict[str, dict[str, Any]] = {
    "tight_flock": {"title": "Tight Flock", "params": {"separation": 1.5, "alignment": 1.2, "cohesion": 1.8, "perception": 55}},
    "predator_chase": {"title": "Predator Chase", "params": {"separation": 1.8, "alignment": 1.0, "cohesion": 1.0, "perception": 50}},
    "obstacle_slalom": {"title": "Obstacle Slalom", "params": {"separation": 1.5, "alignment": 1.2, "cohesion": 1.0, "perception": 50}},
    "high_alignment": {"title": "High-Alignment School", "params": {"separation": 1.0, "alignment": 3.0, "cohesion": 0.8, "perception": 65}},
}
