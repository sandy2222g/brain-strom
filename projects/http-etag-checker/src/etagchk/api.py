from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from etagchk.core import check_etag

app = FastAPI(title="HTTP ETag Checker")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class CheckRequest(BaseModel):
    current_etag: str
    if_none_match: str
    strong: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/check")
def check_endpoint(payload: CheckRequest) -> dict:
    try:
        return check_etag(payload.current_etag, payload.if_none_match, strong=payload.strong)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
