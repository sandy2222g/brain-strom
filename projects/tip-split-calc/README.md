# tip-split-calc

Split a restaurant bill among people with a tip percentage.

- All money is in integer cents, so there is no float drift.
- Tip = total x tip% rounded half-up to the nearest cent.
- Total plus tip is divided equally. Leftover cents go to the first payer (person 0).
- Shares always sum to exactly `total + tip`.
- Stdlib only. Python 3.10+.

## Library

```python
from tipsplit.core import split_bill

split_bill(1000, 3, 0)     # [334, 333, 333]
split_bill(2500, 1, 20)    # [3000]
```

Invalid input (people < 1, negative total, negative or non-finite tip) raises `ValueError`.

## Web page

Open `static/index.html` in a browser. Enter the bill amount, number of people and tip %. Each share is shown. The page has no external requests and follows light/dark system settings.

## Tests

```
cd projects/tip-split-calc
PYTHONPATH=src python -m pytest -q
```
