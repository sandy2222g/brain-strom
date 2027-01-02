"""FastAPI server for http-cors-allow-credentials."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import check_cors_credentials

app = FastAPI(title="http-cors-allow-credentials", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class CredentialsRequest(BaseModel):
    allow_origin: str
    allow_credentials: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/check")
def check(payload: CredentialsRequest) -> dict:
    try:
        return check_cors_credentials(
            allow_origin=payload.allow_origin,
            allow_credentials=payload.allow_credentials,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
