from __future__ import annotations

from fastapi.testclient import TestClient

from extmdtbl.api import app
from extmdtbl.core import extract_md_tables

client = TestClient(app)


def test_extract_multiple_tables() -> None:
    md = (
        "# Title\n\n"
        "| A | B |\n"
        "| --- | --- |\n"
        "| 1 | 2 |\n"
        "| 3 | 4 |\n\n"
        "Text\n\n"
        "x | y\n"
        ":--- | ---:\n"
        "a | b\n"
    )
    res = extract_md_tables(md)
    assert res["count"] == 2
    assert res["tables"][0]["rows"] == 2
    assert res["tables"][0]["cols"] == 2
    assert res["tables"][1]["rows"] == 1
    assert res["tables"][1]["cols"] == 2


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Markdown Tables" in idx.text

    ok = client.post("/extract", json={"text": "| a | b |\n| --- | --- |\n| 1 | 2 |"})
    assert ok.status_code == 200
    assert ok.json()["count"] == 1
