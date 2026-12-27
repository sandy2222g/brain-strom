from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from jpathpick.core import pick_path

app = FastAPI(title="JSON Path Picker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class PickRequest(BaseModel):
    data: Any
    path: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/pick")
def pick_endpoint(payload: PickRequest) -> dict:
    try:
        return pick_path(payload.data, payload.path)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
