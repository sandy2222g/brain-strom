from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from ipv4exp.core import summarize_range

app = FastAPI(title="IPv4 Range Expander")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class SummarizeRequest(BaseModel):
    start_ip: str
    end_ip: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/summarize")
def summarize_endpoint(payload: SummarizeRequest) -> dict:
    try:
        return summarize_range(payload.start_ip, payload.end_ip)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
