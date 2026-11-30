"""Split a bill among people, with tip, using integer cents only."""

import math
from decimal import ROUND_HALF_UP, Decimal


def split_bill(total_cents: int, people: int, tip_pct: float) -> list[int]:
    """Return each person's share in cents.

    The tip is ``total_cents * tip_pct / 100``, rounded half-up to whole cents.
    The total plus tip is divided equally; any leftover cents go to person 0.
    The returned shares always sum to ``total_cents + tip``.
    """
    if isinstance(people, bool) or not isinstance(people, int) or people < 1:
        raise ValueError("people must be an integer >= 1")
    if isinstance(total_cents, bool) or not isinstance(total_cents, int) or total_cents < 0:
        raise ValueError("total_cents must be an integer >= 0")
    if isinstance(tip_pct, bool) or not isinstance(tip_pct, (int, float)):
        raise ValueError("tip_pct must be a number")
    if not math.isfinite(tip_pct) or tip_pct < 0:
        raise ValueError("tip_pct must be finite and >= 0")

    # Use the shortest decimal form of the percentage so 18.5 means exactly 18.5.
    pct = Decimal(repr(float(tip_pct)))
    tip_cents = int(
        (Decimal(total_cents) * pct / Decimal(100)).quantize(Decimal(1), rounding=ROUND_HALF_UP)
    )

    grand_total = total_cents + tip_cents
    base, remainder = divmod(grand_total, people)
    shares = [base] * people
    shares[0] += remainder
    return shares
