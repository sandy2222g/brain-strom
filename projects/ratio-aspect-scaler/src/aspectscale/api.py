from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from aspectscale.core import AspectError, scale_dimensions

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Aspect Ratio Scaler", version="1.0.0")


class ScaleIn(BaseModel):
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    target_width: int | None = Field(default=None, gt=0)
    target_height: int | None = Field(default=None, gt=0)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/scale")
def scale(body: ScaleIn) -> dict[str, Any]:
    try:
        return scale_dimensions(body.width, body.height, body.target_width, body.target_height)
    except AspectError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
