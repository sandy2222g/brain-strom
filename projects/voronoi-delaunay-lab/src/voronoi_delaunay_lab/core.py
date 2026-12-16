"""Bowyer-Watson incremental Delaunay triangulation and dual Voronoi diagram."""

from __future__ import annotations

import math
import random
from typing import Any


def circumcircle(p1: tuple[float, float], p2: tuple[float, float], p3: tuple[float, float]) -> tuple[float, float, float]:
    """Return (cx, cy, r2) for triangle (p1, p2, p3)."""
    ax, ay = p1
    bx, by = p2
    cx, cy = p3
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-12:
        return 0.0, 0.0, 1e18
    ax2_ay2 = ax * ax + ay * ay
    bx2_by2 = bx * bx + by * by
    cx2_cy2 = cx * cx + cy * cy
    ux = (ax2_ay2 * (by - cy) + bx2_by2 * (cy - ay) + cx2_cy2 * (ay - by)) / d
    uy = (ax2_ay2 * (cx - bx) + bx2_by2 * (ax - cx) + cx2_cy2 * (bx - ax)) / d
    r2 = (ux - ax) ** 2 + (uy - ay) ** 2
    return ux, uy, r2


def in_circumcircle(pt: tuple[float, float], tri_pts: tuple[tuple[float, float], tuple[float, float], tuple[float, float]]) -> bool:
    ux, uy, r2 = circumcircle(*tri_pts)
    return (pt[0] - ux) ** 2 + (pt[1] - uy) ** 2 < r2 - 1e-9


def compute_delaunay_voronoi(
    points: list[dict[str, float]],
    step_index: int | None = None,
) -> dict[str, Any]:
    """Run Bowyer-Watson Delaunay triangulation and extract dual Voronoi edges."""
    if len(points) < 3:
        return {
            "triangles": [],
            "voronoi_edges": [],
            "circumcircles": [],
            "step_trace": ["Need at least 3 points for triangulation."],
            "stats": {"sites": len(points), "triangles": 0, "voronoi_edges": 0},
        }

    limit = len(points) if step_index is None else max(3, min(len(points), step_index))
    pts = [(float(p["x"]), float(p["y"])) for p in points[:limit]]

    # Super-triangle enclosing all points
    min_x = min(p[0] for p in pts)
    max_x = max(p[0] for p in pts)
    min_y = min(p[1] for p in pts)
    max_y = max(p[1] for p in pts)
    dx = max(100.0, max_x - min_x)
    dy = max(100.0, max_y - min_y)
    dmax = max(dx, dy)
    mid_x = (min_x + max_x) / 2.0
    mid_y = (min_y + max_y) / 2.0

    st1 = (mid_x - 20 * dmax, mid_y - dmax)
    st2 = (mid_x, mid_y + 20 * dmax)
    st3 = (mid_x + 20 * dmax, mid_y - dmax)

    all_pts = pts + [st1, st2, st3]
    n = len(pts)
    triangles: list[tuple[int, int, int]] = [(n, n + 1, n + 2)]
    trace: list[str] = []

    for idx in range(n):
        p = all_pts[idx]
        bad_tris = [t for t in triangles if in_circumcircle(p, (all_pts[t[0]], all_pts[t[1]], all_pts[t[2]]))]

        edge_counts: dict[tuple[int, int], int] = {}
        for t in bad_tris:
            for e in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                key = (min(e), max(e))
                edge_counts[key] = edge_counts.get(key, 0) + 1

        polygon = [e for e, cnt in edge_counts.items() if cnt == 1]
        triangles = [t for t in triangles if t not in bad_tris]
        for e in polygon:
            triangles.append((e[0], e[1], idx))
        trace.append(f"Site {idx}: removed {len(bad_tris)} bad tris, stitched {len(polygon)} cavity edges")

    # Remove triangles connected to super-triangle
    final_tris = [t for t in triangles if t[0] < n and t[1] < n and t[2] < n]

    # Dual Voronoi edges: connect circumcenters of triangles sharing an edge
    edge_to_tris: dict[tuple[int, int], list[int]] = {}
    circumcenters: list[dict[str, float]] = []
    for ti, t in enumerate(final_tris):
        ux, uy, r2 = circumcircle(all_pts[t[0]], all_pts[t[1]], all_pts[t[2]])
        circumcenters.append({"cx": round(ux, 2), "cy": round(uy, 2), "r": round(math.sqrt(max(0.0, r2)), 2)})
        for e in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            key = (min(e), max(e))
            edge_to_tris.setdefault(key, []).append(ti)

    voronoi_edges: list[dict[str, float]] = []
    for tris in edge_to_tris.values():
        if len(tris) == 2:
            c1 = circumcenters[tris[0]]
            c2 = circumcenters[tris[1]]
            voronoi_edges.append({"x1": c1["cx"], "y1": c1["cy"], "x2": c2["cx"], "y2": c2["cy"]})

    return {
        "triangles": [list(t) for t in final_tris],
        "voronoi_edges": voronoi_edges,
        "circumcircles": circumcenters,
        "step_trace": trace,
        "stats": {
            "sites": len(pts),
            "triangles": len(final_tris),
            "voronoi_edges": len(voronoi_edges),
        },
    }


def _make_perturbed_grid() -> list[dict[str, float]]:
    rng = random.Random(42)
    pts = []
    for r in range(4):
        for c in range(4):
            pts.append({"x": round(80 + c * 110 + rng.uniform(-20, 20), 1), "y": round(60 + r * 80 + rng.uniform(-15, 15), 1)})
    return pts


def _make_rings() -> list[dict[str, float]]:
    pts = [{"x": 280.0, "y": 190.0}]
    for rad, cnt in ((70.0, 6), (140.0, 10)):
        for i in range(cnt):
            a = 2 * math.pi * i / cnt
            pts.append({"x": round(280 + rad * math.cos(a), 1), "y": round(190 + rad * math.sin(a), 1)})
    return pts


def _make_random_20() -> list[dict[str, float]]:
    rng = random.Random(7)
    return [{"x": round(rng.uniform(40, 520), 1), "y": round(rng.uniform(40, 340), 1)} for _ in range(20)]


PRESETS: dict[str, dict[str, Any]] = {
    "perturbed_grid": {"title": "Perturbed Grid (16)", "points": _make_perturbed_grid()},
    "concentric_rings": {"title": "Concentric Rings (17)", "points": _make_rings()},
    "random_20": {"title": "Random 20", "points": _make_random_20()},
}
