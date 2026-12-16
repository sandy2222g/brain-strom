"""Tests for Constraint Sudoku SAT Solver."""

from __future__ import annotations

from fastapi.testclient import TestClient

from constraint_sudoku_sat.api import app
from constraint_sudoku_sat.core import (
    PRESETS,
    dpll_solve,
    encode_sudoku,
    solve_problem,
    step_problem,
)

client = TestClient(app)


def test_solve_4x4_and_9x9_sudoku() -> None:
    res4 = solve_problem("sudoku", PRESETS["sudoku_4x4"]["payload"])
    assert res4["status"] == "SAT"
    sol4 = res4["solution"]
    assert len(sol4) == 4
    for row in sol4:
        assert sorted(row) == [1, 2, 3, 4]

    res9 = solve_problem("sudoku", PRESETS["sudoku_9x9"]["payload"])
    assert res9["status"] == "SAT"
    sol9 = res9["solution"]
    assert len(sol9) == 9
    for row in sol9:
        assert sorted(row) == list(range(1, 10))


def test_unsat_contradictory_sudoku() -> None:
    # Two 1s in the same row
    bad_grid = [
        [1, 1, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    res = solve_problem("sudoku", {"grid": bad_grid})
    assert res["status"] == "UNSAT"
    assert res["solution"] is None


def test_graph_3_coloring_sat_and_k4_unsat() -> None:
    res_sat = solve_problem("graph", PRESETS["graph_3col"]["payload"])
    assert res_sat["status"] == "SAT"
    colors = res_sat["solution"]
    for u, v in PRESETS["graph_3col"]["payload"]["edges"]:
        assert colors[u] != colors[v]

    res_unsat = solve_problem("graph", PRESETS["graph_k4_unsat"]["payload"])
    assert res_unsat["status"] == "UNSAT"
    assert res_unsat["solution"] is None


def test_unit_propagation_reduces_decisions() -> None:
    clauses, num_vars = encode_sudoku(PRESETS["sudoku_4x4"]["payload"]["grid"])
    with_up = dpll_solve(clauses, num_vars, max_steps=5000, use_unit_prop=True)
    without_up = dpll_solve(clauses, num_vars, max_steps=5000, use_unit_prop=False)
    assert with_up["status"] == "SAT"
    assert with_up["stats"]["decisions"] < without_up["stats"]["decisions"]


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "sudoku_4x4" in presets

    solve_res = client.post(
        "/api/solve",
        json={"mode": "graph", "payload": presets["graph_3col"]["payload"]},
    )
    assert solve_res.status_code == 200
    assert solve_res.json()["status"] == "SAT"

    step_res = step_problem("graph", presets["graph_3col"]["payload"], step_index=1)
    assert step_res["total_steps"] >= 1
