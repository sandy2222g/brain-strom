from __future__ import annotations

import math
from datetime import date


class FeeError(ValueError):
    """Invalid invoice input."""


def calculate_late_fee(
    amount: float,
    due_date: str,
    today: str,
    flat_fee: float = 0.0,
    annual_rate_pct: float = 0.0,
    grace_days: int = 0,
) -> dict[str, object]:
    if not math.isfinite(amount) or amount <= 0:
        raise FeeError("amount must be positive")
    if not math.isfinite(flat_fee) or flat_fee < 0:
        raise FeeError("flat_fee must be non-negative")
    if not math.isfinite(annual_rate_pct) or annual_rate_pct < 0:
        raise FeeError("annual_rate_pct must be non-negative")
    if isinstance(grace_days, bool) or grace_days < 0:
        raise FeeError("grace_days must be non-negative")
    try:
        due = date.fromisoformat(due_date)
        now = date.fromisoformat(today)
    except ValueError as err:
        raise FeeError(f"bad date: {err}") from err
    raw_late = (now - due).days
    days_late = max(0, raw_late - grace_days)
    if days_late == 0:
        return {"days_late": 0, "flat_fee": 0.0, "interest": 0.0, "total": round(amount, 2)}
    interest = amount * (annual_rate_pct / 100.0) * (days_late / 365.0)
    total = amount + flat_fee + interest
    return {
        "days_late": days_late,
        "flat_fee": round(flat_fee, 2),
        "interest": round(interest, 2),
        "total": round(total, 2),
    }
