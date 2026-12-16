"""Discrete-tick Raft consensus cluster simulator."""

from __future__ import annotations

import copy
import random
from typing import Any


def _make_election_timeout(rng: random.Random) -> int:
    return rng.randint(5, 10)


def init_cluster(node_count: int = 5, seed: int = 42) -> dict[str, Any]:
    """Initialize a Raft cluster with 3, 5, or 7 nodes."""
    if node_count not in (3, 5, 7):
        raise ValueError("node_count must be 3, 5, or 7")

    rng = random.Random(seed)
    nodes: list[dict[str, Any]] = []
    for i in range(node_count):
        nodes.append(
            {
                "id": i,
                "role": "follower",
                "current_term": 0,
                "voted_for": None,
                "votes_received": [],
                "log": [],
                "commit_index": 0,
                "last_applied": 0,
                "election_timer": _make_election_timeout(rng),
                "heartbeat_timer": 0,
                "next_index": {},
                "match_index": {},
                "crashed": False,
            }
        )

    return {
        "node_count": node_count,
        "seed": seed,
        "tick": 0,
        "nodes": nodes,
        "rpcs": [],
        "blocked_links": [],
        "events": [f"Cluster initialized with {node_count} nodes (seed={seed})"],
    }


def _is_blocked(blocked_links: list[list[int]], src: int, dst: int) -> bool:
    return [src, dst] in blocked_links or [dst, src] in blocked_links


def _last_log_info(node: dict[str, Any]) -> tuple[int, int]:
    if not node["log"]:
        return 0, 0
    last = node["log"][-1]
    return int(last["index"]), int(last["term"])


def _step_one_tick(state: dict[str, Any]) -> list[str]:
    state["tick"] += 1
    tick = state["tick"]
    rng = random.Random(state["seed"] + tick * 9973)
    nodes = state["nodes"]
    n = len(nodes)
    majority = n // 2 + 1
    blocked = state["blocked_links"]
    new_events: list[str] = []

    # 1. Deliver in-flight RPCs
    incoming_rpcs = list(state["rpcs"])
    next_rpcs: list[dict[str, Any]] = []

    for rpc in incoming_rpcs:
        src = rpc["src"]
        dst = rpc["dst"]
        target = nodes[dst]
        if target["crashed"] or _is_blocked(blocked, src, dst):
            continue

        rtype = rpc["type"]
        term = rpc["term"]

        if term > target["current_term"]:
            target["current_term"] = term
            target["role"] = "follower"
            target["voted_for"] = None
            target["votes_received"] = []

        if rtype == "RequestVote":
            last_idx, last_term = _last_log_info(target)
            cand_last_idx = rpc["last_log_index"]
            cand_last_term = rpc["last_log_term"]
            log_ok = (cand_last_term > last_term) or (cand_last_term == last_term and cand_last_idx >= last_idx)
            can_vote = (
                term >= target["current_term"]
                and (target["voted_for"] is None or target["voted_for"] == src)
                and log_ok
            )
            if can_vote:
                target["voted_for"] = src
                target["election_timer"] = _make_election_timeout(rng)
                granted = True
            else:
                granted = False

            next_rpcs.append(
                {
                    "type": "RequestVoteResp",
                    "src": dst,
                    "dst": src,
                    "term": target["current_term"],
                    "vote_granted": granted,
                }
            )

        elif rtype == "RequestVoteResp":
            if target["role"] == "candidate" and term == target["current_term"] and rpc["vote_granted"]:
                if src not in target["votes_received"]:
                    target["votes_received"].append(src)
                if len(target["votes_received"]) >= majority:
                    target["role"] = "leader"
                    target["heartbeat_timer"] = 0
                    last_idx, _ = _last_log_info(target)
                    target["next_index"] = {str(i): last_idx + 1 for i in range(n) if i != dst}
                    target["match_index"] = {str(i): 0 for i in range(n) if i != dst}
                    new_events.append(f"t={tick}: Node {dst} elected LEADER for term {target['current_term']}")

        elif rtype == "AppendEntries":
            if term < target["current_term"]:
                next_rpcs.append(
                    {
                        "type": "AppendEntriesResp",
                        "src": dst,
                        "dst": src,
                        "term": target["current_term"],
                        "success": False,
                        "match_index": 0,
                    }
                )
                continue

            target["role"] = "follower"
            target["election_timer"] = _make_election_timeout(rng)
            prev_idx = rpc["prev_log_index"]
            prev_term = rpc["prev_log_term"]

            if prev_idx > 0 and (
                prev_idx > len(target["log"]) or target["log"][prev_idx - 1]["term"] != prev_term
            ):
                    next_rpcs.append(
                        {
                            "type": "AppendEntriesResp",
                            "src": dst,
                            "dst": src,
                            "term": target["current_term"],
                            "success": False,
                            "match_index": len(target["log"]),
                        }
                    )
                    continue

            entries = rpc["entries"]
            idx = prev_idx
            for entry in entries:
                idx += 1
                if idx <= len(target["log"]):
                    if target["log"][idx - 1]["term"] != entry["term"]:
                        target["log"] = target["log"][: idx - 1]
                        target["log"].append(entry)
                else:
                    target["log"].append(entry)

            leader_commit = rpc["leader_commit"]
            if leader_commit > target["commit_index"]:
                target["commit_index"] = min(leader_commit, len(target["log"]))
                target["last_applied"] = target["commit_index"]

            next_rpcs.append(
                {
                    "type": "AppendEntriesResp",
                    "src": dst,
                    "dst": src,
                    "term": target["current_term"],
                    "success": True,
                    "match_index": len(target["log"]),
                }
            )

        elif rtype == "AppendEntriesResp":
            if target["role"] != "leader" or term != target["current_term"]:
                continue
            s_key = str(src)
            if rpc["success"]:
                m_idx = rpc["match_index"]
                target["match_index"][s_key] = max(target["match_index"].get(s_key, 0), m_idx)
                target["next_index"][s_key] = m_idx + 1

                # Advance commit_index if majority has replicated an entry from current_term
                for cand_idx in range(len(target["log"]), target["commit_index"], -1):
                    if target["log"][cand_idx - 1]["term"] == target["current_term"]:
                        replicated = 1 + sum(
                            1 for k, v in target["match_index"].items() if v >= cand_idx
                        )
                        if replicated >= majority:
                            target["commit_index"] = cand_idx
                            target["last_applied"] = cand_idx
                            new_events.append(f"t={tick}: Leader {dst} committed index {cand_idx}")
                            break
            else:
                cur_next = target["next_index"].get(s_key, 1)
                target["next_index"][s_key] = max(1, cur_next - 1)

    # 2. Advance timers and emit new RPCs
    for node in nodes:
        if node["crashed"]:
            continue
        nid = node["id"]
        if node["role"] == "leader":
            if node["heartbeat_timer"] <= 0:
                node["heartbeat_timer"] = 2
                for peer in range(n):
                    if peer == nid:
                        continue
                    next_idx = node["next_index"].get(str(peer), len(node["log"]) + 1)
                    prev_idx = next_idx - 1
                    prev_term = node["log"][prev_idx - 1]["term"] if prev_idx > 0 and prev_idx <= len(node["log"]) else 0
                    entries = node["log"][prev_idx:]
                    next_rpcs.append(
                        {
                            "type": "AppendEntries",
                            "src": nid,
                            "dst": peer,
                            "term": node["current_term"],
                            "prev_log_index": prev_idx,
                            "prev_log_term": prev_term,
                            "entries": copy.deepcopy(entries),
                            "leader_commit": node["commit_index"],
                        }
                    )
            else:
                node["heartbeat_timer"] -= 1
        else:
            node["election_timer"] -= 1
            if node["election_timer"] <= 0:
                node["current_term"] += 1
                node["role"] = "candidate"
                node["voted_for"] = nid
                node["votes_received"] = [nid]
                node["election_timer"] = _make_election_timeout(rng)
                last_idx, last_term = _last_log_info(node)
                new_events.append(f"t={tick}: Node {nid} started election for term {node['current_term']}")
                for peer in range(n):
                    if peer == nid:
                        continue
                    next_rpcs.append(
                        {
                            "type": "RequestVote",
                            "src": nid,
                            "dst": peer,
                            "term": node["current_term"],
                            "last_log_index": last_idx,
                            "last_log_term": last_term,
                        }
                    )

    state["rpcs"] = next_rpcs
    state["events"].extend(new_events)
    if len(state["events"]) > 100:
        state["events"] = state["events"][-100:]
    return new_events


