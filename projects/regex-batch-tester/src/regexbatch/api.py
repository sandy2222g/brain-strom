from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from regexbatch.core import test_batch

app = FastAPI(title="Regex Batch Tester")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class BatchTestRequest(BaseModel):
    pattern: str
    text: str
    ignore_case: bool = False
    full_match: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/test")
def test_endpoint(payload: BatchTestRequest) -> dict:
    lines = payload.text.splitlines()
    try:
        return test_batch(
            pattern=payload.pattern,
            lines=lines,
            ignore_case=payload.ignore_case,
            full_match=payload.full_match,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
