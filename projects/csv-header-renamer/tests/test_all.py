from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvrename.api import app
from csvrename.core import rename_headers

client = TestClient(app)


def test_rename_subset_and_preserve_unmapped() -> None:
    res = rename_headers("a,b,c\n1,2,3\n", {"a": "alpha", "c": "gamma"})
    assert res == {
        "csv": "alpha,b,gamma\n1,2,3\n",
        "old_headers": ["a", "b", "c"],
        "new_headers": ["alpha", "b", "gamma"],
        "renamed_count": 2,
    }


def test_duplicate_target_header_raises_value_error() -> None:
    with pytest.raises(ValueError):
        rename_headers("a,b\n1,2\n", {"a": "b"})


def test_empty_csv_raises_value_error() -> None:
    with pytest.raises(ValueError):
        rename_headers("", {"a": "b"})


def test_api_health_index_and_rename() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Header Renamer" in idx.text

    ok = client.post("/rename", json={"csv_text": "x,y\n1,2\n", "mapping": {"x": "id"}})
    assert ok.status_code == 200
    assert ok.json()["csv"] == "id,y\n1,2\n"

    bad = client.post("/rename", json={"csv_text": "x,y\n1,2\n", "mapping": {"x": "y"}})
    assert bad.status_code == 400
