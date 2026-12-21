"""FastAPI app for LLVM IR CFG Optimizer."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from llvm_ir_cfg_optimizer.core import IRError, optimize_ir

ROOT = Path(__file__).resolve().parents[2]

PRESETS: dict[str, str] = {
    "constant-chain": (
        "entry:\n"
        "  a = 2 + 3\n"
        "  b = a\n"
        "  dead = 99 * 2\n"
        "  c = b * 4\n"
        "  ret c"
    ),
    "diamond-cfg": (
        "entry:\n"
        "  x = 1 + 2\n"
        "  br cond, then_blk, else_blk\n"
        "then_blk:\n"
        "  y = x + 10\n"
        "  jmp merge\n"
        "else_blk:\n"
        "  y = x + 20\n"
        "  jmp merge\n"
        "merge:\n"
        "  ret y"
    ),
}


class OptimizeIn(BaseModel):
    ir_source: str = Field(min_length=1, max_length=8000)
    passes: list[str] = Field(default_factory=lambda: ["const_fold", "copy_prop", "dce"])


app = FastAPI(title="LLVM IR CFG Optimizer", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/presets")
def presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/optimize")
def optimize(body: OptimizeIn) -> dict[str, Any]:
    try:
        return optimize_ir(body.ir_source, body.passes)
    except IRError as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    p = ROOT / "static" / "index.html"
    if not p.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(p)
