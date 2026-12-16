"""Digital logic circuit simulator, truth-table generator, and timing-diagram engine."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

GATES = {"INPUT", "AND", "OR", "NOT", "XOR", "NAND", "NOR"}


class CircuitError(ValueError):
    """Raised for invalid circuit topology or gate definitions."""


@dataclass(frozen=True)
class Gate:
    id: str
    kind: str
    inputs: tuple[str, ...] = ()


def _eval_gate(kind: str, vals: list[int]) -> int:
    if kind == "AND":
        return int(all(vals))
    if kind == "OR":
        return int(any(vals))
    if kind == "NOT":
        return int(not vals[0])
    if kind == "XOR":
        return sum(vals) % 2
    if kind == "NAND":
        return int(not all(vals))
    if kind == "NOR":
        return int(not any(vals))
    raise CircuitError(f"unknown gate kind {kind!r}")


def validate_circuit(gates: list[Gate]) -> dict[str, Gate]:
    if not gates:
        raise CircuitError("circuit must contain at least one gate")
    by_id: dict[str, Gate] = {}
    for g in gates:
        if not g.id.strip():
            raise CircuitError("gate id must not be empty")
        if g.id in by_id:
            raise CircuitError(f"duplicate gate id {g.id!r}")
        if g.kind not in GATES:
            raise CircuitError(f"unsupported gate kind {g.kind!r}")
        if g.kind == "INPUT" and g.inputs:
            raise CircuitError(f"INPUT gate {g.id!r} cannot have inputs")
        if g.kind == "NOT" and len(g.inputs) != 1:
            raise CircuitError(f"NOT gate {g.id!r} requires exactly 1 input")
        if g.kind not in {"INPUT", "NOT"} and len(g.inputs) < 2:
            raise CircuitError(f"{g.kind} gate {g.id!r} requires at least 2 inputs")
        by_id[g.id] = g
    for g in gates:
        for src in g.inputs:
            if src not in by_id:
                raise CircuitError(f"gate {g.id!r} references unknown input {src!r}")
    return by_id


def simulate(gates: list[Gate], inputs: dict[str, int]) -> dict[str, int]:
    """Evaluate all gates in topological order, raising CircuitError on cycles."""
    by_id = validate_circuit(gates)
    memo: dict[str, int] = {}
    visiting: set[str] = set()

    def eval_id(gid: str) -> int:
        if gid in memo:
            return memo[gid]
        if gid in visiting:
            raise CircuitError(f"cycle detected involving {gid!r}")
        visiting.add(gid)
        g = by_id[gid]
        if g.kind == "INPUT":
            val = 1 if inputs.get(gid, 0) else 0
        else:
            vals = [eval_id(src) for src in g.inputs]
            val = _eval_gate(g.kind, vals)
        visiting.remove(gid)
        memo[gid] = val
        return val

    for g in gates:
        eval_id(g.id)
    return memo


def truth_table(gates: list[Gate], output_id: str) -> dict[str, Any]:
    """Generate full truth table and Sum-of-Products expression for `output_id`."""
    by_id = validate_circuit(gates)
    if output_id not in by_id:
        raise CircuitError(f"unknown output gate {output_id!r}")
    in_ids = [g.id for g in gates if g.kind == "INPUT"]
    if len(in_ids) > 6:
        raise CircuitError("truth table supports at most 6 inputs")
    rows: list[dict[str, Any]] = []
    minterms: list[str] = []
    for mask in range(1 << len(in_ids)):
        assignment = {in_ids[i]: (mask >> (len(in_ids) - 1 - i)) & 1 for i in range(len(in_ids))}
        res = simulate(gates, assignment)
        out_val = res[output_id]
        rows.append({"inputs": assignment, "output": out_val})
        if out_val == 1:
            term = " & ".join(name if assignment[name] else f"!{name}" for name in in_ids)
            minterms.append(term or "1")
    sop = " | ".join(minterms) if minterms else "0"
    return {"inputs": in_ids, "output_id": output_id, "rows": rows, "sop": sop}


def timing_diagram(gates: list[Gate], trace: list[dict[str, int]]) -> dict[str, Any]:
    """Simulate a sequence of input states over discrete time ticks."""
    if not trace:
        raise CircuitError("trace must not be empty")
    by_id = validate_circuit(gates)
    signals: dict[str, list[int]] = {gid: [] for gid in by_id}
    for step in trace:
        res = simulate(gates, step)
        for gid, val in res.items():
            signals[gid].append(val)
    return {"ticks": len(trace), "signals": signals}
