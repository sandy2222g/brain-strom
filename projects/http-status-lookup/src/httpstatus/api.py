from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from httpstatus.core import lookup_code, search_statuses

app = FastAPI(title="HTTP Status Lookup")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/status/{code}")
def status_endpoint(code: int) -> dict:
    try:
        return lookup_code(code)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get("/search")
def search_endpoint(q: str = "") -> dict:
    results = search_statuses(q)
    return {"results": results, "count": len(results)}
