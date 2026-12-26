from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvquote.api import app
from csvquote.core import requote_csv

client = TestClient(app)


def test_requote_modes() -> None:
    src = 'a,1,"b,c"\n'
    assert requote_csv(src, mode="minimal") == {
        "csv": 'a,1,"b,c"\n',
        "rows": 1,
        "mode": "minimal",
    }
    assert requote_csv(src, mode="all") == {
        "csv": '"a","1","b,c"\n',
        "rows": 1,
        "mode": "all",
    }
    assert requote_csv(src, mode="nonnumeric") == {
        "csv": '"a",1,"b,c"\n',
        "rows": 1,
        "mode": "nonnumeric",
    }


def test_invalid_inputs_raise_value_error() -> None:
    with pytest.raises(ValueError):
        requote_csv("", mode="minimal")
    with pytest.raises(ValueError):
        requote_csv("a,b\n", mode="invalid")


def test_api_health_index_and_requote() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Quote Fixer" in idx.text

    ok = client.post("/requote", json={"csv_text": "a,1\n", "mode": "all"})
    assert ok.status_code == 200
    assert ok.json()["csv"] == '"a","1"\n'

    bad = client.post("/requote", json={"csv_text": "a,1\n", "mode": "bad"})
    assert bad.status_code == 400
