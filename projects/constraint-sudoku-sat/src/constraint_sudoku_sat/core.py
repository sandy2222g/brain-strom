"""DPLL SAT solver with unit propagation and CNF encoders for Sudoku & Graph 3-Coloring."""

from __future__ import annotations

import math
from typing import Any


def dpll_solve(
    clauses: list[list[int]],
    num_vars: int,
    max_steps: int = 50000,
    use_unit_prop: bool = True,
) -> dict[str, Any]:
    """Run DPLL SAT solver with unit propagation and record a structured trace."""
    trace: list[dict[str, Any]] = []
    stats = {"clauses": len(clauses), "vars": num_vars, "decisions": 0, "propagations": 0, "conflicts": 0}
    steps = 0

    def record(event: str, depth: int, var: int | None = None, val: bool | None = None, clause: list[int] | None = None) -> None:
        nonlocal steps
        steps += 1
        if len(trace) < 500:
            trace.append(
                {
                    "step": steps,
                    "event": event,
                    "depth": depth,
                    "var": var,
                    "val": val,
                    "clause": clause,
                }
            )

    def simplify(assignment: dict[int, bool]) -> tuple[str, list[list[int]], list[int] | None]:
        """Return ('SAT'|'UNSAT'|'OPEN', remaining_clauses, conflict_clause)."""
        remaining: list[list[int]] = []
        for cl in clauses:
            sat = False
            unassigned: list[int] = []
            for lit in cl:
                v = abs(lit)
                if v in assignment:
                    if (lit > 0 and assignment[v]) or (lit < 0 and not assignment[v]):
                        sat = True
                        break
                else:
                    unassigned.append(lit)
            if sat:
                continue
            if not unassigned:
                return "UNSAT", [], cl
            remaining.append(unassigned)
        if not remaining:
            return "SAT", [], None
        return "OPEN", remaining, None

    def solve_rec(assignment: dict[int, bool], depth: int) -> dict[int, bool] | None:
        if steps >= max_steps:
            return None

        cur = dict(assignment)

        # Unit propagation loop
        while True:
            status, remaining, conflict_cl = simplify(cur)
            if status == "SAT":
                record("sat", depth)
                return cur
            if status == "UNSAT":
                stats["conflicts"] += 1
                record("conflict", depth, clause=conflict_cl)
                return None

            if not use_unit_prop:
                break

            unit_clauses = [cl for cl in remaining if len(cl) == 1]
            if not unit_clauses:
                break

            propagated_any = False
            for unit_cl in unit_clauses:
                unit_lit = unit_cl[0]
                v = abs(unit_lit)
                val = unit_lit > 0
                if v in cur:
                    if cur[v] != val:
                        stats["conflicts"] += 1
                        record("conflict", depth, clause=unit_cl)
                        return None
                    continue
                cur[v] = val
                stats["propagations"] += 1
                record("unit_prop", depth, var=v, val=val, clause=unit_cl)
                propagated_any = True
            if not propagated_any:
                break

        # Choose variable from shortest remaining clause (DPLL heuristic)
        chosen: int | None = None
        if remaining:
            shortest = min(remaining, key=len)
            chosen = abs(shortest[0])
        if chosen is None:
            return None

        for val in (True, False):
            stats["decisions"] += 1
            record("decide", depth + 1, var=chosen, val=val)
            nxt = dict(cur)
            nxt[chosen] = val
            res = solve_rec(nxt, depth + 1)
            if res is not None:
                return res
            record("backtrack", depth + 1, var=chosen, val=val)

        return None

    sol = solve_rec({}, 0)
    if sol is None:
        status = "TIMEOUT" if steps >= max_steps else "UNSAT"
        if status == "UNSAT":
            record("unsat", 0)
    else:
        status = "SAT"

    return {
        "status": status,
        "assignment": sol or {},
        "stats": stats,
        "trace": trace,
    }


def encode_sudoku(grid: list[list[int]]) -> tuple[list[list[int]], int]:
    """Encode an NxN Sudoku (N=4 or N=9) into CNF clauses."""
    n = len(grid)
    box = math.isqrt(n)
    if box * box != n:
        raise ValueError("Sudoku grid size must be a perfect square (4 or 9)")

    def var(r: int, c: int, d: int) -> int:
        return (r * n + c) * n + d

    clauses: list[list[int]] = []

    # Cell constraints: at least one digit, at most one digit
    for r in range(n):
        for c in range(n):
            clauses.append([var(r, c, d) for d in range(1, n + 1)])
            for d1 in range(1, n + 1):
                for d2 in range(d1 + 1, n + 1):
                    clauses.append([-var(r, c, d1), -var(r, c, d2)])

    # Row constraints
    for r in range(n):
        for d in range(1, n + 1):
            clauses.append([var(r, c, d) for c in range(n)])

    # Column constraints
    for c in range(n):
        for d in range(1, n + 1):
            clauses.append([var(r, c, d) for r in range(n)])

    # Box constraints
    for br in range(0, n, box):
        for bc in range(0, n, box):
            for d in range(1, n + 1):
                clauses.append(
                    [var(br + dr, bc + dc, d) for dr in range(box) for dc in range(box)]
                )

    # Clues
    for r in range(n):
        for c in range(n):
            d = int(grid[r][c])
            if d > 0:
                clauses.append([var(r, c, d)])

    return clauses, n * n * n


