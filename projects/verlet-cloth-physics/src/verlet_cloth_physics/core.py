"""2D Verlet particle cloth simulator with position-based distance constraints and tearing."""

from __future__ import annotations

import math
from typing import Any


def init_cloth(preset: str = "curtain", rows: int = 8, cols: int = 12, spacing: float = 22.0) -> dict[str, Any]:
    particles: list[dict[str, Any]] = []
    for r in range(rows):
        for c in range(cols):
            x = 40.0 + c * spacing
            y = 30.0 + r * spacing
            if preset == "flag":
                pinned = c == 0 and r in (0, rows - 1)
            elif preset == "bridge":
                pinned = r == 0 and c in (0, cols - 1)
            else:
                pinned = r == 0 and c % 3 == 0
            particles.append({"x": x, "y": y, "px": x, "py": y, "pinned": pinned})

    springs: list[dict[str, Any]] = []
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            if c + 1 < cols:
                springs.append({"a": idx, "b": idx + 1, "rest": spacing, "torn": False})
            if r + 1 < rows:
                springs.append({"a": idx, "b": idx + cols, "rest": spacing, "torn": False})
    return {"rows": rows, "cols": cols, "particles": particles, "springs": springs, "tick": 0}


def step_cloth(
    state: dict[str, Any],
    dt: float = 0.016,
    gravity: float = 420.0,
    wind: float = 60.0,
    iterations: int = 4,
    tear_ratio: float = 2.2,
    steps: int = 1,
) -> dict[str, Any]:
    particles = [dict(p) for p in state["particles"]]
    springs = [dict(s) for s in state["springs"]]
    tick = int(state.get("tick", 0))
    damping = 0.99

    for _ in range(steps):
        tick += 1
        wx = wind * (0.7 + 0.3 * math.sin(tick * 0.12))
        for p in particles:
            if p["pinned"]:
                continue
            vx = (p["x"] - p["px"]) * damping
            vy = (p["y"] - p["py"]) * damping
            p["px"] = p["x"]
            p["py"] = p["y"]
            p["x"] += vx + wx * dt * dt
            p["y"] += vy + gravity * dt * dt

        for _ in range(iterations):
            for s in springs:
                if s["torn"]:
                    continue
                pa, pb = particles[s["a"]], particles[s["b"]]
                dx = pb["x"] - pa["x"]
                dy = pb["y"] - pa["y"]
                dist = math.hypot(dx, dy)
                if dist < 1e-9:
                    continue
                if dist > s["rest"] * tear_ratio:
                    s["torn"] = True
                    continue
                diff = (s["rest"] - dist) / dist
                if not pa["pinned"] and not pb["pinned"]:
                    pa["x"] -= dx * 0.5 * diff
                    pa["y"] -= dy * 0.5 * diff
                    pb["x"] += dx * 0.5 * diff
                    pb["y"] += dy * 0.5 * diff
                elif not pa["pinned"]:
                    pa["x"] -= dx * diff
                    pa["y"] -= dy * diff
                elif not pb["pinned"]:
                    pb["x"] += dx * diff
                    pb["y"] += dy * diff

    active = sum(1 for s in springs if not s["torn"])
    torn = len(springs) - active
    max_stretch = 1.0
    for s in springs:
        if not s["torn"]:
            pa, pb = particles[s["a"]], particles[s["b"]]
            d = math.hypot(pb["x"] - pa["x"], pb["y"] - pa["y"])
            max_stretch = max(max_stretch, d / s["rest"])

    new_state = {**state, "particles": particles, "springs": springs, "tick": tick}
    return {
        "state": new_state,
        "stats": {"active_springs": active, "torn_springs": torn, "max_stretch": round(max_stretch, 3)},
    }
