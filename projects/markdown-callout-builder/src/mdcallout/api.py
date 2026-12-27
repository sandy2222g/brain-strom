from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mdcallout.core import build_callout

app = FastAPI(title="Markdown Callout Builder")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class CalloutRequest(BaseModel):
    kind: str = "note"
    body: str
    title: str = ""


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/build")
def build_endpoint(payload: CalloutRequest) -> dict:
    try:
        return build_callout(payload.kind, payload.body, title=payload.title)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
