"""Configurable order-m B+ Tree with insert, delete (borrow/merge), search, and range scan."""

from __future__ import annotations

import bisect
import copy
from typing import Any


def init_tree(order: int = 3) -> dict[str, Any]:
    """Initialize an empty B+ Tree of order m (3..5)."""
    if order < 3 or order > 5:
        raise ValueError("Order must be between 3 and 5")
    return {
        "order": order,
        "next_id": 2,
        "root_id": 1,
        "nodes": {
            "1": {
                "id": 1,
                "is_leaf": True,
                "keys": [],
                "children": [],
                "next_leaf": None,
            }
        },
    }


def _find_leaf_path(state: dict[str, Any], key: int) -> list[int]:
    path: list[int] = []
    cur_id = state["root_id"]
    nodes = state["nodes"]
    while True:
        path.append(cur_id)
        node = nodes[str(cur_id)]
        if node["is_leaf"]:
            return path
        idx = bisect.bisect_right(node["keys"], key)
        cur_id = node["children"][idx]


def _insert_in_parent(
    state: dict[str, Any],
    path: list[int],
    left_id: int,
    sep_key: int,
    right_id: int,
    events: list[str],
) -> None:
    nodes = state["nodes"]
    order = state["order"]
    if not path:
        new_root_id = state["next_id"]
        state["next_id"] += 1
        nodes[str(new_root_id)] = {
            "id": new_root_id,
            "is_leaf": False,
            "keys": [sep_key],
            "children": [left_id, right_id],
            "next_leaf": None,
        }
        state["root_id"] = new_root_id
        return

    parent_id = path[-1]
    parent = nodes[str(parent_id)]
    idx = parent["children"].index(left_id)
    parent["keys"].insert(idx, sep_key)
    parent["children"].insert(idx + 1, right_id)

    if len(parent["children"]) > order:
        mid = len(parent["keys"]) // 2
        promote_key = parent["keys"][mid]
        right_node_id = state["next_id"]
        state["next_id"] += 1
        nodes[str(right_node_id)] = {
            "id": right_node_id,
            "is_leaf": False,
            "keys": parent["keys"][mid + 1 :],
            "children": parent["children"][mid + 1 :],
            "next_leaf": None,
        }
        parent["keys"] = parent["keys"][:mid]
        parent["children"] = parent["children"][: mid + 1]
        events.append(f"split_internal(node={parent_id}, promote={promote_key})")
        _insert_in_parent(state, path[:-1], parent_id, promote_key, right_node_id, events)


def _rebalance_after_delete(
    state: dict[str, Any],
    path: list[int],
    events: list[str],
) -> None:
    nodes = state["nodes"]
    order = state["order"]
    min_leaf_keys = (order - 1) // 2 or 1
    min_internal_children = (order + 1) // 2

    while len(path) > 1:
        cur_id = path[-1]
        parent_id = path[-2]
        cur = nodes[str(cur_id)]
        parent = nodes[str(parent_id)]

        too_small = (
            len(cur["keys"]) < min_leaf_keys
            if cur["is_leaf"]
            else len(cur["children"]) < min_internal_children
        )
        if not too_small:
            break

        idx = parent["children"].index(cur_id)
        left_sib = nodes[str(parent["children"][idx - 1])] if idx > 0 else None
        right_sib = nodes[str(parent["children"][idx + 1])] if idx + 1 < len(parent["children"]) else None

        # Try borrow from left sibling
        if left_sib is not None and (
            (left_sib["is_leaf"] and len(left_sib["keys"]) > min_leaf_keys)
            or (not left_sib["is_leaf"] and len(left_sib["children"]) > min_internal_children)
        ):
            if cur["is_leaf"]:
                borrowed = left_sib["keys"].pop()
                cur["keys"].insert(0, borrowed)
                parent["keys"][idx - 1] = cur["keys"][0]
            else:
                borrowed_child = left_sib["children"].pop()
                borrowed_key = left_sib["keys"].pop()
                cur["children"].insert(0, borrowed_child)
                cur["keys"].insert(0, parent["keys"][idx - 1])
                parent["keys"][idx - 1] = borrowed_key
            events.append(f"borrow(from={left_sib['id']}, to={cur_id})")
            break

        # Try borrow from right sibling
        if right_sib is not None and (
            (right_sib["is_leaf"] and len(right_sib["keys"]) > min_leaf_keys)
            or (not right_sib["is_leaf"] and len(right_sib["children"]) > min_internal_children)
        ):
            if cur["is_leaf"]:
                borrowed = right_sib["keys"].pop(0)
                cur["keys"].append(borrowed)
                parent["keys"][idx] = right_sib["keys"][0]
            else:
                borrowed_child = right_sib["children"].pop(0)
                borrowed_key = right_sib["keys"].pop(0)
                cur["children"].append(borrowed_child)
                cur["keys"].append(parent["keys"][idx])
                parent["keys"][idx] = borrowed_key
            events.append(f"borrow(from={right_sib['id']}, to={cur_id})")
            break

        # Merge with a sibling
        if left_sib is not None:
            sep_idx = idx - 1
            if cur["is_leaf"]:
                left_sib["keys"].extend(cur["keys"])
                left_sib["next_leaf"] = cur["next_leaf"]
            else:
                left_sib["keys"].append(parent["keys"][sep_idx])
                left_sib["keys"].extend(cur["keys"])
                left_sib["children"].extend(cur["children"])
            parent["keys"].pop(sep_idx)
            parent["children"].pop(idx)
            del nodes[str(cur_id)]
            events.append(f"merge(left={left_sib['id']}, right={cur_id})")
        elif right_sib is not None:
            sep_idx = idx
            if cur["is_leaf"]:
                cur["keys"].extend(right_sib["keys"])
                cur["next_leaf"] = right_sib["next_leaf"]
            else:
                cur["keys"].append(parent["keys"][sep_idx])
                cur["keys"].extend(right_sib["keys"])
                cur["children"].extend(right_sib["children"])
            parent["keys"].pop(sep_idx)
            parent["children"].pop(idx + 1)
            del nodes[str(right_sib["id"])]
            events.append(f"merge(left={cur_id}, right={right_sib['id']})")

        path = path[:-1]

    # Collapse root if it became empty internal node
    root = nodes[str(state["root_id"])]
    if not root["is_leaf"] and len(root["children"]) == 1:
        old_root_id = state["root_id"]
        state["root_id"] = root["children"][0]
        del nodes[str(old_root_id)]


