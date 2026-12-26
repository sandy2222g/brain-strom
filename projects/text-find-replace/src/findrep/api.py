from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from findrep.core import find_replace

app = FastAPI(title="Text Find & Replace")

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"


class ReplaceRequest(BaseModel):
    text: str
    find: str
    replace: str = ""
    ignore_case: bool = False
    whole_word: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/replace")
def do_replace(payload: ReplaceRequest) -> dict[str, str | int]:
    try:
        return find_replace(
            payload.text,
            payload.find,
            replace=payload.replace,
            ignore_case=payload.ignore_case,
            whole_word=payload.whole_word,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
