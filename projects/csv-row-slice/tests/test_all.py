from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvslice.api import app
from csvslice.core import slice_csv

client = TestClient(app)


def test_slice_csv_keeps_header() -> None:
    src = "id,name\n1,A\n2,B\n3,C\n4,D\n"
    res = slice_csv(src, offset=1, limit=2)
    assert res == {
        "csv": "id,name\n2,B\n3,C\n",
        "total_data_rows": 4,
        "returned_rows": 2,
        "offset": 1,
        "limit": 2,
    }


def test_invalid_inputs_raise_value_error() -> None:
    with pytest.raises(ValueError):
        slice_csv("", offset=0, limit=5)
    with pytest.raises(ValueError):
        slice_csv("a,b\n1,2\n", offset=-1, limit=5)
    with pytest.raises(ValueError):
        slice_csv("a,b\n1,2\n", offset=0, limit=0)


def test_api_health_index_and_slice() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Row Slice" in idx.text

    ok = client.post("/slice", json={"csv_text": "k\n1\n2\n3\n", "offset": 1, "limit": 1})
    assert ok.status_code == 200
    assert ok.json()["csv"] == "k\n2\n"

    bad = client.post("/slice", json={"csv_text": "k\n1\n", "offset": -1, "limit": 1})
    assert bad.status_code == 400
