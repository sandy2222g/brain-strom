"""L-System string rewriter and 2D turtle graphics interpreter."""

from __future__ import annotations

import math
from typing import Any


def rewrite_lsystem(axiom: str, rules: dict[str, str], iterations: int, max_len: int = 200000) -> str:
    """Expand an L-System axiom for `iterations` steps."""
    cur = axiom
    for _ in range(max(0, iterations)):
        nxt_parts: list[str] = []
        total = 0
        for ch in cur:
            rep = rules.get(ch, ch)
            nxt_parts.append(rep)
            total += len(rep)
            if total >= max_len:
                break
        cur = "".join(nxt_parts)[:max_len]
    return cur


def interpret_turtle(
    program: str,
    angle_deg: float = 90.0,
    step_len: float = 10.0,
    max_segments: int = 10000,
) -> dict[str, Any]:
    """Interpret L-System string with 2D turtle graphics and bracket stack."""
    x, y = 0.0, 0.0
    angle = -90.0  # Pointing up
    stack: list[tuple[float, float, float]] = []
    segments: list[dict[str, Any]] = []
    max_depth = 0
    min_x, max_x = 0.0, 0.0
    min_y, max_y = 0.0, 0.0

    for ch in program:
        if len(segments) >= max_segments:
            break
        if ch in ("F", "G"):
            rad = math.radians(angle)
            nx = x + step_len * math.cos(rad)
            ny = y + step_len * math.sin(rad)
            segments.append(
                {
                    "x1": round(x, 3),
                    "y1": round(y, 3),
                    "x2": round(nx, 3),
                    "y2": round(ny, 3),
                    "depth": len(stack),
                }
            )
            x, y = nx, ny
            min_x, max_x = min(min_x, x), max(max_x, x)
            min_y, max_y = min(min_y, y), max(max_y, y)
        elif ch == "f":
            rad = math.radians(angle)
            x += step_len * math.cos(rad)
            y += step_len * math.sin(rad)
        elif ch == "+":
            angle += angle_deg
        elif ch == "-":
            angle -= angle_deg
        elif ch == "[":
            stack.append((x, y, angle))
            max_depth = max(max_depth, len(stack))
        elif ch == "]" and stack:
            x, y, angle = stack.pop()

    return {
        "segments": segments,
        "bounds": {
            "min_x": round(min_x, 3),
            "max_x": round(max_x, 3),
            "min_y": round(min_y, 3),
            "max_y": round(max_y, 3),
        },
        "stats": {
            "segment_count": len(segments),
            "max_depth": max_depth,
            "capped": len(segments) >= max_segments,
        },
    }


def generate_lsystem(
    axiom: str,
    rules: dict[str, str],
    iterations: int = 3,
    angle_deg: float = 90.0,
    step_len: float = 10.0,
    max_segments: int = 10000,
) -> dict[str, Any]:
    """Rewrite L-System and interpret turtle segments."""
    expanded = rewrite_lsystem(axiom, rules, iterations)
    turtle = interpret_turtle(expanded, angle_deg=angle_deg, step_len=step_len, max_segments=max_segments)
    return {
        "expanded_length": len(expanded),
        "expanded_preview": expanded[:300],
        **turtle,
    }


PRESETS: dict[str, dict[str, Any]] = {
    "koch": {
        "title": "Koch Snowflake",
        "axiom": "F--F--F",
        "rules": {"F": "F+F--F+F"},
        "iterations": 3,
        "angle_deg": 60.0,
    },
    "sierpinski": {
        "title": "Sierpinski Triangle",
        "axiom": "F-G-G",
        "rules": {"F": "F-G+F+G-F", "G": "GG"},
        "iterations": 4,
        "angle_deg": 120.0,
    },
    "dragon": {
        "title": "Dragon Curve",
        "axiom": "FX",
        "rules": {"X": "X+YF+", "Y": "-FX-Y"},
        "iterations": 8,
        "angle_deg": 90.0,
    },
    "plant": {
        "title": "Fractal Plant",
        "axiom": "X",
        "rules": {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"},
        "iterations": 4,
        "angle_deg": 25.0,
    },
    "hilbert": {
        "title": "Hilbert Curve",
        "axiom": "A",
        "rules": {"A": "-BF+AFA+FB-", "B": "+AF-BFB-FA+"},
        "iterations": 4,
        "angle_deg": 90.0,
    },
}
