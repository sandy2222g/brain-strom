from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from wordwrap.core import wrap_text

app = FastAPI(title="Word Wrap Formatter")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class WrapRequest(BaseModel):
    text: str
    width: int = 80
    prefix: str = ""
    break_long_words: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/wrap")
def wrap_endpoint(payload: WrapRequest) -> dict:
    try:
        return wrap_text(
            payload.text,
            width=payload.width,
            prefix=payload.prefix,
            break_long_words=payload.break_long_words,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
