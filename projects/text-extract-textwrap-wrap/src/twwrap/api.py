"""FastAPI application for text wrapping to a list of lines."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from .core import wrap_to_list

STATIC_INDEX = Path(__file__).resolve().parents[2] / "static" / "index.html"

app = FastAPI(title="Text Wrap to List")


class WrapRequest(BaseModel):
    text: str
    width: int = 70


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_INDEX)


@app.post("/wrap")
def wrap(payload: WrapRequest) -> dict[str, list[str] | int]:
    try:
        return wrap_to_list(payload.text, width=payload.width)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
