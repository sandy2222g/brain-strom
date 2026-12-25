import pytest
from csvcolstat.api import app
from csvcolstat.core import column_stats
from fastapi.testclient import TestClient

client = TestClient(app)

SAMPLE_CSV = "item,price,category\napple,1.5,fruit\nbanana,0.75,fruit\ncarrot,,veg\npear,2.25,fruit\n"


def test_numeric_and_string_columns() -> None:
    num = column_stats(SAMPLE_CSV, "price")
    assert num["numeric"] is True
    assert num["non_null"] == 3
    assert num["nulls"] == 1
    assert num["unique"] == 3
    assert num["sum"] == 4.5
    assert num["mean"] == 1.5
    assert num["median"] == 1.5
    assert num["min"] == 0.75
    assert num["max"] == 2.25

    cat = column_stats(SAMPLE_CSV, "category")
    assert cat["numeric"] is False
    assert cat["top_values"][0] == {"value": "fruit", "count": 3}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="not be empty"):
        column_stats("   ", "price")
    with pytest.raises(ValueError, match="not found"):
        column_stats(SAMPLE_CSV, "missing")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "CSV Column Stats" in index_res.text

    ok_res = client.post("/stats", json={"csv_text": SAMPLE_CSV, "column": "price"})
    assert ok_res.status_code == 200
    assert ok_res.json()["mean"] == 1.5

    bad_res = client.post("/stats", json={"csv_text": SAMPLE_CSV, "column": "nope"})
    assert bad_res.status_code == 400