def _leaf_chain(state: dict[str, Any]) -> list[list[int]]:
    nodes = state["nodes"]
    cur_id = state["root_id"]
    while not nodes[str(cur_id)]["is_leaf"]:
        cur_id = nodes[str(cur_id)]["children"][0]
    chain: list[list[int]] = []
    while cur_id is not None:
        n = nodes[str(cur_id)]
        chain.append(list(n["keys"]))
        cur_id = n["next_leaf"]
    return chain


def run_op(
    state: dict[str, Any],
    op: str,
    key: int = 0,
    high_key: int | None = None,
) -> dict[str, Any]:
    """Execute insert, delete, search, or range_query on B+ Tree."""
    s = copy.deepcopy(state)
    nodes = s["nodes"]
    order = s["order"]
    events: list[str] = []
    path: list[int] = []
    range_result: list[int] = []
    found = False

    if op == "insert":
        path = _find_leaf_path(s, key)
        leaf_id = path[-1]
        leaf = nodes[str(leaf_id)]
        if key not in leaf["keys"]:
            bisect.insort(leaf["keys"], key)
        if len(leaf["keys"]) >= order:
            mid = len(leaf["keys"]) // 2
            new_leaf_id = s["next_id"]
            s["next_id"] += 1
            nodes[str(new_leaf_id)] = {
                "id": new_leaf_id,
                "is_leaf": True,
                "keys": leaf["keys"][mid:],
                "children": [],
                "next_leaf": leaf["next_leaf"],
            }
            leaf["keys"] = leaf["keys"][:mid]
            leaf["next_leaf"] = new_leaf_id
            sep_key = nodes[str(new_leaf_id)]["keys"][0]
            events.append(f"split_leaf(node={leaf_id}, sep={sep_key})")
            _insert_in_parent(s, path[:-1], leaf_id, sep_key, new_leaf_id, events)

    elif op == "delete":
        path = _find_leaf_path(s, key)
        leaf = nodes[str(path[-1])]
        if key in leaf["keys"]:
            leaf["keys"].remove(key)
            _rebalance_after_delete(s, path, events)

    elif op == "search":
        path = _find_leaf_path(s, key)
        leaf = nodes[str(path[-1])]
        found = key in leaf["keys"]

    elif op == "range_query":
        hi = key if high_key is None else high_key
        path = _find_leaf_path(s, key)
        cur_id: int | None = path[-1]
        while cur_id is not None:
            leaf = nodes[str(cur_id)]
            for k in leaf["keys"]:
                if key <= k <= hi:
                    range_result.append(k)
            if leaf["keys"] and leaf["keys"][-1] > hi:
                break
            cur_id = leaf["next_leaf"]

    else:
        raise ValueError(f"Unknown op {op!r}")

    return {
        "state": s,
        "tree_nodes": list(s["nodes"].values()),
        "leaf_chain": _leaf_chain(s),
        "path": path,
        "events": events,
        "found": found,
        "range_result": range_result,
    }


PRESETS: dict[str, dict[str, Any]] = {
    "sequential_splits": {
        "title": "Sequential Splits (Order 3)",
        "order": 3,
        "keys": [10, 20, 30, 40, 50, 60, 70],
    },
    "random_keys": {
        "title": "Random Keys (Order 4)",
        "order": 4,
        "keys": [25, 10, 45, 5, 15, 35, 55, 20, 30],
    },
    "delete_cascade": {
        "title": "Delete & Merge Cascade",
        "order": 3,
        "keys": [10, 20, 30, 40, 50],
    },
}
