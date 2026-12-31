"""FastAPI app for HTTP Expect Header Checker."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import check_expect

app = FastAPI(title="HTTP Expect Header Checker")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ExpectRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/check")
def check_endpoint(req: ExpectRequest) -> dict[str, Any]:
    try:
        return check_expect(req.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
