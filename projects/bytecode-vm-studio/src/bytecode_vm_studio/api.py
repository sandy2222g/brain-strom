"""FastAPI application for Bytecode VM Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, CompileError, VMRuntimeError, compile_source, run_source

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Bytecode VM Studio", version="1.0.0")


class CompileRequest(BaseModel):
    source: str


class RunRequest(BaseModel):
    source: str
    max_steps: int = 1000
    step_index: int | None = None


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/compile")
def compile_endpoint(req: CompileRequest) -> dict[str, Any]:
    try:
        return compile_source(req.source)
    except CompileError as exc:
        return {
            "tokens": [],
            "ast": None,
            "bytecode": [],
            "functions": {},
            "diagnostics": [{"message": exc.message, "line": exc.line, "col": exc.col}],
        }


@app.post("/api/step")
def step_endpoint(req: RunRequest) -> dict[str, Any]:
    try:
        step_idx = 0 if req.step_index is None else req.step_index
        return run_source(req.source, max_steps=req.max_steps, step_index=step_idx)
    except (CompileError, VMRuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/run")
def run_endpoint(req: RunRequest) -> dict[str, Any]:
    try:
        return run_source(req.source, max_steps=req.max_steps, step_index=req.step_index)
    except (CompileError, VMRuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
