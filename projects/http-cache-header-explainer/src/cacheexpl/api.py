from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from cacheexpl.core import explain_cache_control

app = FastAPI(title="HTTP Cache Header Explainer")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ExplainRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/explain")
def explain_endpoint(payload: ExplainRequest) -> dict:
    try:
        return explain_cache_control(payload.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
