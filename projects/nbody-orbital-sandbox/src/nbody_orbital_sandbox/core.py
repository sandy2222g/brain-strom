"""2D Newtonian N-body integrator with Velocity Verlet and Euler."""

from __future__ import annotations

import copy
import math
from typing import Any


def _accelerations(
    bodies: list[dict[str, Any]],
    G: float,
    softening: float,
) -> list[tuple[float, float]]:
    n = len(bodies)
    ax = [0.0] * n
    ay = [0.0] * n
    eps2 = softening * softening
    for i in range(n):
        for j in range(i + 1, n):
            dx = bodies[j]["x"] - bodies[i]["x"]
            dy = bodies[j]["y"] - bodies[i]["y"]
            r2 = dx * dx + dy * dy + eps2
            inv_r3 = 1.0 / (r2 * math.sqrt(r2))
            f = G * inv_r3
            ax[i] += f * bodies[j]["mass"] * dx
            ay[i] += f * bodies[j]["mass"] * dy
            ax[j] -= f * bodies[i]["mass"] * dx
            ay[j] -= f * bodies[i]["mass"] * dy
    return list(zip(ax, ay))


def _energy_and_momentum(
    bodies: list[dict[str, Any]],
    G: float,
    softening: float,
) -> dict[str, float]:
    ke = 0.0
    pe = 0.0
    L = 0.0
    n = len(bodies)
    eps2 = softening * softening
    for i, b in enumerate(bodies):
        v2 = b["vx"] * b["vx"] + b["vy"] * b["vy"]
        ke += 0.5 * b["mass"] * v2
        L += b["mass"] * (b["x"] * b["vy"] - b["y"] * b["vx"])
        for j in range(i + 1, n):
            dx = bodies[j]["x"] - b["x"]
            dy = bodies[j]["y"] - b["y"]
            r = math.sqrt(dx * dx + dy * dy + eps2)
            pe -= G * b["mass"] * bodies[j]["mass"] / r
    return {
        "ke": round(ke, 6),
        "pe": round(pe, 6),
        "total_e": round(ke + pe, 6),
        "angular_momentum": round(L, 6),
    }


def simulate_nbody(
    bodies: list[dict[str, Any]],
    dt: float = 0.01,
    steps: int = 200,
    integrator: str = "verlet",
    G: float = 1.0,
    softening: float = 0.01,
) -> dict[str, Any]:
    """Simulate 2D N-body system using Velocity Verlet or Euler."""
    state = [
        {
            "name": str(b.get("name", f"B{i}")),
            "mass": float(b["mass"]),
            "x": float(b["x"]),
            "y": float(b["y"]),
            "vx": float(b["vx"]),
            "vy": float(b["vy"]),
            "color": str(b.get("color", "#38bdf8")),
        }
        for i, b in enumerate(bodies)
    ]

    frames: list[dict[str, Any]] = []
    trails: list[list[list[float]]] = [[] for _ in state]

    def record(step_idx: int) -> None:
        metrics = _energy_and_momentum(state, G, softening)
        frames.append({"step": step_idx, "bodies": copy.deepcopy(state), **metrics})
        for idx, b in enumerate(state):
            trails[idx].append([round(b["x"], 4), round(b["y"], 4)])

    record(0)
    acc = _accelerations(state, G, softening)

    for step in range(1, steps + 1):
        if integrator == "verlet":
            for i, b in enumerate(state):
                b["x"] += b["vx"] * dt + 0.5 * acc[i][0] * dt * dt
                b["y"] += b["vy"] * dt + 0.5 * acc[i][1] * dt * dt
            new_acc = _accelerations(state, G, softening)
            for i, b in enumerate(state):
                b["vx"] += 0.5 * (acc[i][0] + new_acc[i][0]) * dt
                b["vy"] += 0.5 * (acc[i][1] + new_acc[i][1]) * dt
            acc = new_acc
        elif integrator == "euler":
            acc = _accelerations(state, G, softening)
            for i, b in enumerate(state):
                b["vx"] += acc[i][0] * dt
                b["vy"] += acc[i][1] * dt
                b["x"] += b["vx"] * dt
                b["y"] += b["vy"] * dt
        else:
            raise ValueError(f"Unknown integrator {integrator!r}")
        record(step)

    return {"frames": frames, "trails": trails}


PRESETS: dict[str, dict[str, Any]] = {
    "sun_earth_moon": {
        "title": "Sun-Earth-Moon",
        "dt": 0.02,
        "steps": 250,
        "G": 1.0,
        "softening": 0.02,
        "bodies": [
            {"name": "Sun", "mass": 100.0, "x": 0.0, "y": 0.0, "vx": 0.0, "vy": 0.0, "color": "#fbbf24"},
            {"name": "Earth", "mass": 1.0, "x": 4.0, "y": 0.0, "vx": 0.0, "vy": 5.0, "color": "#38bdf8"},
            {"name": "Moon", "mass": 0.05, "x": 4.3, "y": 0.0, "vx": 0.0, "vy": 6.8, "color": "#94a3b8"},
        ],
    },
    "binary_star": {
        "title": "Binary Star",
        "dt": 0.02,
        "steps": 250,
        "G": 1.0,
        "softening": 0.05,
        "bodies": [
            {"name": "Star A", "mass": 20.0, "x": -1.5, "y": 0.0, "vx": 0.0, "vy": -1.8, "color": "#fbbf24"},
            {"name": "Star B", "mass": 20.0, "x": 1.5, "y": 0.0, "vx": 0.0, "vy": 1.8, "color": "#f87171"},
        ],
    },
    "figure8": {
        "title": "Figure-8 Three-Body",
        "dt": 0.01,
        "steps": 250,
        "G": 1.0,
        "softening": 0.001,
        "bodies": [
            {"name": "B1", "mass": 1.0, "x": 0.97000436, "y": -0.24308753, "vx": 0.466203685, "vy": 0.43236573, "color": "#38bdf8"},
            {"name": "B2", "mass": 1.0, "x": -0.97000436, "y": 0.24308753, "vx": 0.466203685, "vy": 0.43236573, "color": "#4ade80"},
            {"name": "B3", "mass": 1.0, "x": 0.0, "y": 0.0, "vx": -0.93240737, "vy": -0.86473146, "color": "#f472b6"},
        ],
    },
}
