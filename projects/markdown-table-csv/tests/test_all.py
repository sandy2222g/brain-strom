from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from mdtblcsv.api import app
from mdtblcsv.core import md_table_to_csv

client = TestClient(app)


def test_valid_gfm_table() -> None:
    md = (
        "| Name | Score |\n"
        "| :--- | ---: |\n"
        "| Alice | 98 |\n"
        "| Bob | 91 |\n"
    )
    res = md_table_to_csv(md)
    assert res == {
        "csv": "Name,Score\nAlice,98\nBob,91\n",
        "rows": 2,
        "cols": 2,
    }


def test_optional_outer_pipes_and_alignment() -> None:
    md = (
        "a | b | c\n"
        "--- | :---: | ---:\n"
        "1 | 2 | 3\n"
    )
    res = md_table_to_csv(md)
    assert res == {
        "csv": "a,b,c\n1,2,3\n",
        "rows": 1,
        "cols": 3,
    }


@pytest.mark.parametrize(
    "bad",
    [
        "",
        "   ",
        "only one line | a | b",
        "| a | b |\n| not | sep |\n| 1 | 2 |",
    ],
)
def test_invalid_or_empty_raises_value_error(bad: str) -> None:
    with pytest.raises(ValueError):
        md_table_to_csv(bad)


def test_api_health_index_and_convert() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Markdown Table to CSV" in idx.text

    ok = client.post("/convert", json={"markdown_text": "| a | b |\n| --- | --- |\n| 1 | 2 |"})
    assert ok.status_code == 200
    assert ok.json()["csv"] == "a,b\n1,2\n"

    bad = client.post("/convert", json={"markdown_text": ""})
    assert bad.status_code == 400
