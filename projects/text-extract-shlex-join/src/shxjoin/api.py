"""FastAPI application for shell command joining."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import join_shell

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Shell Command Joiner")


class JoinRequest(BaseModel):
    tokens: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/join")
def join(payload: JoinRequest) -> dict[str, str | int]:
    return join_shell(payload.tokens)
