from __future__ import annotations

from datetime import date


class LoanError(ValueError):
    """Invalid loan operation."""


def evaluate_loans(loans: list[dict[str, object]], today: str) -> list[dict[str, object]]:
    try:
        ref = date.fromisoformat(today)
    except ValueError as err:
        raise LoanError(f"bad date: {err}") from err
    out: list[dict[str, object]] = []
    for loan in loans:
        due = date.fromisoformat(str(loan["due_date"]))
        returned = bool(loan.get("returned", False))
        status = "returned" if returned else ("overdue" if due < ref else "out")
        out.append({**loan, "status": status})
    return out
