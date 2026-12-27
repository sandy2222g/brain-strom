from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from basicauth.core import decode_basic, encode_basic

app = FastAPI(title="HTTP Basic Auth Tool")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class EncodeRequest(BaseModel):
    username: str
    password: str


class DecodeRequest(BaseModel):
    header: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/encode")
def encode_endpoint(payload: EncodeRequest) -> dict:
    try:
        return encode_basic(payload.username, payload.password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/decode")
def decode_endpoint(payload: DecodeRequest) -> dict:
    try:
        return decode_basic(payload.header)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
