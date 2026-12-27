from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvtrans.api import app
from csvtrans.core import transpose_csv

client = TestClient(app)


def test_square_csv() -> None:
    res = transpose_csv("a,b\n1,2\n")
    assert res == {
        "csv": "a,1\nb,2\n",
        "original_rows": 2,
        "original_cols": 2,
        "rows": 2,
        "cols": 2,
    }


def test_rectangular_csv() -> None:
    res = transpose_csv("a,b,c\n1,2,3\n")
    assert res == {
        "csv": "a,1\nb,2\nc,3\n",
        "original_rows": 2,
        "original_cols": 3,
        "rows": 3,
        "cols": 2,
    }


def test_ragged_row_padding() -> None:
    res = transpose_csv("a,b,c\n1\n")
    assert res == {
        "csv": "a,1\nb,\nc,\n",
        "original_rows": 2,
        "original_cols": 3,
        "rows": 3,
        "cols": 2,
    }


def test_empty_csv_raises_value_error() -> None:
    with pytest.raises(ValueError):
        transpose_csv("")
    with pytest.raises(ValueError):
        transpose_csv("   \n\n ")


def test_api_health_index_and_transpose() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Transpose Tool" in idx.text

    ok = client.post("/transpose", json={"csv_text": "x,y\n1,2\n"})
    assert ok.status_code == 200
    assert ok.json()["csv"] == "x,1\ny,2\n"

    bad = client.post("/transpose", json={"csv_text": ""})
    assert bad.status_code == 400
