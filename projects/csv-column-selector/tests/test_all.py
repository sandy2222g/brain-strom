import pytest
from csvselect.api import app
from csvselect.core import select_columns
from fastapi.testclient import TestClient

client = TestClient(app)


def test_select_and_reorder_columns():
    raw = "id,name,role\n1,Ada,Engineer\n2,Grace,Admiral\n"
    res = select_columns(raw, ["role", "name"])
    assert res["rows"] == 2
    assert res["selected_columns"] == ["role", "name"]
    assert res["available_columns"] == ["id", "name", "role"]
    assert res["csv"] == "role,name\nEngineer,Ada\nAdmiral,Grace"


def test_invalid_inputs():
    with pytest.raises(ValueError):
        select_columns("   ", ["a"])
    with pytest.raises(ValueError):
        select_columns("a,b\n1,2", [])
    with pytest.raises(ValueError):
        select_columns("a,b\n1,2", ["missing"])


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/select", json={"csv_text": "a,b\n1,2", "columns": ["b"]})
    assert ok.status_code == 200
    assert ok.json()["csv"] == "b\n2"

    assert client.post("/select", json={"csv_text": "a,b\n1,2", "columns": ["z"]}).status_code == 400
