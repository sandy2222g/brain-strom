"""FastAPI application for B+ Tree Index Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, init_tree, run_op

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="B+ Tree Index Studio", version="1.0.0")


class InitRequest(BaseModel):
    order: int = 3


class OpRequest(BaseModel):
    state: dict[str, Any]
    op: str
    key: int = 0
    high_key: int | None = None


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/init")
def init_endpoint(req: InitRequest) -> dict[str, Any]:
    try:
        state = init_tree(order=req.order)
        return {
            "state": state,
            "tree_nodes": list(state["nodes"].values()),
            "leaf_chain": [[]],
            "path": [],
            "events": [],
            "range_result": [],
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/op")
def op_endpoint(req: OpRequest) -> dict[str, Any]:
    try:
        return run_op(req.state, req.op, key=req.key, high_key=req.high_key)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
