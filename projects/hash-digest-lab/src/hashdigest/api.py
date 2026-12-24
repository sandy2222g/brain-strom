from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from hashdigest.core import compute_digests, verify_digest

app = FastAPI(title="Hash Digest Lab")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class DigestRequest(BaseModel):
    text: str
    algorithm: str | None = None


class VerifyRequest(BaseModel):
    text: str
    expected_hex: str
    algorithm: str = "sha256"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/digest")
def digest_endpoint(payload: DigestRequest) -> dict:
    try:
        return compute_digests(payload.text, algorithm=payload.algorithm)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/verify")
def verify_endpoint(payload: VerifyRequest) -> dict:
    try:
        return verify_digest(payload.text, payload.expected_hex, algorithm=payload.algorithm)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
