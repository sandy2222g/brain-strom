"""FastAPI app for Logic Circuit Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from circuitstudio.core import CircuitError, Gate, simulate, timing_diagram, truth_table

ROOT = Path(__file__).resolve().parents[2]

PRESETS: dict[str, dict[str, Any]] = {
    "half-adder": {
        "name": "Half Adder (Sum & Carry)",
        "output_id": "SUM",
        "gates": [
            {"id": "A", "kind": "INPUT", "inputs": []},
            {"id": "B", "kind": "INPUT", "inputs": []},
            {"id": "SUM", "kind": "XOR", "inputs": ["A", "B"]},
            {"id": "CARRY", "kind": "AND", "inputs": ["A", "B"]},
        ],
    },
    "mux-2to1": {
        "name": "2-to-1 Multiplexer",
        "output_id": "OUT",
        "gates": [
            {"id": "D0", "kind": "INPUT", "inputs": []},
            {"id": "D1", "kind": "INPUT", "inputs": []},
            {"id": "SEL", "kind": "INPUT", "inputs": []},
            {"id": "NSEL", "kind": "NOT", "inputs": ["SEL"]},
            {"id": "P0", "kind": "AND", "inputs": ["D0", "NSEL"]},
            {"id": "P1", "kind": "AND", "inputs": ["D1", "SEL"]},
            {"id": "OUT", "kind": "OR", "inputs": ["P0", "P1"]},
        ],
    },
}


class GateIn(BaseModel):
    id: str = Field(min_length=1, max_length=24)
    kind: str = Field(min_length=1, max_length=12)
    inputs: list[str] = Field(default_factory=list, max_length=16)


class SimIn(BaseModel):
    gates: list[GateIn] = Field(min_length=1, max_length=64)
    inputs: dict[str, int] = Field(default_factory=dict)


class TruthIn(BaseModel):
    gates: list[GateIn] = Field(min_length=1, max_length=64)
    output_id: str = Field(min_length=1, max_length=24)


class TimingIn(BaseModel):
    gates: list[GateIn] = Field(min_length=1, max_length=64)
    trace: list[dict[str, int]] = Field(min_length=1, max_length=64)


app = FastAPI(title="Logic Circuit Studio", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/presets")
def presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/simulate")
def run_sim(body: SimIn) -> dict[str, Any]:
    try:
        gates = [Gate(g.id, g.kind, tuple(g.inputs)) for g in body.gates]
        return {"values": simulate(gates, body.inputs)}
    except CircuitError as err:
        raise HTTPException(422, str(err)) from err


@app.post("/truth-table")
def run_truth(body: TruthIn) -> dict[str, Any]:
    try:
        gates = [Gate(g.id, g.kind, tuple(g.inputs)) for g in body.gates]
        return truth_table(gates, body.output_id)
    except CircuitError as err:
        raise HTTPException(422, str(err)) from err


@app.post("/timing")
def run_timing(body: TimingIn) -> dict[str, Any]:
    try:
        gates = [Gate(g.id, g.kind, tuple(g.inputs)) for g in body.gates]
        return timing_diagram(gates, body.trace)
    except CircuitError as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    p = ROOT / "static" / "index.html"
    if not p.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(p)
