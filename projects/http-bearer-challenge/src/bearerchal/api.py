"""FastAPI server for http-bearer-challenge."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import build_bearer_challenge

app = FastAPI(title="http-bearer-challenge", version="0.1.0")
_INDEX_PATH = Path(__file__).resolve().parents[2] / "static" / "index.html"


class BearerRequest(BaseModel):
    realm: str = ""
    error: str = ""
    error_description: str = ""
    scope: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_PATH.read_text(encoding="utf-8")


@app.post("/build")
def build(payload: BearerRequest) -> dict:
    try:
        return build_bearer_challenge(
            realm=payload.realm,
            error=payload.error,
            error_description=payload.error_description,
            scope=payload.scope,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
