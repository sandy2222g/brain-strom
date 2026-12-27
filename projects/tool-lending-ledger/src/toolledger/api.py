from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from toolledger.core import LoanError, evaluate_loans

ROOT = Path(__file__).resolve().parents[2]
app = FastAPI(title="Tool Lending Ledger", version="1.0.0")
_LOANS: list[dict[str, Any]] = []


class LoanIn(BaseModel):
    tool: str = Field(min_length=1, max_length=80)
    borrower: str = Field(min_length=1, max_length=80)
    due_date: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/loans")
def list_loans(today: str | None = None) -> dict[str, Any]:
    ref = today or date.today().isoformat()
    try:
        return {"loans": evaluate_loans(_LOANS, ref)}
    except LoanError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err


@app.post("/api/loans")
def create_loan(body: LoanIn) -> dict[str, Any]:
    try:
        date.fromisoformat(body.due_date)
    except ValueError as err:
        raise HTTPException(status_code=422, detail=f"bad date: {err}") from err
    item = {
        "id": len(_LOANS) + 1,
        "tool": body.tool,
        "borrower": body.borrower,
        "due_date": body.due_date,
        "returned": False,
    }
    _LOANS.append(item)
    return item


@app.post("/api/loans/{loan_id}/return")
def return_loan(loan_id: int) -> dict[str, Any]:
    for item in _LOANS:
        if item["id"] == loan_id:
            item["returned"] = True
            return item
    raise HTTPException(status_code=404, detail="loan not found")


@app.get("/")
def index() -> FileResponse:
    path = ROOT / "static" / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)
