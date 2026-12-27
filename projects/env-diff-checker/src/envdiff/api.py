from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from envdiff.core import diff_env

app = FastAPI(title="Env Diff Checker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class DiffRequest(BaseModel):
    left: str
    right: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/diff")
def diff_endpoint(payload: DiffRequest) -> dict:
    return diff_env(payload.left, payload.right)
