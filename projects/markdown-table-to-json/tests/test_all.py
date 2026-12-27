import pytest
from fastapi.testclient import TestClient
from mdtbljson.api import app
from mdtbljson.core import parse_markdown_table

client = TestClient(app)


def test_parse_valid_gfm_table_and_no_outer_pipes():
    md = "| Name | Age |\n| :--- | ---: |\n| Ada | 36 |\n| Grace | 85 |\n"
    res = parse_markdown_table(md)
    assert res["headers"] == ["Name", "Age"]
    assert res["row_count"] == 2
    assert res["rows"][0] == {"Name": "Ada", "Age": "36"}

    plain = parse_markdown_table("a | b\n--- | ---\n1 | 2")
    assert plain["rows"] == [{"a": "1", "b": "2"}]


def test_invalid_table_raises():
    with pytest.raises(ValueError):
        parse_markdown_table("only one line")
    with pytest.raises(ValueError):
        parse_markdown_table("| a | b |\n| not | sep |")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"markdown_text": "| k | v |\n| --- | --- |\n| x | 1 |"})
    assert ok.status_code == 200
    assert ok.json()["row_count"] == 1

    assert client.post("/parse", json={"markdown_text": "bad"}).status_code == 400
