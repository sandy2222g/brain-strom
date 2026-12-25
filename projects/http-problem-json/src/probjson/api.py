"""FastAPI app for HTTP Problem JSON Builder."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import build_problem

app = FastAPI(title="HTTP Problem JSON Builder")
STATIC_DIR = Path(__file__).resolve().parents[2] / "static"


class ProblemRequest(BaseModel):
    status: int
    title: str = ""
    detail: str = ""
    type_uri: str = "about:blank"
    instance: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/build")
def build_endpoint(req: ProblemRequest) -> dict[str, Any]:
    try:
        return build_problem(
            status=req.status,
            title=req.title,
            detail=req.detail,
            type_uri=req.type_uri,
            instance=req.instance,
        )
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
