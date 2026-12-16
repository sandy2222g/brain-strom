"""In-memory Git DAG simulator with branching, 3-way merge, conflict markers, and rebase."""

from __future__ import annotations

import copy
import hashlib
import shlex
from typing import Any


def _make_hash(msg: str, parents: list[str], files: dict[str, str], seq: int) -> str:
    raw = f"{seq}:{msg}:{','.join(parents)}:{sorted(files.items())}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:7]


def init_repo(preset: str = "feature_merge") -> dict[str, Any]:
    """Initialize an in-memory Git repository for the given preset."""
    c0_files = {"README.md": "# Repo\n", "app.py": "print('v1')\n"}
    c0_hash = _make_hash("Initial commit", [], c0_files, 0)
    state: dict[str, Any] = {
        "seq": 1,
        "commits": {
            c0_hash: {
                "hash": c0_hash,
                "message": "Initial commit",
                "parents": [],
                "files": dict(c0_files),
            }
        },
        "branches": {"main": c0_hash},
        "HEAD": {"type": "branch", "ref": "main"},
        "working_tree": dict(c0_files),
        "conflicts": {},
        "reflog": [f"{c0_hash} HEAD@{{0}}: commit (initial): Initial commit"],
    }

    if preset == "feature_merge":
        state = exec_command(state, "branch feature")["state"]
        state = exec_command(state, "checkout feature")["state"]
        state = exec_command(state, "write feature.txt hello")["state"]
        state = exec_command(state, "commit add_feature")["state"]
        state = exec_command(state, "checkout main")["state"]
    elif preset == "rebase_linear":
        state = exec_command(state, "branch topic")["state"]
        state = exec_command(state, "write main.txt m1")["state"]
        state = exec_command(state, "commit main_work")["state"]
        state = exec_command(state, "checkout topic")["state"]
        state = exec_command(state, "write topic.txt t1")["state"]
        state = exec_command(state, "commit topic_work")["state"]
    elif preset == "three_way_conflict":
        state = exec_command(state, "branch dev")["state"]
        state = exec_command(state, "write app.py print('main_v2')")["state"]
        state = exec_command(state, "commit main_edit")["state"]
        state = exec_command(state, "checkout dev")["state"]
        state = exec_command(state, "write app.py print('dev_v2')")["state"]
        state = exec_command(state, "commit dev_edit")["state"]
        state = exec_command(state, "checkout main")["state"]

    return state


def _head_commit(state: dict[str, Any]) -> str:
    head = state["HEAD"]
    if head["type"] == "branch":
        return state["branches"][head["ref"]]
    return head["ref"]


def _ancestors(state: dict[str, Any], start: str) -> dict[str, int]:
    """BFS returning {commit_hash: distance}."""
    dist: dict[str, int] = {start: 0}
    queue = [start]
    while queue:
        cur = queue.pop(0)
        for p in state["commits"][cur]["parents"]:
            if p not in dist:
                dist[p] = dist[cur] + 1
                queue.append(p)
    return dist


def _find_lca(state: dict[str, Any], c1: str, c2: str) -> str | None:
    a1 = _ancestors(state, c1)
    a2 = _ancestors(state, c2)
    common = set(a1.keys()) & set(a2.keys())
    if not common:
        return None
    return min(common, key=lambda h: a1[h] + a2[h])


def _three_way_merge_files(
    base: dict[str, str],
    ours: dict[str, str],
    theirs: dict[str, str],
    ours_label: str,
    theirs_label: str,
) -> tuple[dict[str, str], dict[str, str]]:
    merged: dict[str, str] = {}
    conflicts: dict[str, str] = {}
    all_keys = sorted(set(base) | set(ours) | set(theirs))
    for k in all_keys:
        b = base.get(k)
        o = ours.get(k)
        t = theirs.get(k)
        if o == t:
            if o is not None:
                merged[k] = o
        elif o == b:
            if t is not None:
                merged[k] = t
        elif t == b:
            if o is not None:
                merged[k] = o
        else:
            marker = (
                f"<<<<<<< {ours_label}\n"
                f"{o or ''}\n"
                f"=======\n"
                f"{t or ''}\n"
                f">>>>>>> {theirs_label}\n"
            )
            merged[k] = marker
            conflicts[k] = marker
    return merged, conflicts


