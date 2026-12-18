"""Tests for Git DAG Playground."""

from __future__ import annotations

from fastapi.testclient import TestClient

from git_dag_playground.api import app
from git_dag_playground.core import exec_command, init_repo

client = TestClient(app)


def test_fast_forward_merge() -> None:
    state = init_repo("feature_merge")
    res = exec_command(state, "merge feature")
    assert "Fast-forward" in res["log"]
    assert res["state"]["branches"]["main"] == res["state"]["branches"]["feature"]


def test_three_way_merge_disjoint_files() -> None:
    state = init_repo("rebase_linear")
    # topic has topic.txt, main has main.txt
    state = exec_command(state, "checkout main")["state"]
    res = exec_command(state, "merge topic")
    assert res["conflicts"] == {}
    assert "main.txt" in res["state"]["working_tree"]
    assert "topic.txt" in res["state"]["working_tree"]


def test_three_way_conflict_markers() -> None:
    state = init_repo("three_way_conflict")
    res = exec_command(state, "merge dev")
    assert "app.py" in res["conflicts"]
    assert "<<<<<<<" in res["state"]["working_tree"]["app.py"]


def test_rebase_replays_commits_with_new_hashes() -> None:
    state = init_repo("rebase_linear")
    old_topic = state["branches"]["topic"]
    res = exec_command(state, "rebase main")
    new_topic = res["state"]["branches"]["topic"]
    assert new_topic != old_topic
    assert res["state"]["commits"][new_topic]["parents"] == [res["state"]["branches"]["main"]]


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "feature_merge" in presets
    init_res = client.post("/api/init", json={"preset": "feature_merge"})
    assert init_res.status_code == 200
    state = init_res.json()["state"]
    exec_res = client.post("/api/exec", json={"state": state, "command": "merge feature"})
    assert exec_res.status_code == 200
