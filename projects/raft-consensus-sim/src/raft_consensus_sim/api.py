"""FastAPI application for Raft Consensus Simulator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import init_cluster, inject_fault, submit_command, tick_cluster

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Raft Consensus Simulator", version="1.0.0")


class InitRequest(BaseModel):
    node_count: int = 5
    seed: int = 42


class TickRequest(BaseModel):
    state: dict[str, Any]
    ticks: int = 1


class CommandRequest(BaseModel):
    state: dict[str, Any]
    command: str


class FaultRequest(BaseModel):
    state: dict[str, Any]
    action: str
    target: int


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/api/cluster/init")
def cluster_init(req: InitRequest) -> dict[str, Any]:
    try:
        return {"state": init_cluster(node_count=req.node_count, seed=req.seed)}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/cluster/tick")
def cluster_tick(req: TickRequest) -> dict[str, Any]:
    return tick_cluster(req.state, ticks=req.ticks)


@app.post("/api/cluster/command")
def cluster_command(req: CommandRequest) -> dict[str, Any]:
    try:
        return submit_command(req.state, req.command)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/cluster/fault")
def cluster_fault(req: FaultRequest) -> dict[str, Any]:
    try:
        return inject_fault(req.state, req.action, req.target)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
