from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from lineshuf.core import shuffle_lines

app = FastAPI(title="Text Line Shuffle")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ShuffleRequest(BaseModel):
    text: str
    seed: int | None = None
    drop_blank: bool = True


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/shuffle")
def shuffle(payload: ShuffleRequest) -> dict[str, str | int | None]:
    return shuffle_lines(payload.text, seed=payload.seed, drop_blank=payload.drop_blank)
