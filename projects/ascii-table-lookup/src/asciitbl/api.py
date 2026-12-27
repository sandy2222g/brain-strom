from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from asciitbl.core import inspect_text, lookup_code

app = FastAPI(title="ASCII Table Lookup")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class InspectRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/code/{code}")
def code_endpoint(code: int) -> dict:
    try:
        return lookup_code(code)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/inspect")
def inspect_endpoint(payload: InspectRequest) -> dict:
    items = inspect_text(payload.text)
    return {"items": items, "count": len(items)}
