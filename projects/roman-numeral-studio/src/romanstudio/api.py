from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from romanstudio.core import int_to_roman, roman_to_int

app = FastAPI(title="Roman Numeral Studio")
STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"


class ConvertRequest(BaseModel):
    value: str
    mode: str = "to_roman"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.post("/convert")
def convert_endpoint(payload: ConvertRequest) -> dict:
    try:
        if payload.mode == "to_roman":
            n = int(payload.value.strip())
            output: str | int = int_to_roman(n)
        elif payload.mode == "to_int":
            output = roman_to_int(payload.value)
        else:
            raise ValueError("mode must be 'to_roman' or 'to_int'")
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"input": payload.value, "output": output, "mode": payload.mode}
