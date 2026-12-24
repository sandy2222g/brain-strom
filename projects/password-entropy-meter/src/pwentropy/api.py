from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from pwentropy.core import estimate_entropy

app = FastAPI(title="Password Entropy Meter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class EstimateRequest(BaseModel):
    password: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/estimate")
def estimate_endpoint(payload: EstimateRequest) -> dict:
    return estimate_entropy(payload.password)
