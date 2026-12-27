from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from uaparse.core import parse_user_agent

app = FastAPI(title="HTTP User-Agent Parser")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ParseRequest(BaseModel):
    user_agent: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/parse")
def parse_endpoint(payload: ParseRequest) -> dict:
    try:
        return parse_user_agent(payload.user_agent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
