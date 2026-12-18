"""Tests for Raft Consensus Simulator."""

from __future__ import annotations

from fastapi.testclient import TestClient

from raft_consensus_sim.api import app
from raft_consensus_sim.core import (
    init_cluster,
    inject_fault,
    submit_command,
    tick_cluster,
)

client = TestClient(app)


def _elect_leader(state: dict, max_ticks: int = 30) -> tuple[dict, int]:
    for _ in range(max_ticks):
        state = tick_cluster(state, 1)["state"]
        leaders = [n["id"] for n in state["nodes"] if n["role"] == "leader" and not n["crashed"]]
        if leaders:
            return state, leaders[0]
    raise AssertionError("No leader elected")


def test_deterministic_election_and_heartbeat_stability() -> None:
    s1 = init_cluster(node_count=5, seed=42)
    s1, leader1 = _elect_leader(s1)

    s2 = init_cluster(node_count=5, seed=42)
    s2, leader2 = _elect_leader(s2)

    assert leader1 == leader2
    term_before = s1["nodes"][leader1]["current_term"]

    # Heartbeats keep leader stable
    s1 = tick_cluster(s1, 10)["state"]
    leaders = [n["id"] for n in s1["nodes"] if n["role"] == "leader" and not n["crashed"]]
    assert leaders == [leader1]
    assert s1["nodes"][leader1]["current_term"] == term_before


def test_leader_crash_triggers_reelection() -> None:
    state = init_cluster(node_count=5, seed=42)
    state, leader = _elect_leader(state)
    old_term = state["nodes"][leader]["current_term"]

    state = inject_fault(state, "crash", leader)["state"]
    state, new_leader = _elect_leader(state, max_ticks=40)
    assert new_leader != leader
    assert state["nodes"][new_leader]["current_term"] > old_term


def test_command_replication_and_commit() -> None:
    state = init_cluster(node_count=5, seed=42)
    state, leader = _elect_leader(state)

    state = submit_command(state, "SET x=10")["state"]
    state = tick_cluster(state, 10)["state"]

    assert state["nodes"][leader]["commit_index"] == 1
    committed_nodes = [n for n in state["nodes"] if n["commit_index"] >= 1]
    assert len(committed_nodes) >= 3


def test_partitioned_minority_cannot_commit_and_healed_catches_up() -> None:
    state = init_cluster(node_count=3, seed=7)
    state, leader = _elect_leader(state)

    # Crash one follower -> majority (2 of 3) can commit, crashed node cannot
    follower = next(n["id"] for n in state["nodes"] if n["id"] != leader)
    state = inject_fault(state, "crash", follower)["state"]

    state = submit_command(state, "SET majority=1")["state"]
    state = tick_cluster(state, 5)["state"]
    assert state["nodes"][leader]["commit_index"] == 1
    assert state["nodes"][follower]["commit_index"] == 0
    assert state["nodes"][follower]["log"] == []

    # Recover follower -> catches up its log and commit_index
    state = inject_fault(state, "recover", follower)["state"]
    state = tick_cluster(state, 10)["state"]
    assert state["nodes"][follower]["commit_index"] == 1
    assert state["nodes"][follower]["log"][0]["command"] == "SET majority=1"


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    init_res = client.post("/api/cluster/init", json={"node_count": 3, "seed": 11})
    assert init_res.status_code == 200
    state = init_res.json()["state"]

    tick_res = client.post("/api/cluster/tick", json={"state": state, "ticks": 15})
    assert tick_res.status_code == 200
    state = tick_res.json()["state"]

    # Ensure a leader exists, then submit command
    leaders = [n for n in state["nodes"] if n["role"] == "leader"]
    if leaders:
        cmd_res = client.post("/api/cluster/command", json={"state": state, "command": "PING"})
        assert cmd_res.status_code == 200
        state = cmd_res.json()["state"]

    fault_res = client.post("/api/cluster/fault", json={"state": state, "action": "crash", "target": 0})
    assert fault_res.status_code == 200
    assert fault_res.json()["state"]["nodes"][0]["crashed"] is True
