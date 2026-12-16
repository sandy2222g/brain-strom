import pytest
from fastapi.testclient import TestClient

from circuitstudio.api import app
from circuitstudio.core import CircuitError, Gate, simulate, timing_diagram, truth_table

c = TestClient(app)

HALF_ADDER = [
    Gate("A", "INPUT"),
    Gate("B", "INPUT"),
    Gate("SUM", "XOR", ("A", "B")),
    Gate("CARRY", "AND", ("A", "B")),
]


def test_simulate_and_cycle_detection() -> None:
    res = simulate(HALF_ADDER, {"A": 1, "B": 1})
    assert res["SUM"] == 0 and res["CARRY"] == 1
    cyclic = [Gate("A", "NOT", ("B",)), Gate("B", "NOT", ("A",))]
    with pytest.raises(CircuitError, match="cycle"):
        simulate(cyclic, {})


def test_truth_table_and_timing() -> None:
    tt = truth_table(HALF_ADDER, "CARRY")
    assert tt["sop"] == "A & B" and len(tt["rows"]) == 4
    tm = timing_diagram(HALF_ADDER, [{"A": 0, "B": 1}, {"A": 1, "B": 1}])
    assert tm["signals"]["SUM"] == [1, 0] and tm["signals"]["CARRY"] == [0, 1]


def test_api_endpoints() -> None:
    assert c.get("/health").json() == {"status": "ok"}
    assert c.get("/").status_code == 200
    presets = c.get("/presets").json()["presets"]
    assert "half-adder" in presets
    r = c.post("/simulate", json={"gates": presets["half-adder"]["gates"], "inputs": {"A": 1, "B": 0}}).json()
    assert r["values"]["SUM"] == 1 and r["values"]["CARRY"] == 0
    assert c.post("/truth-table", json={"gates": presets["half-adder"]["gates"], "output_id": "SUM"}).status_code == 200
    assert c.post("/timing", json={"gates": presets["half-adder"]["gates"], "trace": [{"A": 1, "B": 1}]}).status_code == 200
