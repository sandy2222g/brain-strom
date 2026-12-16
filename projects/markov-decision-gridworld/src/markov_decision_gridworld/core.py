"""Stochastic Gridworld MDP with Value Iteration, Policy Iteration, and Tabular Q-Learning."""

from __future__ import annotations

import random
from typing import Any

ACTIONS = ["U", "D", "L", "R"]
DELTAS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
PERP = {"U": ["L", "R"], "D": ["L", "R"], "L": ["U", "D"], "R": ["U", "D"]}


def _is_terminal(cell: Any) -> bool:
    return isinstance(cell, (int, float))


def _is_wall(cell: Any) -> bool:
    return cell == "#"


def _move(grid: list[list[Any]], r: int, c: int, action: str) -> tuple[int, int]:
    rows, cols = len(grid), len(grid[0])
    dr, dc = DELTAS[action]
    nr, nc = r + dr, c + dc
    if 0 <= nr < rows and 0 <= nc < cols and not _is_wall(grid[nr][nc]):
        return nr, nc
    return r, c


def _transitions(
    grid: list[list[Any]],
    r: int,
    c: int,
    action: str,
    noise: float,
) -> list[tuple[float, int, int]]:
    if noise <= 0.0:
        nr, nc = _move(grid, r, c, action)
        return [(1.0, nr, nc)]
    p_main = 1.0 - noise
    p_side = noise / 2.0
    out = []
    nr, nc = _move(grid, r, c, action)
    out.append((p_main, nr, nc))
    for side in PERP[action]:
        sr, sc = _move(grid, r, c, side)
        out.append((p_side, sr, sc))
    return out


def _q_value(
    grid: list[list[Any]],
    V: list[list[float]],
    r: int,
    c: int,
    action: str,
    gamma: float,
    noise: float,
    step_reward: float,
) -> float:
    total = 0.0
    for prob, nr, nc in _transitions(grid, r, c, action, noise):
        cell = grid[nr][nc]
        rew = float(cell) if _is_terminal(cell) else step_reward
        nxt_v = 0.0 if _is_terminal(cell) else V[nr][nc]
        total += prob * (rew + gamma * nxt_v)
    return total


def solve_mdp(
    grid: list[list[Any]],
    algorithm: str = "value_iteration",
    gamma: float = 0.9,
    noise: float = 0.2,
    step_reward: float = -0.04,
    max_iters: int = 100,
) -> dict[str, Any]:
    """Solve Gridworld MDP using Value Iteration or Policy Iteration."""
    rows, cols = len(grid), len(grid[0])
    V = [[0.0 for _ in range(cols)] for _ in range(rows)]
    policy = [["" if _is_wall(grid[r][c]) or _is_terminal(grid[r][c]) else "U" for c in range(cols)] for r in range(rows)]
    history: list[float] = []
    converged = False

    if algorithm == "value_iteration":
        for _ in range(max_iters):
            delta = 0.0
            new_V = [[V[r][c] for c in range(cols)] for r in range(rows)]
            for r in range(rows):
                for c in range(cols):
                    if _is_wall(grid[r][c]) or _is_terminal(grid[r][c]):
                        continue
                    q_vals = [_q_value(grid, V, r, c, a, gamma, noise, step_reward) for a in ACTIONS]
                    best_v = max(q_vals)
                    best_a = ACTIONS[q_vals.index(best_v)]
                    delta = max(delta, abs(best_v - V[r][c]))
                    new_V[r][c] = best_v
                    policy[r][c] = best_a
            V = new_V
            history.append(round(delta, 6))
            if delta < 1e-5:
                converged = True
                break
    elif algorithm == "policy_iteration":
        for _ in range(max_iters):
            # Policy evaluation
            for _eval in range(50):
                delta = 0.0
                for r in range(rows):
                    for c in range(cols):
                        if _is_wall(grid[r][c]) or _is_terminal(grid[r][c]):
                            continue
                        v_new = _q_value(grid, V, r, c, policy[r][c], gamma, noise, step_reward)
                        delta = max(delta, abs(v_new - V[r][c]))
                        V[r][c] = v_new
                if delta < 1e-5:
                    break
            # Policy improvement
            stable = True
            for r in range(rows):
                for c in range(cols):
                    if _is_wall(grid[r][c]) or _is_terminal(grid[r][c]):
                        continue
                    old_a = policy[r][c]
                    q_vals = [_q_value(grid, V, r, c, a, gamma, noise, step_reward) for a in ACTIONS]
                    best_a = ACTIONS[q_vals.index(max(q_vals))]
                    policy[r][c] = best_a
                    if best_a != old_a:
                        stable = False
            history.append(0.0 if stable else 1.0)
            if stable:
                converged = True
                break
    else:
        raise ValueError(f"Unknown algorithm {algorithm!r}")

    return {
        "values": [[round(V[r][c], 4) for c in range(cols)] for r in range(rows)],
        "policy": policy,
        "history": history,
        "converged": converged,
    }