def tick_cluster(state: dict[str, Any], ticks: int = 1) -> dict[str, Any]:
    """Advance the cluster simulation by `ticks` discrete steps."""
    new_state = copy.deepcopy(state)
    emitted: list[str] = []
    for _ in range(max(1, ticks)):
        emitted.extend(_step_one_tick(new_state))
    return {"state": new_state, "emitted_events": emitted}


def submit_command(state: dict[str, Any], command: str) -> dict[str, Any]:
    """Append a client command to the current leader's log."""
    new_state = copy.deepcopy(state)
    leaders = [n for n in new_state["nodes"] if n["role"] == "leader" and not n["crashed"]]
    if not leaders:
        raise ValueError("No active leader available to accept command")
    leader = leaders[0]
    entry = {
        "term": leader["current_term"],
        "index": len(leader["log"]) + 1,
        "command": command,
    }
    leader["log"].append(entry)
    msg = f"t={new_state['tick']}: Client appended {command!r} at index {entry['index']} on Leader {leader['id']}"
    new_state["events"].append(msg)
    return {"state": new_state, "entry": entry}


def inject_fault(state: dict[str, Any], action: str, target: int) -> dict[str, Any]:
    """Inject or heal a node crash or network partition."""
    new_state = copy.deepcopy(state)
    nodes = new_state["nodes"]
    n = len(nodes)
    if target < 0 or target >= n:
        raise ValueError(f"Invalid target node {target}")

    if action == "crash":
        nodes[target]["crashed"] = True
        new_state["events"].append(f"t={new_state['tick']}: Node {target} CRASHED")
    elif action == "recover":
        nodes[target]["crashed"] = False
        nodes[target]["role"] = "follower"
        new_state["events"].append(f"t={new_state['tick']}: Node {target} RECOVERED")
    elif action == "partition":
        for peer in range(n):
            if peer != target and not _is_blocked(new_state["blocked_links"], target, peer):
                new_state["blocked_links"].append([target, peer])
        new_state["events"].append(f"t={new_state['tick']}: Node {target} PARTITIONED from cluster")
    elif action == "heal":
        new_state["blocked_links"] = [
            link for link in new_state["blocked_links"] if target not in link
        ]
        new_state["events"].append(f"t={new_state['tick']}: Node {target} HEALED")
    else:
        raise ValueError(f"Unknown fault action {action!r}")

    return {"state": new_state}
