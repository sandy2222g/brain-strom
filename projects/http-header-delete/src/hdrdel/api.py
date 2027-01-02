"""FastAPI server for http-header-delete."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import delete_header

app = FastAPI(title="http-header-delete", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class DeleteHeaderRequest(BaseModel):
    raw_headers: str
    name: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/delete")
def delete_endpoint(payload: DeleteHeaderRequest) -> dict:
    try:
        return delete_header(raw_headers=payload.raw_headers, name=payload.name)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
