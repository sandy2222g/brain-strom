from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from jsonflat.core import flatten_json, unflatten_json

app = FastAPI(title="JSON Flatten Studio")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class FlattenRequest(BaseModel):
    data: Any
    separator: str = "."


class UnflattenRequest(BaseModel):
    data: dict[str, Any]
    separator: str = "."


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/flatten")
def flatten_endpoint(payload: FlattenRequest) -> dict[str, Any]:
    try:
        result = flatten_json(payload.data, separator=payload.separator)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"result": result, "key_count": len(result)}


@app.post("/unflatten")
def unflatten_endpoint(payload: UnflattenRequest) -> dict[str, Any]:
    try:
        result = unflatten_json(payload.data, separator=payload.separator)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"result": result}
