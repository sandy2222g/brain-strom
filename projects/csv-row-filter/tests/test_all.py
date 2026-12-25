import pytest
from csvfilter.api import app
from csvfilter.core import filter_csv
from fastapi.testclient import TestClient

client = TestClient(app)

SAMPLE_CSV = "name,category,price\napple,fruit,1.5\nbanana,fruit,0.75\ncarrot,veg,1.1\napricot,fruit,2.5\n"


def test_filter_csv_ops() -> None:
    eq = filter_csv(SAMPLE_CSV, "category", "equals", "veg")
    assert eq["matched_rows"] == 1
    assert "carrot,veg,1.1" in eq["csv"]

    cont = filter_csv(SAMPLE_CSV, "name", "contains", "AN")
    assert cont["matched_rows"] == 1

    sw = filter_csv(SAMPLE_CSV, "name", "startswith", "ap")
    assert sw["matched_rows"] == 2

    gt = filter_csv(SAMPLE_CSV, "price", "gt", "1.2")
    assert gt["matched_rows"] == 2
    assert gt["total_rows"] == 4

    lt = filter_csv(SAMPLE_CSV, "price", "lt", "1.2")
    assert lt["matched_rows"] == 2


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Invalid op"):
        filter_csv(SAMPLE_CSV, "price", "regex", "1")
    with pytest.raises(ValueError, match="not be empty"):
        filter_csv("  ", "price", "equals", "1")
    with pytest.raises(ValueError, match="not found"):
        filter_csv(SAMPLE_CSV, "missing", "equals", "1")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "CSV Row Filter" in index_res.text

    ok_res = client.post(
        "/filter",
        json={"csv_text": SAMPLE_CSV, "column": "price", "op": "gt", "value": "2.0"},
    )
    assert ok_res.status_code == 200
    assert ok_res.json()["matched_rows"] == 1

    bad_res = client.post(
        "/filter",
        json={"csv_text": SAMPLE_CSV, "column": "price", "op": "bad", "value": "2.0"},
    )
    assert bad_res.status_code == 400
