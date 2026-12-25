from __future__ import annotations

import json

import pytest
from fastapi.testclient import TestClient

from csv2jsonl.api import app
from csv2jsonl.core import csv_to_jsonl

client = TestClient(app)


def test_valid_csv() -> None:
    res = csv_to_jsonl("id,name\n1,Alice\n2,Bob\n")
    assert res["rows"] == 2
    assert res["columns"] == ["id", "name"]
    lines = res["jsonl"].splitlines()
    assert json.loads(lines[0]) == {"id": "1", "name": "Alice"}
    assert json.loads(lines[1]) == {"id": "2", "name": "Bob"}


def test_single_row() -> None:
    res = csv_to_jsonl("k,v\na,b\n")
    assert res["rows"] == 1
    assert json.loads(res["jsonl"].strip()) == {"k": "a", "v": "b"}


def test_empty_csv_raises_value_error() -> None:
    with pytest.raises(ValueError):
        csv_to_jsonl("")
    with pytest.raises(ValueError):
        csv_to_jsonl("   \n  ")


def test_api_health_index_and_convert() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV to JSON Lines" in idx.text

    ok = client.post("/convert", json={"csv_text": "a,b\n1,2\n"})
    assert ok.status_code == 200
    assert ok.json()["rows"] == 1

    bad = client.post("/convert", json={"csv_text": ""})
    assert bad.status_code == 400
