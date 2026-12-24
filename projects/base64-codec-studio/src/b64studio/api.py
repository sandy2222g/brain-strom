from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from b64studio.core import transform_text

app = FastAPI(title="Base64 Codec Studio")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class TransformRequest(BaseModel):
    text: str
    mode: str = "encode"
    codec: str = "base64"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/transform")
def transform_endpoint(payload: TransformRequest) -> dict:
    try:
        return transform_text(payload.text, mode=payload.mode, codec=payload.codec)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
