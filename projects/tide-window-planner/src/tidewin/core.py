from __future__ import annotations

import math


class TideError(ValueError):
    """Invalid tide table."""


def find_windows(points: list[dict[str, float]], min_depth: float, step_hours: float = 0.25) -> dict[str, object]:
    if len(points) < 2:
        raise TideError("need at least two tide points")
    if not math.isfinite(min_depth):
        raise TideError("min_depth must be finite")
    pts = sorted(points, key=lambda p: p["time"])
    if any(pts[i]["time"] >= pts[i + 1]["time"] for i in range(len(pts) - 1)):
        raise TideError("tide point times must be strictly increasing")
    samples: list[dict[str, float]] = []
    for i in range(len(pts) - 1):
        t0, h0 = pts[i]["time"], pts[i]["height"]
        t1, h1 = pts[i + 1]["time"], pts[i + 1]["height"]
        n = max(1, int(round((t1 - t0) / step_hours)))
        for k in range(n):
            frac = k / n
            h = h0 + (h1 - h0) * (1 - math.cos(math.pi * frac)) / 2
            samples.append({"time": round(t0 + frac * (t1 - t0), 2), "height": round(h, 2)})
    samples.append({"time": round(pts[-1]["time"], 2), "height": round(pts[-1]["height"], 2)})
    windows: list[dict[str, float]] = []
    start: float | None = None
    for s in samples:
        if s["height"] >= min_depth and start is None:
            start = s["time"]
        elif s["height"] < min_depth and start is not None:
            windows.append({"start": start, "end": s["time"]})
            start = None
    if start is not None:
        windows.append({"start": start, "end": samples[-1]["time"]})
    return {"windows": windows, "samples": samples}
