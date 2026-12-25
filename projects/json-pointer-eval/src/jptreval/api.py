"""FastAPI app for JSON Pointer Eval."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import eval_pointer

app = FastAPI(title="JSON Pointer Eval")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class EvalRequest(BaseModel):
    data: Any
    pointer: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/eval")
def eval_endpoint(req: EvalRequest) -> dict[str, Any]:
    try:
        return eval_pointer(data=req.data, pointer=req.pointer)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
