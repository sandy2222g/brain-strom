from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from corsbuild.core import build_cors_headers

app = FastAPI(title="HTTP CORS Header Builder")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class BuildRequest(BaseModel):
    origin: str = "*"
    methods: list[str] | None = None
    headers: list[str] | None = None
    allow_credentials: bool = False
    max_age: int = 600


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/build")
def build_endpoint(payload: BuildRequest) -> dict:
    try:
        return build_cors_headers(
            origin=payload.origin,
            methods=payload.methods,
            headers=payload.headers,
            allow_credentials=payload.allow_credentials,
            max_age=payload.max_age,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
