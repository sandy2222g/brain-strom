from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from mdtblalign.api import app
from mdtblalign.core import align_markdown_table

client = TestClient(app)


def test_align_preserves_markers_and_pads_cells() -> None:
    md = (
        "| A | Role | N |\n"
        "|:---|:---:|---:|\n"
        "| Alice | Admin | 98 |\n"
        "| Bob | |\n"
    )
    res = align_markdown_table(md)
    assert res["rows"] == 2
    assert res["cols"] == 3
    lines = res["markdown"].splitlines()
    assert lines[0] == "| A     | Role  | N   |"
    assert lines[1] == "| :---- | :---: | --: |" or lines[1].startswith("| :")
    assert lines[2] == "| Alice | Admin | 98  |"
    assert lines[3] == "| Bob   |       |     |"


@pytest.mark.parametrize(
    "bad",
    [
        "",
        "single line | a | b",
        "| a | b |\n| x | y |\n",
    ],
)
def test_invalid_or_empty_raises_value_error(bad: str) -> None:
    with pytest.raises(ValueError):
        align_markdown_table(bad)


def test_api_health_index_and_align() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Markdown Table Align" in idx.text

    ok = client.post("/align", json={"markdown_text": "| a | b |\n| --- | --- |\n| 1 | 2 |"})
    assert ok.status_code == 200
    assert ok.json()["cols"] == 2

    bad = client.post("/align", json={"markdown_text": ""})
    assert bad.status_code == 400