def run_q_learning(
    grid: list[list[Any]],
    episodes: int = 200,
    alpha: float = 0.2,
    gamma: float = 0.9,
    epsilon: float = 0.15,
    seed: int = 42,
) -> dict[str, Any]:
    """Run tabular Q-Learning on the Gridworld MDP."""
    rng = random.Random(seed)
    rows, cols = len(grid), len(grid[0])
    q_table: dict[str, list[float]] = {}
    for r in range(rows):
        for c in range(cols):
            if not _is_wall(grid[r][c]) and not _is_terminal(grid[r][c]):
                q_table[f"{r},{c}"] = [0.0, 0.0, 0.0, 0.0]

    start = (rows - 1, 0)
    if _is_wall(grid[start[0]][start[1]]):
        start = (0, 0)

    episode_returns: list[float] = []
    for _ in range(episodes):
        r, c = start
        total_ret = 0.0
        for _step in range(100):
            if _is_terminal(grid[r][c]):
                break
            key = f"{r},{c}"
            if rng.random() < epsilon:
                a_idx = rng.randrange(4)
            else:
                qs = q_table[key]
                a_idx = qs.index(max(qs))
            nr, nc = _move(grid, r, c, ACTIONS[a_idx])
            cell = grid[nr][nc]
            rew = float(cell) if _is_terminal(cell) else -0.04
            total_ret += rew
            nxt_max = 0.0 if _is_terminal(cell) else max(q_table[f"{nr},{nc}"])
            q_table[key][a_idx] += alpha * (rew + gamma * nxt_max - q_table[key][a_idx])
            r, c = nr, nc
        episode_returns.append(round(total_ret, 3))

    values = [[0.0 for _ in range(cols)] for _ in range(rows)]
    policy = [["" for _ in range(cols)] for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            key = f"{r},{c}"
            if key in q_table:
                qs = q_table[key]
                values[r][c] = round(max(qs), 4)
                policy[r][c] = ACTIONS[qs.index(max(qs))]

    return {
        "q_table": q_table,
        "values": values,
        "policy": policy,
        "episode_returns": episode_returns,
    }


PRESETS: dict[str, dict[str, Any]] = {
    "classic_4x3": {
        "title": "Classic 4x3 Russell & Norvig",
        "grid": [
            [".", ".", ".", 1.0],
            [".", "#", ".", -1.0],
            [".", ".", ".", "."],
        ],
    },
    "cliff_walking": {
        "title": "Cliff Walking (4x5)",
        "grid": [
            [".", ".", ".", ".", "."],
            [".", ".", ".", ".", "."],
            [".", ".", ".", ".", "."],
            [".", -10.0, -10.0, -10.0, 1.0],
        ],
    },
    "windy_maze": {
        "title": "Windy Maze (4x4)",
        "grid": [
            [".", ".", "#", 1.0],
            [".", "#", ".", "."],
            [".", ".", ".", "#"],
            [".", "#", ".", "."],
        ],
    },
}