def _build_dag_view(state: dict[str, Any]) -> dict[str, Any]:
    nodes = []
    edges = []
    head_hash = _head_commit(state)
    for h, c in state["commits"].items():
        labels = [b for b, bh in state["branches"].items() if bh == h]
        if h == head_hash:
            labels.append("HEAD")
        nodes.append({"id": h, "message": c["message"], "labels": labels})
        for p in c["parents"]:
            edges.append({"from": p, "to": h})
    return {"dag_nodes": nodes, "dag_edges": edges}


def exec_command(state: dict[str, Any], command: str) -> dict[str, Any]:
    """Execute a git-like command against the in-memory repo state."""
    s = copy.deepcopy(state)
    parts = shlex.split(command.strip())
    if not parts:
        raise ValueError("Empty command")
    if parts[0] == "git":
        parts = parts[1:]
    cmd = parts[0].lower()
    args = parts[1:]
    log_msg = ""

    if cmd == "write":
        if len(args) < 2:
            raise ValueError("Usage: write <file> <content>")
        fname = args[0]
        content = " ".join(args[1:])
        s["working_tree"][fname] = content
        s["conflicts"].pop(fname, None)
        log_msg = f"Updated {fname}"

    elif cmd == "commit":
        if s["conflicts"]:
            raise ValueError("Cannot commit with unresolved conflicts")
        msg = " ".join(args).lstrip("-m").strip() if args else f"commit #{s['seq']}"
        if args and args[0] == "-m" and len(args) > 1:
            msg = " ".join(args[1:])
        parent = _head_commit(s)
        h = _make_hash(msg, [parent], s["working_tree"], s["seq"])
        s["seq"] += 1
        s["commits"][h] = {
            "hash": h,
            "message": msg,
            "parents": [parent],
            "files": dict(s["working_tree"]),
        }
        if s["HEAD"]["type"] == "branch":
            s["branches"][s["HEAD"]["ref"]] = h
        else:
            s["HEAD"]["ref"] = h
        s["reflog"].append(f"{h} HEAD@{{{len(s['reflog'])}}}: commit: {msg}")
        log_msg = f"[{h}] {msg}"

    elif cmd == "branch":
        if not args:
            raise ValueError("Usage: branch <name>")
        bname = args[0]
        s["branches"][bname] = _head_commit(s)
        log_msg = f"Created branch {bname}"

    elif cmd == "checkout":
        if not args:
            raise ValueError("Usage: checkout <branch|hash>")
        target = args[0]
        if target in s["branches"]:
            s["HEAD"] = {"type": "branch", "ref": target}
            tgt_hash = s["branches"][target]
        elif target in s["commits"]:
            s["HEAD"] = {"type": "detached", "ref": target}
            tgt_hash = target
        else:
            raise ValueError(f"Unknown branch or commit {target!r}")
        s["working_tree"] = dict(s["commits"][tgt_hash]["files"])
        s["conflicts"] = {}
        s["reflog"].append(f"{tgt_hash} HEAD@{{{len(s['reflog'])}}}: checkout: moving to {target}")
        log_msg = f"Switched to {target} ({tgt_hash})"

    elif cmd == "merge":
        if not args:
            raise ValueError("Usage: merge <branch>")
        other = args[0]
        if other not in s["branches"]:
            raise ValueError(f"Unknown branch {other!r}")
        ours_h = _head_commit(s)
        theirs_h = s["branches"][other]
        lca = _find_lca(s, ours_h, theirs_h)
        if lca == theirs_h:
            log_msg = "Already up to date."
        elif lca == ours_h:
            # Fast-forward
            if s["HEAD"]["type"] == "branch":
                s["branches"][s["HEAD"]["ref"]] = theirs_h
            else:
                s["HEAD"]["ref"] = theirs_h
            s["working_tree"] = dict(s["commits"][theirs_h]["files"])
            s["reflog"].append(f"{theirs_h} HEAD@{{{len(s['reflog'])}}}: merge {other}: Fast-forward")
            log_msg = f"Fast-forward to {theirs_h}"
        else:
            base_files = s["commits"][lca]["files"] if lca else {}
            ours_files = s["commits"][ours_h]["files"]
            theirs_files = s["commits"][theirs_h]["files"]
            merged, conflicts = _three_way_merge_files(
                base_files, ours_files, theirs_files, s["HEAD"]["ref"], other
            )
            s["working_tree"] = merged
            s["conflicts"] = conflicts
            if conflicts:
                log_msg = f"CONFLICT in {', '.join(conflicts.keys())}. Resolve and commit."
            else:
                msg = f"Merge branch '{other}'"
                mh = _make_hash(msg, [ours_h, theirs_h], merged, s["seq"])
                s["seq"] += 1
                s["commits"][mh] = {
                    "hash": mh,
                    "message": msg,
                    "parents": [ours_h, theirs_h],
                    "files": dict(merged),
                }
                if s["HEAD"]["type"] == "branch":
                    s["branches"][s["HEAD"]["ref"]] = mh
                else:
                    s["HEAD"]["ref"] = mh
                s["reflog"].append(f"{mh} HEAD@{{{len(s['reflog'])}}}: merge {other}: Merge made")
                log_msg = f"Merged {other} into {s['HEAD']['ref']} ({mh})"

    elif cmd == "rebase":
        if not args:
            raise ValueError("Usage: rebase <branch>")
        onto_branch = args[0]
        if onto_branch not in s["branches"]:
            raise ValueError(f"Unknown branch {onto_branch!r}")
        cur_h = _head_commit(s)
        onto_h = s["branches"][onto_branch]
        lca = _find_lca(s, cur_h, onto_h)
        # Collect commits from cur_h back to lca
        to_replay: list[dict[str, Any]] = []
        walk = cur_h
        while walk and walk != lca:
            c = s["commits"][walk]
            to_replay.append(c)
            walk = c["parents"][0] if c["parents"] else ""
        to_replay.reverse()

        new_base = onto_h
        for c in to_replay:
            new_files = dict(s["commits"][new_base]["files"])
            new_files.update(c["files"])
            nh = _make_hash(c["message"], [new_base], new_files, s["seq"])
            s["seq"] += 1
            s["commits"][nh] = {
                "hash": nh,
                "message": c["message"],
                "parents": [new_base],
                "files": new_files,
            }
            new_base = nh

        if s["HEAD"]["type"] == "branch":
            s["branches"][s["HEAD"]["ref"]] = new_base
        else:
            s["HEAD"]["ref"] = new_base
        s["working_tree"] = dict(s["commits"][new_base]["files"])
        s["reflog"].append(f"{new_base} HEAD@{{{len(s['reflog'])}}}: rebase: onto {onto_branch}")
        log_msg = f"Rebased {len(to_replay)} commit(s) onto {onto_branch} ({new_base})"

    elif cmd == "reset":
        if not args:
            raise ValueError("Usage: reset <hash>")
        tgt = args[0]
        if tgt not in s["commits"]:
            raise ValueError(f"Unknown commit {tgt!r}")
        if s["HEAD"]["type"] == "branch":
            s["branches"][s["HEAD"]["ref"]] = tgt
        else:
            s["HEAD"]["ref"] = tgt
        s["working_tree"] = dict(s["commits"][tgt]["files"])
        s["conflicts"] = {}
        s["reflog"].append(f"{tgt} HEAD@{{{len(s['reflog'])}}}: reset: moving to {tgt}")
        log_msg = f"Reset to {tgt}"

    else:
        raise ValueError(f"Unsupported git command {cmd!r}")

    dag = _build_dag_view(s)
    return {
        "state": s,
        "log": log_msg,
        "dag_nodes": dag["dag_nodes"],
        "dag_edges": dag["dag_edges"],
        "conflicts": s["conflicts"],
    }


PRESETS: dict[str, dict[str, str]] = {
    "feature_merge": {"title": "Feature Merge (Fast-Forward)"},
    "rebase_linear": {"title": "Rebase Linearization"},
    "three_way_conflict": {"title": "3-Way Merge Conflict"},
}
