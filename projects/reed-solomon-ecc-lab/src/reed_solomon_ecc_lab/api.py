"""FastAPI application for Reed-Solomon ECC Lab."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, rs_decode, rs_encode

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Reed-Solomon ECC Lab", version="1.0.0")


class EncodeRequest(BaseModel):
    message: str
    nsym: int = 8


class DecodeRequest(BaseModel):
    codeword: list[int]
    nsym: int = 8
    corruptions: list[dict[str, int]] = []


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/encode")
def encode_endpoint(req: EncodeRequest) -> dict[str, Any]:
    return rs_encode(req.message, nsym=req.nsym)


@app.post("/api/decode")
def decode_endpoint(req: DecodeRequest) -> dict[str, Any]:
    return rs_decode(req.codeword, nsym=req.nsym, corruptions=req.corruptions)
