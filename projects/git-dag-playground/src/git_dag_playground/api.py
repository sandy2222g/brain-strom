"""FastAPI application for Git DAG Playground."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, _build_dag_view, exec_command, init_repo

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Git DAG Playground", version="1.0.0")


class InitRequest(BaseModel):
    preset: str = "feature_merge"


class ExecRequest(BaseModel):
    state: dict[str, Any]
    command: str


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/init")
def init_endpoint(req: InitRequest) -> dict[str, Any]:
    state = init_repo(req.preset)
    dag = _build_dag_view(state)
    return {"state": state, "log": f"Initialized {req.preset}", **dag, "conflicts": state["conflicts"]}


@app.post("/api/exec")
def exec_endpoint(req: ExecRequest) -> dict[str, Any]:
    try:
        return exec_command(req.state, req.command)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
