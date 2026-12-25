import pytest
from csvdedup.api import app
from csvdedup.core import deduplicate_csv
from fastapi.testclient import TestClient

client = TestClient(app)


def test_dedup_full_and_key_columns():
    raw = "email,name\na@b.com,Ada\nA@B.COM,Ada2\nc@d.com,Grace\na@b.com,Ada\n"
    full = deduplicate_csv(raw)
    assert full["original_rows"] == 4
    assert full["unique_rows"] == 3
    assert full["removed_rows"] == 1

    by_key = deduplicate_csv(raw, key_columns=["email"], ignore_case=True)
    assert by_key["unique_rows"] == 2
    assert by_key["removed_rows"] == 2


def test_invalid_inputs():
    with pytest.raises(ValueError):
        deduplicate_csv("   ")
    with pytest.raises(ValueError):
        deduplicate_csv("a,b\n1,2", key_columns=["missing"])


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/dedup", json={"csv_text": "x\n1\n1\n2"})
    assert ok.status_code == 200
    assert ok.json()["unique_rows"] == 2

    assert client.post("/dedup", json={"csv_text": ""}).status_code == 400
