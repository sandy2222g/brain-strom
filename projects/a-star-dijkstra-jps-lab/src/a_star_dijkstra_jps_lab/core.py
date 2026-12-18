"""2D grid pathfinding comparing Dijkstra, A*, and Jump Point Search (JPS)."""

from __future__ import annotations

import heapq
import math
from typing import Any


def _heuristic(a: tuple[int, int], b: tuple[int, int], kind: str) -> float:
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    if kind == "manhattan":
        return float(dx + dy)
    if kind == "euclidean":
        return math.hypot(dx, dy)
    # octile
    return float(max(dx, dy) + (math.sqrt(2.0) - 1.0) * min(dx, dy))


def _is_walkable(grid: list[list[int]], r: int, c: int) -> bool:
    return 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == 0


def _jump(
    grid: list[list[int]],
    r: int,
    c: int,
    dr: int,
    dc: int,
    goal: tuple[int, int],
) -> tuple[int, int] | None:
    nr, nc = r + dr, c + dc
    if not _is_walkable(grid, nr, nc):
        return None
    if (nr, nc) == goal:
        return (nr, nc)

    if dr != 0 and dc != 0:
        if (_is_walkable(grid, nr - dr, nc + dc) and not _is_walkable(grid, nr - dr, nc)) or (
            _is_walkable(grid, nr + dr, nc - dc) and not _is_walkable(grid, nr, nc - dc)
        ):
            return (nr, nc)
        if _jump(grid, nr, nc, dr, 0, goal) is not None or _jump(grid, nr, nc, 0, dc, goal) is not None:
            return (nr, nc)
    elif dr != 0:
        if (_is_walkable(grid, nr, nc + 1) and not _is_walkable(grid, r, nc + 1)) or (
            _is_walkable(grid, nr, nc - 1) and not _is_walkable(grid, r, nc - 1)
        ):
            return (nr, nc)
    elif (_is_walkable(grid, nr + 1, nc) and not _is_walkable(grid, nr + 1, c)) or (
        _is_walkable(grid, nr - 1, nc) and not _is_walkable(grid, nr - 1, c)
    ):
        return (nr, nc)

    return _jump(grid, nr, nc, dr, dc, goal)


def solve_path(
    grid: list[list[int]],
    start: list[int],
    goal: list[int],
    algorithm: str = "astar",
    heuristic: str = "octile",
    allow_diagonal: bool = True,
) -> dict[str, Any]:
    """Run Dijkstra, A*, or JPS on a 2D binary grid (0=free, 1=wall)."""
    s = (int(start[0]), int(start[1]))
    g = (int(goal[0]), int(goal[1]))
    if not _is_walkable(grid, s[0], s[1]) or not _is_walkable(grid, g[0], g[1]):
        return {
            "path": [],
            "path_length": 0,
            "visited_order": [],
            "open_frontier": [],
            "jump_points": [],
            "stats": {"nodes_expanded": 0, "path_cost": 0.0},
        }

    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if allow_diagonal or algorithm == "jps":
        dirs += [(-1, -1), (-1, 1), (1, -1), (1, 1)]

    pq: list[tuple[float, float, tuple[int, int]]] = [(0.0, 0.0, s)]
    g_score: dict[tuple[int, int], float] = {s: 0.0}
    came_from: dict[tuple[int, int], tuple[int, int]] = {}
    closed: set[tuple[int, int]] = set()
    visited_order: list[list[int]] = []
    jump_points: list[list[int]] = []

    while pq:
        _f, cur_g, cur = heapq.heappop(pq)
        if cur in closed:
            continue
        closed.add(cur)
        visited_order.append([cur[0], cur[1]])

        if cur == g:
            path = []
            node = g
            while node in came_from:
                path.append([node[0], node[1]])
                node = came_from[node]
            path.append([s[0], s[1]])
            path.reverse()
            return {
                "path": path,
                "path_length": len(path),
                "visited_order": visited_order,
                "open_frontier": [[item[2][0], item[2][1]] for item in pq[:50]],
                "jump_points": jump_points,
                "stats": {"nodes_expanded": len(visited_order), "path_cost": round(cur_g, 4)},
            }

        neighbors: list[tuple[int, int]] = []
        if algorithm == "jps":
            for dr, dc in dirs:
                jp = _jump(grid, cur[0], cur[1], dr, dc, g)
                if jp is not None:
                    neighbors.append(jp)
                    jump_points.append([jp[0], jp[1]])
        else:
            for dr, dc in dirs:
                nr, nc = cur[0] + dr, cur[1] + dc
                if _is_walkable(grid, nr, nc):
                    neighbors.append((nr, nc))

        for nxt in neighbors:
            if nxt in closed:
                continue
            step_cost = math.hypot(nxt[0] - cur[0], nxt[1] - cur[1])
            tentative_g = cur_g + step_cost
            if tentative_g < g_score.get(nxt, float("inf")):
                g_score[nxt] = tentative_g
                came_from[nxt] = cur
                h_val = 0.0 if algorithm == "dijkstra" else _heuristic(nxt, g, heuristic)
                heapq.heappush(pq, (tentative_g + h_val, tentative_g, nxt))

    return {
        "path": [],
        "path_length": 0,
        "visited_order": visited_order,
        "open_frontier": [],
        "jump_points": jump_points,
        "stats": {"nodes_expanded": len(visited_order), "path_cost": 0.0},
    }


def _empty_grid(rows: int, cols: int) -> list[list[int]]:
    return [[0] * cols for _ in range(rows)]


def _u_trap_grid() -> list[list[int]]:
    g = _empty_grid(12, 16)
    for r in range(3, 9):
        g[r][9] = 1
    for c in range(5, 10):
        g[3][c] = 1
        g[8][c] = 1
    return g


PRESETS: dict[str, dict[str, Any]] = {
    "open_field": {"title": "Open Field (12x16)", "grid": _empty_grid(12, 16), "start": [5, 2], "goal": [5, 13]},
    "u_trap": {"title": "U-Trap Concave", "grid": _u_trap_grid(), "start": [5, 6], "goal": [5, 13]},
}
