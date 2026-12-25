from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvdrop.api import app
from csvdrop.core import drop_columns

client = TestClient(app)


def test_drop_one_and_multiple_columns() -> None:
    csv_text = "a,b,c\n1,2,3\n4,5,6\n"
    one = drop_columns(csv_text, ["b"])
    assert one == {
        "csv": "a,c\n1,3\n4,6\n",
        "dropped": ["b"],
        "remaining": ["a", "c"],
        "rows": 2,
    }

    two = drop_columns(csv_text, ["a", "c"])
    assert two == {
        "csv": "b\n2\n5\n",
        "dropped": ["a", "c"],
        "remaining": ["b"],
        "rows": 2,
    }


def test_errors_raise_value_error() -> None:
    with pytest.raises(ValueError):
        drop_columns("", ["a"])
    with pytest.raises(ValueError):
        drop_columns("a,b\n1,2\n", ["missing"])
    with pytest.raises(ValueError):
        drop_columns("a,b\n1,2\n", ["a", "b"])


def test_api_health_index_and_drop() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Column Dropper" in idx.text

    ok = client.post("/drop", json={"csv_text": "x,y\n1,2\n", "columns": ["y"]})
    assert ok.status_code == 200
    assert ok.json()["csv"] == "x\n1\n"

    bad = client.post("/drop", json={"csv_text": "x,y\n1,2\n", "columns": ["z"]})
    assert bad.status_code == 400
