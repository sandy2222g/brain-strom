from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from jsonl2csv.api import app
from jsonl2csv.core import convert_jsonl_to_csv

client = TestClient(app)


def test_uniform_records() -> None:
    raw = '{"a": 1, "b": "x"}\n{"a": 2, "b": "y"}\n'
    res = convert_jsonl_to_csv(raw)
    assert res["rows"] == 2
    assert res["columns"] == ["a", "b"]
    assert res["csv"] == "a,b\n1,x\n2,y\n"


def test_heterogeneous_records_and_blank_lines() -> None:
    raw = '\n{"id": 1, "name": "Alice"}\n   \n{"id": 2, "role": "dev", "name": "Bob"}\n'
    res = convert_jsonl_to_csv(raw)
    assert res["rows"] == 2
    assert res["columns"] == ["id", "name", "role"]
    assert res["csv"] == "id,name,role\n1,Alice,\n2,Bob,dev\n"


@pytest.mark.parametrize(
    "bad",
    [
        "",
        "   \n\n  ",
        "{not json}",
        "[1, 2, 3]",
        '"just a string"',
        "42",
    ],
)
def test_invalid_inputs_raise_value_error(bad: str) -> None:
    with pytest.raises(ValueError):
        convert_jsonl_to_csv(bad)


def test_api_health_and_index() -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "JSON Lines to CSV" in idx.text


def test_api_convert_ok_and_400() -> None:
    res = client.post("/convert", json={"raw_text": '{"k": "v"}\n'})
    assert res.status_code == 200
    assert res.json() == {"csv": "k\nv\n", "rows": 1, "columns": ["k"]}

    bad = client.post("/convert", json={"raw_text": "[1, 2]"})
    assert bad.status_code == 400
