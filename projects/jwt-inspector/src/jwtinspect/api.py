from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from jwtinspect.core import JwtError, decode_jwt

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="JWT Inspector", version="1.0.0")


class TokenIn(BaseModel):
    token: str = Field(min_length=5, max_length=8000)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/decode")
def decode(body: TokenIn) -> dict[str, Any]:
    try:
        return decode_jwt(body.token)
    except JwtError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