def decode_sudoku(assignment: dict[int, bool], n: int) -> list[list[int]]:
    grid = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            for d in range(1, n + 1):
                v = (r * n + c) * n + d
                if assignment.get(v, False):
                    grid[r][c] = d
                    break
    return grid


def encode_graph_3col(num_nodes: int, edges: list[list[int]]) -> tuple[list[list[int]], int]:
    """Encode Graph 3-Coloring into CNF clauses."""
    colors = 3

    def var(node: int, color: int) -> int:
        return node * colors + color + 1

    clauses: list[list[int]] = []
    for u in range(num_nodes):
        clauses.append([var(u, c) for c in range(colors)])
        for c1 in range(colors):
            for c2 in range(c1 + 1, colors):
                clauses.append([-var(u, c1), -var(u, c2)])

    for u, v in edges:
        for c in range(colors):
            clauses.append([-var(u, c), -var(v, c)])

    return clauses, num_nodes * colors


def decode_graph_3col(assignment: dict[int, bool], num_nodes: int) -> list[int]:
    colors = [-1] * num_nodes
    for u in range(num_nodes):
        for c in range(3):
            v = u * 3 + c + 1
            if assignment.get(v, False):
                colors[u] = c
                break
    return colors


def solve_problem(mode: str, payload: dict[str, Any], max_steps: int = 50000) -> dict[str, Any]:
    """Encode and solve a Sudoku or Graph 3-Coloring problem."""
    if mode == "sudoku":
        grid = payload["grid"]
        clauses, num_vars = encode_sudoku(grid)
        res = dpll_solve(clauses, num_vars, max_steps=max_steps)
        solution = decode_sudoku(res["assignment"], len(grid)) if res["status"] == "SAT" else None
    elif mode == "graph":
        num_nodes = int(payload["num_nodes"])
        edges = payload["edges"]
        clauses, num_vars = encode_graph_3col(num_nodes, edges)
        res = dpll_solve(clauses, num_vars, max_steps=max_steps)
        solution = decode_graph_3col(res["assignment"], num_nodes) if res["status"] == "SAT" else None
    else:
        raise ValueError(f"Unsupported mode {mode!r}")

    return {
        "status": res["status"],
        "solution": solution,
        "stats": res["stats"],
        "trace": res["trace"],
        "clauses_preview": clauses[:60],
    }


def step_problem(mode: str, payload: dict[str, Any], step_index: int = 0) -> dict[str, Any]:
    """Return partial assignment and step details at `step_index` of the DPLL trace."""
    full = solve_problem(mode, payload)
    trace = full["trace"]
    idx = max(0, min(step_index, len(trace) - 1)) if trace else 0
    partial: dict[int, bool] = {}
    for item in trace[: idx + 1]:
        if item["event"] in ("decide", "unit_prop") and item["var"] is not None:
            partial[int(item["var"])] = bool(item["val"])
    return {
        "step_index": idx,
        "total_steps": len(trace),
        "step": trace[idx] if trace else None,
        "partial_assignment": {str(k): v for k, v in partial.items()},
        "status": full["status"],
    }


PRESETS: dict[str, dict[str, Any]] = {
    "sudoku_4x4": {
        "title": "4x4 Sudoku",
        "mode": "sudoku",
        "payload": {
            "grid": [
                [1, 0, 0, 4],
                [0, 0, 1, 0],
                [0, 4, 0, 0],
                [2, 0, 0, 3],
            ]
        },
    },
    "sudoku_9x9": {
        "title": "9x9 Sudoku (Easy)",
        "mode": "sudoku",
        "payload": {
            "grid": [
                [5, 3, 4, 6, 7, 8, 9, 1, 2],
                [6, 7, 2, 1, 9, 5, 3, 4, 8],
                [1, 9, 8, 3, 4, 2, 5, 6, 7],
                [8, 5, 9, 7, 6, 1, 4, 2, 3],
                [4, 2, 6, 8, 5, 3, 7, 9, 1],
                [7, 1, 3, 9, 2, 4, 8, 5, 6],
                [9, 6, 1, 5, 3, 7, 2, 8, 4],
                [2, 8, 7, 4, 1, 9, 6, 3, 5],
                [3, 4, 5, 2, 8, 6, 1, 7, 0],
            ]
        },
    },
    "graph_3col": {
        "title": "3-Colorable Graph (5 nodes)",
        "mode": "graph",
        "payload": {
            "num_nodes": 5,
            "edges": [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 2]],
        },
    },
    "graph_k4_unsat": {
        "title": "K4 Clique (UNSAT for 3-Coloring)",
        "mode": "graph",
        "payload": {
            "num_nodes": 4,
            "edges": [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]],
        },
    },
}
