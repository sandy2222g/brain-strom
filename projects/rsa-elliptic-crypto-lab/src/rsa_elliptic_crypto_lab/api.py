"""FastAPI application for RSA & Elliptic Curve Crypto Lab."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, run_ecc, run_rsa

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="RSA & Elliptic Curve Crypto Lab", version="1.0.0")


class RSARequest(BaseModel):
    p: int = 61
    q: int = 53
    e: int = 17
    message: int = 65


class ECCRequest(BaseModel):
    a: int = 2
    b: int = 2
    p: int = 17
    G: list[int] = [5, 1]
    priv_a: int = 3
    priv_b: int = 7


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/rsa/run")
def rsa_endpoint(req: RSARequest) -> dict[str, Any]:
    try:
        return run_rsa(req.p, req.q, req.e, req.message)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/ecc/run")
def ecc_endpoint(req: ECCRequest) -> dict[str, Any]:
    try:
        return run_ecc(req.a, req.b, req.p, req.G, req.priv_a, req.priv_b)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
