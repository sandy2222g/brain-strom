from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from httpneg.core import negotiate_media

app = FastAPI(title="HTTP Content Negotiator")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class NegotiateRequest(BaseModel):
    accept_header: str
    available: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/negotiate")
def negotiate_endpoint(payload: NegotiateRequest) -> dict:
    try:
        return negotiate_media(payload.accept_header, payload.available)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
