from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from uuidinsp.core import generate_uuids, inspect_uuid

app = FastAPI(title="UUID Inspector")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class InspectRequest(BaseModel):
    value: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/inspect")
def inspect_endpoint(payload: InspectRequest) -> dict:
    try:
        return inspect_uuid(payload.value)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/generate")
def generate_endpoint(count: int = 5) -> dict[str, list[str]]:
    try:
        return {"uuids": generate_uuids(count)}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
