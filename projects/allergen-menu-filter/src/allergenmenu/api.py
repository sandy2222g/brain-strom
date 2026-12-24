from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from allergenmenu.core import MENU, filter_menu

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Allergen Menu Filter", version="1.0.0")


class SafeIn(BaseModel):
    allergens: list[str] = []


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/menu")
def get_menu() -> dict[str, Any]:
    return {"menu": MENU}


@app.post("/api/safe")
def safe(body: SafeIn) -> dict[str, Any]:
    return filter_menu(body.allergens)


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
