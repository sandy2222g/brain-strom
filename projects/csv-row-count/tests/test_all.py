from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvcnt.api import app
from csvcnt.core import count_csv

client = TestClient(app)


def test_count_csv_with_and_without_header() -> None:
    src = "a,b,c\n1,2,3\n4,5,6\n"
    with_hdr = count_csv(src, has_header=True)
    assert with_hdr == {
        "rows": 3,
        "data_rows": 2,
        "cols": 3,
        "headers": ["a", "b", "c"],
    }

    no_hdr = count_csv(src, has_header=False)
    assert no_hdr == {
        "rows": 3,
        "data_rows": 3,
        "cols": 3,
        "headers": [],
    }


def test_empty_csv_raises_value_error() -> None:
    with pytest.raises(ValueError):
        count_csv("")
    with pytest.raises(ValueError):
        count_csv("   \n  ")


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Row Count" in idx.text

    ok = client.post("/count", json={"csv_text": "x,y\n1,2\n", "has_header": True})
    assert ok.status_code == 200
    assert ok.json()["data_rows"] == 1

    bad = client.post("/count", json={"csv_text": ""})
    assert bad.status_code == 400
