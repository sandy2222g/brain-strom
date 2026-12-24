from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from strdiff.core import compute_diff

app = FastAPI(title="String Diff Inline")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class DiffRequest(BaseModel):
    left: str
    right: str
    context: int = 3


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/diff")
def diff_endpoint(payload: DiffRequest) -> dict:
    try:
        return compute_diff(payload.left, payload.right, context=payload.context)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
