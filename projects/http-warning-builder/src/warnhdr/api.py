"""FastAPI app for HTTP Warning Header Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_warning

app = FastAPI(title="HTTP Warning Header Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class WarningRequest(BaseModel):
    code: int
    agent: str
    text: str
    date_http: str | None = None


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: WarningRequest) -> dict[str, Any]:
    try:
        return build_warning(
            code=req.code,
            agent=req.agent,
            text=req.text,
            date_http=req.date_http,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
