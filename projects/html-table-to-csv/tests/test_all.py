import pytest
from fastapi.testclient import TestClient
from htmltblcsv.api import app
from htmltblcsv.core import extract_tables

client = TestClient(app)


def test_extract_single_and_multiple_tables():
    html = (
        "<table><tr><th>Name</th><th>Age</th></tr>"
        "<tr><td>Ada</td><td>36</td></tr></table>"
        "<table><tr><td>X</td><td>Y</td></tr></table>"
    )
    res = extract_tables(html)
    assert res["table_count"] == 2
    assert res["tables"][0]["rows"] == 2
    assert res["tables"][0]["cols"] == 2
    assert res["tables"][0]["csv"] == "Name,Age\nAda,36"
    assert res["tables"][1]["csv"] == "X,Y"


def test_no_table_and_empty_input():
    assert extract_tables("<p>No tables</p>")["table_count"] == 0
    with pytest.raises(ValueError):
        extract_tables("   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/extract", json={"html_text": "<table><tr><td>1</td><td>2</td></tr></table>"})
    assert ok.status_code == 200
    assert ok.json()["tables"][0]["csv"] == "1,2"

    assert client.post("/extract", json={"html_text": ""}).status_code == 400
