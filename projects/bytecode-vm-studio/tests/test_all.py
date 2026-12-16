"""Tests for Bytecode VM Studio."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from bytecode_vm_studio.api import app
from bytecode_vm_studio.core import (
    CompileError,
    VMRuntimeError,
    compile_source,
    run_source,
)

client = TestClient(app)


def test_compile_error_reporting() -> None:
    with pytest.raises(CompileError):
        compile_source("let x = ;")
    resp = client.post("/api/compile", json={"source": "let x = @;"})
    assert resp.status_code == 200
    data = resp.json()
    assert len(data["diagnostics"]) == 1


def test_arithmetic_precedence() -> None:
    res = run_source("let a = 2 + 3 * 4 - 6 / 2;\nprint a;\n")
    assert res["halted"] is True
    assert res["snapshot"]["globals"]["a"] == 11
    assert res["snapshot"]["stdout"] == ["11"]


def test_if_else_branching() -> None:
    src = """
    let x = 10;
    let y = 0;
    if x < 5 {
      y = 1;
    } else {
      y = 2;
    }
    print y;
    """
    res = run_source(src)
    assert res["snapshot"]["globals"]["y"] == 2
    assert res["snapshot"]["stdout"] == ["2"]


def test_while_loop_accumulation() -> None:
    src = """
    let i = 1;
    let total = 0;
    while i <= 5 {
      total = total + i;
      i = i + 1;
    }
    print total;
    """
    res = run_source(src)
    assert res["snapshot"]["globals"]["total"] == 15
    assert res["snapshot"]["stdout"] == ["15"]


def test_recursive_factorial_and_fibonacci() -> None:
    fact_src = """
    fn fact(n) {
      if n < 2 { return 1; }
      return n * fact(n - 1);
    }
    let ans = fact(5);
    print ans;
    """
    res_fact = run_source(fact_src)
    assert res_fact["snapshot"]["globals"]["ans"] == 120
    assert res_fact["snapshot"]["stdout"] == ["120"]

    fib_src = """
    fn fib(n) {
      if n < 2 { return n; }
      return fib(n - 1) + fib(n - 2);
    }
    let res = fib(6);
    print res;
    """
    res_fib = run_source(fib_src)
    assert res_fib["snapshot"]["globals"]["res"] == 8
    assert res_fib["snapshot"]["stdout"] == ["8"]


def test_div_by_zero_and_max_steps_guard() -> None:
    with pytest.raises(VMRuntimeError, match="Division by zero"):
        run_source("let x = 10 / 0;")
    with pytest.raises(VMRuntimeError, match="Max steps"):
        run_source("while 1 { let x = 1; }", max_steps=50)


def test_api_endpoints_and_stepping() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "factorial" in presets

    step0 = client.post("/api/step", json={"source": "let a = 7;\nprint a;", "step_index": 0}).json()
    assert step0["steps_executed"] == 0
    assert step0["halted"] is False

    step_done = client.post("/api/run", json={"source": "let a = 7;\nprint a;"}).json()
    assert step_done["halted"] is True
    assert step_done["snapshot"]["stdout"] == ["7"]
