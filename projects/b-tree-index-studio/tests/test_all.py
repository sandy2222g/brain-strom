"""Tests for B+ Tree Index Studio."""

from __future__ import annotations

from fastapi.testclient import TestClient

from b_tree_index_studio.api import app
from b_tree_index_studio.core import init_tree, run_op

client = TestClient(app)


def test_leaf_split_and_range_query() -> None:
    state = init_tree(order=3)
    events: list[str] = []
    for k in [10, 20, 30, 40, 50]:
        res = run_op(state, "insert", key=k)
        state = res["state"]
        events.extend(res["events"])
    assert any("split_leaf" in e for e in events)

    rq = run_op(state, "range_query", key=15, high_key=45)
    assert rq["range_result"] == [20, 30, 40]


def test_delete_triggers_borrow_or_merge() -> None:
    state = init_tree(order=3)
    for k in [10, 20, 30, 40, 50]:
        state = run_op(state, "insert", key=k)["state"]

    events: list[str] = []
    for k in [10, 20, 30]:
        res = run_op(state, "delete", key=k)
        state = res["state"]
        events.extend(res["events"])
    assert any("borrow" in e or "merge" in e for e in events)
    assert run_op(state, "search", key=40)["found"] is True
    assert run_op(state, "search", key=10)["found"] is False


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    assert "sequential_splits" in client.get("/api/presets").json()["presets"]
    state = client.post("/api/init", json={"order": 3}).json()["state"]
    r = client.post("/api/op", json={"state": state, "op": "insert", "key": 42})
    assert r.status_code == 200
    assert r.json()["leaf_chain"] == [[42]]
