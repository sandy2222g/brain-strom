from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from cidrsplit.core import split_subnet

app = FastAPI(title="CIDR Subnet Splitter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class SplitRequest(BaseModel):
    cidr: str
    new_prefix: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/split")
def split_endpoint(payload: SplitRequest) -> dict:
    try:
        return split_subnet(payload.cidr, payload.new_prefix)
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
