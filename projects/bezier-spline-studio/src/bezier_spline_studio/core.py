"""De Casteljau Bezier curves, Catmull-Rom splines, tangent, curvature, and arc length."""

from __future__ import annotations

import math
from typing import Any


def _lerp(p0: dict[str, float], p1: dict[str, float], t: float) -> dict[str, float]:
    return {
        "x": p0["x"] + (p1["x"] - p0["x"]) * t,
        "y": p0["y"] + (p1["y"] - p0["y"]) * t,
    }


def de_casteljau(points: list[dict[str, float]], t: float) -> tuple[dict[str, float], list[list[dict[str, float]]]]:
    """Evaluate arbitrary-degree Bezier curve at t using De Casteljau's algorithm."""
    levels: list[list[dict[str, float]]] = [[dict(p) for p in points]]
    cur = levels[0]
    while len(cur) > 1:
        nxt = [_lerp(cur[i], cur[i + 1], t) for i in range(len(cur) - 1)]
        levels.append(nxt)
        cur = nxt
    return cur[0], levels


def _catmull_rom_segment(
    p0: dict[str, float],
    p1: dict[str, float],
    p2: dict[str, float],
    p3: dict[str, float],
    t: float,
    tension: float = 0.5,
) -> dict[str, float]:
    t2 = t * t
    t3 = t2 * t
    s = tension
    m1x = s * (p2["x"] - p0["x"])
    m1y = s * (p2["y"] - p0["y"])
    m2x = s * (p3["x"] - p1["x"])
    m2y = s * (p3["y"] - p1["y"])

    h00 = 2 * t3 - 3 * t2 + 1
    h10 = t3 - 2 * t2 + t
    h01 = -2 * t3 + 3 * t2
    h11 = t3 - t2

    return {
        "x": h00 * p1["x"] + h10 * m1x + h01 * p2["x"] + h11 * m2x,
        "y": h00 * p1["y"] + h10 * m1y + h01 * p2["y"] + h11 * m2y,
    }


def evaluate_spline(
    points: list[dict[str, float]],
    mode: str = "bezier",
    t: float = 0.5,
    tension: float = 0.5,
    samples: int = 80,
) -> dict[str, Any]:
    """Evaluate Bezier or Catmull-Rom spline, De Casteljau levels, tangent, curvature, and arc length."""
    if len(points) < 2:
        raise ValueError("At least 2 control points are required")

    curve_points: list[dict[str, float]] = []
    levels: list[list[dict[str, float]]] = []

    if mode == "bezier":
        for i in range(samples + 1):
            u = i / samples
            pt, _ = de_casteljau(points, u)
            curve_points.append({"x": round(pt["x"], 4), "y": round(pt["y"], 4)})
        pt_t, levels = de_casteljau(points, t)
    elif mode == "catmull_rom":
        if len(points) < 4:
            raise ValueError("Catmull-Rom requires at least 4 control points")
        segs = len(points) - 3
        per_seg = max(4, samples // segs)
        for seg_idx in range(segs):
            p0, p1, p2, p3 = points[seg_idx : seg_idx + 4]
            for j in range(per_seg):
                u = j / per_seg
                pt = _catmull_rom_segment(p0, p1, p2, p3, u, tension=tension)
                curve_points.append({"x": round(pt["x"], 4), "y": round(pt["y"], 4)})
        curve_points.append({"x": round(points[-2]["x"], 4), "y": round(points[-2]["y"], 4)})

        scaled = min(segs - 1e-9, max(0.0, t * segs))
        seg_idx = int(scaled)
        local_t = scaled - seg_idx
        pt_t = _catmull_rom_segment(
            points[seg_idx], points[seg_idx + 1], points[seg_idx + 2], points[seg_idx + 3], local_t, tension=tension
        )
    else:
        raise ValueError(f"Unknown mode {mode!r}")

    # Arc length & curvature profile
    arc_length = 0.0
    curvatures: list[float] = []
    for i in range(len(curve_points) - 1):
        dx = curve_points[i + 1]["x"] - curve_points[i]["x"]
        dy = curve_points[i + 1]["y"] - curve_points[i]["y"]
        arc_length += math.hypot(dx, dy)

    for i in range(1, len(curve_points) - 1):
        p_prev, p_cur, p_next = curve_points[i - 1], curve_points[i], curve_points[i + 1]
        dx1, dy1 = p_cur["x"] - p_prev["x"], p_cur["y"] - p_prev["y"]
        dx2, dy2 = p_next["x"] - p_cur["x"], p_next["y"] - p_cur["y"]
        cross = abs(dx1 * dy2 - dy1 * dx2)
        denom = (math.hypot(dx1, dy1) * math.hypot(dx2, dy2) * math.hypot(dx1 + dx2, dy1 + dy2)) + 1e-9
        curvatures.append(round(2.0 * cross / denom, 5))

    # Numerical tangent at t
    eps = 1e-3
    t0 = max(0.0, t - eps)
    t1 = min(1.0, t + eps)
    if mode == "bezier":
        p_a, _ = de_casteljau(points, t0)
        p_b, _ = de_casteljau(points, t1)
    else:
        segs = len(points) - 3
        s0 = min(segs - 1e-9, max(0.0, t0 * segs))
        s1 = min(segs - 1e-9, max(0.0, t1 * segs))
        i0, i1 = int(s0), int(s1)
        p_a = _catmull_rom_segment(points[i0], points[i0 + 1], points[i0 + 2], points[i0 + 3], s0 - i0, tension)
        p_b = _catmull_rom_segment(points[i1], points[i1 + 1], points[i1 + 2], points[i1 + 3], s1 - i1, tension)

    tx = p_b["x"] - p_a["x"]
    ty = p_b["y"] - p_a["y"]
    t_norm = math.hypot(tx, ty) + 1e-9

    return {
        "curve_points": curve_points,
        "de_casteljau_levels": levels,
        "point_at_t": {"x": round(pt_t["x"], 4), "y": round(pt_t["y"], 4)},
        "tangent": {"x": round(tx / t_norm, 4), "y": round(ty / t_norm, 4)},
        "curvature": curvatures,
        "arc_length": round(arc_length, 4),
    }


PRESETS: dict[str, dict[str, Any]] = {
    "cubic_s": {
        "title": "Cubic S-Curve",
        "mode": "bezier",
        "points": [{"x": 60, "y": 300}, {"x": 160, "y": 40}, {"x": 420, "y": 340}, {"x": 540, "y": 80}],
    },
    "quartic_loop": {
        "title": "Quartic Loop (Degree 4)",
        "mode": "bezier",
        "points": [{"x": 80, "y": 280}, {"x": 500, "y": 60}, {"x": 300, "y": 340}, {"x": 100, "y": 60}, {"x": 520, "y": 280}],
    },
    "catmull_track": {
        "title": "Catmull-Rom Spline",
        "mode": "catmull_rom",
        "points": [{"x": 50, "y": 200}, {"x": 140, "y": 100}, {"x": 280, "y": 260}, {"x": 420, "y": 90}, {"x": 540, "y": 220}],
    },
}
