from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from chmodcalc.core import from_octal, from_symbolic

app = FastAPI(title="Chmod Calc Studio")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ConvertRequest(BaseModel):
    value: str
    mode: str = "octal"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/convert")
def convert_endpoint(payload: ConvertRequest) -> dict:
    try:
        if payload.mode == "octal":
            return from_octal(payload.value)
        if payload.mode == "symbolic":
            return from_symbolic(payload.value)
        raise ValueError("mode must be 'octal' or 'symbolic'")
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
