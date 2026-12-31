from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvmerge.api import app
from csvmerge.core import merge_columns

client = TestClient(app)


def test_merge_keep_and_drop_originals() -> None:
    src = "first,last,role\nAlice,Smith,admin\n"
    kept = merge_columns(src, ["first", "last"], "full_name", separator=" ", drop_originals=False)
    assert kept == {
        "csv": "first,last,role,full_name\nAlice,Smith,admin,Alice Smith\n",
        "rows": 1,
        "columns": ["first", "last", "role", "full_name"],
    }

    dropped = merge_columns(src, ["first", "last"], "full_name", separator="-", drop_originals=True)
    assert dropped == {
        "csv": "role,full_name\nadmin,Alice-Smith\n",
        "rows": 1,
        "columns": ["role", "full_name"],
    }


def test_invalid_inputs_raise_value_error() -> None:
    with pytest.raises(ValueError):
        merge_columns("", ["a"], "b")
    with pytest.raises(ValueError):
        merge_columns("a,b\n1,2\n", [], "c")
    with pytest.raises(ValueError):
        merge_columns("a,b\n1,2\n", ["missing"], "c")
    with pytest.raises(ValueError):
        merge_columns("a,b\n1,2\n", ["a"], "   ")


def test_api_health_index_and_merge() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Column Merge" in idx.text

    ok = client.post(
        "/merge",
        json={
            "csv_text": "a,b\n1,2\n",
            "columns": ["a", "b"],
            "new_column": "ab",
            "separator": ":",
        },
    )
    assert ok.status_code == 200
    assert ok.json()["csv"] == "a,b,ab\n1,2,1:2\n"

    bad = client.post("/merge", json={"csv_text": "", "columns": ["a"], "new_column": "ab"})
    assert bad.status_code == 400
