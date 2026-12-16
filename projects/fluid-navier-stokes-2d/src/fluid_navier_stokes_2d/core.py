"""2D Eulerian Stable Fluids Navier-Stokes solver."""

from __future__ import annotations

import copy
import math
from typing import Any


def _zeros(n: int) -> list[list[float]]:
    return [[0.0] * n for _ in range(n)]


def init_fluid(preset: str = "twin_jets", size: int = 24) -> dict[str, Any]:
    """Initialize a 2D fluid grid."""
    n = max(12, min(48, size))
    u = _zeros(n)
    v = _zeros(n)
    d = _zeros(n)
    obs = [[False] * n for _ in range(n)]

    # Solid boundary walls
    for i in range(n):
        obs[0][i] = obs[n - 1][i] = True
        obs[i][0] = obs[i][n - 1] = True

    if preset == "karman_vortex":
        cx, cy = n // 4, n // 2
        for r in range(cy - 2, cy + 3):
            for c in range(cx - 2, cx + 3):
                if 1 <= r < n - 1 and 1 <= c < n - 1:
                    obs[r][c] = True
        for r in range(1, n - 1):
            u[r][2] = 2.0
            if abs(r - cy) <= 3:
                d[r][2] = 1.0
    elif preset == "twin_jets":
        mid = n // 2
        for c in range(2, 5):
            u[mid - 3][c] = 3.0
            d[mid - 3][c] = 1.0
            u[mid + 3][c] = 3.0
            d[mid + 3][c] = 1.0
    elif preset == "lid_cavity":
        for c in range(1, n - 1):
            u[1][c] = 3.0
        d[n // 2][n // 2] = 1.0

    return {"size": n, "u": u, "v": v, "density": d, "obstacles": obs}


def _set_bnd(x: list[list[float]], obs: list[list[bool]], b: int) -> None:
    n = len(x)
    for r in range(n):
        for c in range(n):
            if obs[r][c]:
                x[r][c] = 0.0
    if b == 1:
        for r in range(1, n - 1):
            x[r][0] = -x[r][1]
            x[r][n - 1] = -x[r][n - 2]
    elif b == 2:
        for c in range(1, n - 1):
            x[0][c] = -x[1][c]
            x[n - 1][c] = -x[n - 2][c]


def _lin_solve(
    x: list[list[float]],
    x0: list[list[float]],
    obs: list[list[bool]],
    a: float,
    c_div: float,
    b: int,
    iters: int = 8,
) -> None:
    n = len(x)
    for _ in range(iters):
        for r in range(1, n - 1):
            for c in range(1, n - 1):
                if obs[r][c]:
                    x[r][c] = 0.0
                    continue
                x[r][c] = (x0[r][c] + a * (x[r - 1][c] + x[r + 1][c] + x[r][c - 1] + x[r][c + 1])) / c_div
        _set_bnd(x, obs, b)


def _diffuse(
    x: list[list[float]],
    x0: list[list[float]],
    obs: list[list[bool]],
    diff: float,
    dt: float,
    b: int,
) -> None:
    n = len(x)
    a = dt * diff * (n - 2) * (n - 2)
    _lin_solve(x, x0, obs, a, 1.0 + 4.0 * a, b)


def _advect(
    d: list[list[float]],
    d0: list[list[float]],
    u: list[list[float]],
    v: list[list[float]],
    obs: list[list[bool]],
    dt: float,
    b: int,
) -> None:
    n = len(d)
    dt0 = dt * (n - 2)
    for r in range(1, n - 1):
        for c in range(1, n - 1):
            if obs[r][c]:
                d[r][c] = 0.0
                continue
            x = max(0.5, min(n - 1.5, c - dt0 * u[r][c]))
            y = max(0.5, min(n - 1.5, r - dt0 * v[r][c]))
            c0 = math.floor(x)
            c1 = c0 + 1
            r0 = math.floor(y)
            r1 = r0 + 1
            s1 = x - c0
            s0 = 1.0 - s1
            t1 = y - r0
            t0 = 1.0 - t1
            d[r][c] = s0 * (t0 * d0[r0][c0] + t1 * d0[r1][c0]) + s1 * (t0 * d0[r0][c1] + t1 * d0[r1][c1])
    _set_bnd(d, obs, b)


def project_velocity(
    u: list[list[float]],
    v: list[list[float]],
    obs: list[list[bool]],
) -> float:
    """Poisson pressure projection to enforce divergence-free velocity."""
    n = len(u)
    p = _zeros(n)
    div = _zeros(n)
    for r in range(1, n - 1):
        for c in range(1, n - 1):
            if obs[r][c]:
                continue
            div[r][c] = -0.5 * (u[r][c + 1] - u[r][c - 1] + v[r + 1][c] - v[r - 1][c]) / n
            p[r][c] = 0.0
    _set_bnd(div, obs, 0)
    _set_bnd(p, obs, 0)
    _lin_solve(p, div, obs, 1.0, 4.0, 0, iters=12)

    for r in range(1, n - 1):
        for c in range(1, n - 1):
            if obs[r][c]:
                u[r][c] = 0.0
                v[r][c] = 0.0
                continue
            u[r][c] -= 0.5 * n * (p[r][c + 1] - p[r][c - 1])
            v[r][c] -= 0.5 * n * (p[r + 1][c] - p[r - 1][c])
    _set_bnd(u, obs, 1)
    _set_bnd(v, obs, 2)

    max_div = 0.0
    for r in range(1, n - 1):
        for c in range(1, n - 1):
            if not obs[r][c]:
                d_val = abs(0.5 * (u[r][c + 1] - u[r][c - 1] + v[r + 1][c] - v[r - 1][c]))
                max_div = max(max_div, d_val)
    return max_div


def step_fluid(
    state: dict[str, Any],
    dt: float = 0.05,
    viscosity: float = 0.001,
    diffusion: float = 0.001,
    steps: int = 1,
    impulse: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Advance Stable Fluids simulation by `steps`."""
    s = copy.deepcopy(state)
    n = s["size"]
    u = s["u"]
    v = s["v"]
    d = s["density"]
    obs = s["obstacles"]

    if impulse:
        ir = int(impulse.get("r", n // 2))
        ic = int(impulse.get("c", n // 2))
        if 1 <= ir < n - 1 and 1 <= ic < n - 1 and not obs[ir][ic]:
            u[ir][ic] += float(impulse.get("du", 0.0))
            v[ir][ic] += float(impulse.get("dv", 0.0))
            d[ir][ic] += float(impulse.get("dd", 0.0))

    max_div = 0.0
    for _ in range(max(1, steps)):
        u0 = copy.deepcopy(u)
        v0 = copy.deepcopy(v)
        _diffuse(u, u0, obs, viscosity, dt, 1)
        _diffuse(v, v0, obs, viscosity, dt, 2)
        project_velocity(u, v, obs)

        u0 = copy.deepcopy(u)
        v0 = copy.deepcopy(v)
        _advect(u, u0, u0, v0, obs, dt, 1)
        _advect(v, v0, u0, v0, obs, dt, 2)
        max_div = project_velocity(u, v, obs)

        d0 = copy.deepcopy(d)
        _diffuse(d, d0, obs, diffusion, dt, 0)
        d0 = copy.deepcopy(d)
        _advect(d, d0, u, v, obs, dt, 0)

    vorticity = _zeros(n)
    ke = 0.0
    for r in range(1, n - 1):
        for c in range(1, n - 1):
            vorticity[r][c] = round(0.5 * ((v[r][c + 1] - v[r][c - 1]) - (u[r + 1][c] - u[r - 1][c])), 4)
            ke += 0.5 * (u[r][c] ** 2 + v[r][c] ** 2)

    return {
        "state": s,
        "density": d,
        "velocity_u": u,
        "velocity_v": v,
        "vorticity": vorticity,
        "stats": {"max_divergence": round(max_div, 5), "kinetic_energy": round(ke, 4)},
    }


PRESETS: dict[str, dict[str, str]] = {
    "twin_jets": {"title": "Twin Dye Jets"},
    "karman_vortex": {"title": "Karman Vortex Street"},
    "lid_cavity": {"title": "Lid-Driven Cavity"},
}
