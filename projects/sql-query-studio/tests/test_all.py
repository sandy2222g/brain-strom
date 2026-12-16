import pytest
from fastapi.testclient import TestClient

from sqlstudio.api import app
from sqlstudio.core import SqlError, explain_query, inspect_schema, run_query

c = TestClient(app)


def test_run_query_and_readonly_guard() -> None:
    r = run_query("SELECT COUNT(*) AS n FROM orders")
    assert r["rows"] == [[4]]
    with pytest.raises(SqlError):
        run_query("DROP TABLE orders")


def test_explain_and_schema() -> None:
    plan = explain_query("SELECT * FROM orders WHERE customer_id = 1")
    assert plan and "detail" in plan[0]
    tables = inspect_schema()
    assert [t["table"] for t in tables] == ["customers", "orders", "products"]


def test_api_endpoints() -> None:
    assert c.get("/health").json() == {"status": "ok"}
    assert c.get("/").status_code == 200
    s = c.get("/schema").json()
    assert len(s["tables"]) == 3 and s["samples"]
    q = c.post("/query", json={"sql": "SELECT name FROM customers ORDER BY id"}).json()
    assert q["rows"][0] == ["Ada Lovelace"]
    assert c.post("/query", json={"sql": "DELETE FROM orders"}).status_code == 422
    assert c.post("/explain", json={"sql": "SELECT * FROM products"}).status_code == 200
