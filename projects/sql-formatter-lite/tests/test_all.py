import pytest
from fastapi.testclient import TestClient
from sqlfmtlite.api import app
from sqlfmtlite.core import format_sql

client = TestClient(app)


def test_format_sql_clauses_and_literal_preservation():
    raw = "select id, name from users where note = 'select from' order by id limit 5;"
    res = format_sql(raw, uppercase_keywords=True)
    assert res["statement_count"] == 1
    assert "'select from'" in res["formatted"]
    assert res["formatted"].startswith("SELECT id, name\nFROM users\nWHERE note = 'select from'")
    assert "\nORDER BY id\nLIMIT 5;" in res["formatted"]


def test_format_sql_empty_raises():
    with pytest.raises(ValueError):
        format_sql("   \n ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/format", json={"sql": "select 1 from dual"})
    assert ok.status_code == 200
    assert "FROM dual" in ok.json()["formatted"]

    assert client.post("/format", json={"sql": ""}).status_code == 400
