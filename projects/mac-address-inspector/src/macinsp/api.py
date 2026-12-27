from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from macinsp.core import inspect_mac

app = FastAPI(title="MAC Address Inspector")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class InspectRequest(BaseModel):
    mac: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/inspect")
def inspect_endpoint(payload: InspectRequest) -> dict:
    try:
        return inspect_mac(payload.mac)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
