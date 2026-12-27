from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from qsinspect.core import inspect_url

app = FastAPI(title="Query String Inspector")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class InspectRequest(BaseModel):
    raw: str
    sort_keys: bool = True
    drop_empty: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/inspect")
def inspect_endpoint(payload: InspectRequest) -> dict:
    try:
        return inspect_url(
            raw=payload.raw,
            sort_keys=payload.sort_keys,
            drop_empty=payload.drop_empty,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
