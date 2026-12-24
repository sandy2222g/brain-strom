import pytest
from fastapi.testclient import TestClient
from mdtable.api import app
from mdtable.core import format_table, parse_rows

client = TestClient(app)


def test_parse_rows_csv_tsv_pipe():
    assert parse_rows("a, b\n1, 2") == [["a", "b"], ["1", "2"]]
    assert parse_rows("a\tb\n1\t2") == [["a", "b"], ["1", "2"]]
    assert parse_rows("| a | b |\n| 1 | 2 |") == [["a", "b"], ["1", "2"]]


def test_parse_rows_empty_raises():
    with pytest.raises(ValueError):
        parse_rows("   \n  ")


def test_format_table_csv_and_ragged():
    md = format_table("name,role\nAda,Engineer\nBob")
    lines = md.splitlines()
    assert lines[0] == "| name | role     |"
    assert lines[1] == "| ---- | -------- |"
    assert lines[2] == "| Ada  | Engineer |"
    assert lines[3] == "| Bob  |          |"


def test_format_table_alignments():
    center = format_table("a,b\n1,2", align="center").splitlines()[1]
    right = format_table("a,b\n1,2", align="right").splitlines()[1]
    assert center == "| :-: | :-: |"
    assert right == "| --: | --: |"


def test_format_table_invalid_align_raises():
    with pytest.raises(ValueError):
        format_table("a,b\n1,2", align="justify")


def test_api_health_and_index():
    assert client.get("/health").json() == {"status": "ok"}
    res = client.get("/")
    assert res.status_code == 200
    assert "Markdown Table Formatter" in res.text


def test_api_format_ok_and_error():
    ok = client.post("/format", json={"raw_text": "k,v\nfoo,bar", "align": "left"})
    assert ok.status_code == 200
    body = ok.json()
    assert body["rows"] == 2
    assert body["cols"] == 2
    assert "| foo | bar |" in body["markdown"]

    bad = client.post("/format", json={"raw_text": "", "align": "left"})
    assert bad.status_code == 400
