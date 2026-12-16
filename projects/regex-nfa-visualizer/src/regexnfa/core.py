"""Thompson-style NFA regex compiler, step-by-step tracer, and graph exporter."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class RegexError(ValueError):
    """Raised for invalid regex syntax."""


@dataclass
class State:
    id: int
    transitions: dict[str, list[int]] = field(default_factory=dict)
    epsilon: list[int] = field(default_factory=list)


def _to_postfix(pattern: str) -> str:
    if not pattern:
        raise RegexError("pattern must not be empty")
    out: list[str] = []
    ops: list[str] = []
    prec = {"*": 3, "+": 3, "?": 3, ".": 2, "|": 1}

    # Insert explicit concatenation '.'
    expanded: list[str] = []
    for i, ch in enumerate(pattern):
        expanded.append(ch)
        if ch in {"(", "|"}:
            continue
        if i + 1 < len(pattern):
            nxt = pattern[i + 1]
            if nxt not in {")", "|", "*", "+", "?"}:
                expanded.append(".")

    for ch in expanded:
        if ch == "(":
            ops.append(ch)
        elif ch == ")":
            while ops and ops[-1] != "(":
                out.append(ops.pop())
            if not ops:
                raise RegexError("unmatched ')'")
            ops.pop()
        elif ch in prec:
            while ops and ops[-1] != "(" and prec.get(ops[-1], 0) >= prec[ch]:
                out.append(ops.pop())
            ops.append(ch)
        else:
            out.append(ch)
    while ops:
        op = ops.pop()
        if op == "(":
            raise RegexError("unmatched '('")
        out.append(op)
    return "".join(out)


def compile_nfa(pattern: str) -> dict[str, Any]:
    postfix = _to_postfix(pattern)
    states: list[State] = []

    def new_state() -> State:
        s = State(len(states))
        states.append(s)
        return s

    stack: list[tuple[State, State]] = []
    for ch in postfix:
        if ch == ".":
            if len(stack) < 2:
                raise RegexError("invalid concatenation")
            s2, e2 = stack.pop()
            s1, e1 = stack.pop()
            e1.epsilon.append(s2.id)
            stack.append((s1, e2))
        elif ch == "|":
            if len(stack) < 2:
                raise RegexError("invalid alternation")
            s2, e2 = stack.pop()
            s1, e1 = stack.pop()
            start, end = new_state(), new_state()
            start.epsilon.extend([s1.id, s2.id])
            e1.epsilon.append(end.id)
            e2.epsilon.append(end.id)
            stack.append((start, end))
        elif ch == "*":
            if not stack:
                raise RegexError("nothing to repeat with '*'")
            s1, e1 = stack.pop()
            start, end = new_state(), new_state()
            start.epsilon.extend([s1.id, end.id])
            e1.epsilon.extend([s1.id, end.id])
            stack.append((start, end))
        elif ch == "+":
            if not stack:
                raise RegexError("nothing to repeat with '+'")
            s1, e1 = stack.pop()
            start, end = new_state(), new_state()
            start.epsilon.append(s1.id)
            e1.epsilon.extend([s1.id, end.id])
            stack.append((start, end))
        elif ch == "?":
            if not stack:
                raise RegexError("nothing to make optional with '?'")
            s1, e1 = stack.pop()
            start, end = new_state(), new_state()
            start.epsilon.extend([s1.id, end.id])
            e1.epsilon.append(end.id)
            stack.append((start, end))
        else:
            start, end = new_state(), new_state()
            start.transitions.setdefault(ch, []).append(end.id)
            stack.append((start, end))

    if len(stack) != 1:
        raise RegexError("invalid regex structure")
    start, accept = stack[0]
    return {
        "start": start.id,
        "accept": accept.id,
        "states": [
            {"id": s.id, "transitions": s.transitions, "epsilon": s.epsilon} for s in states
        ],
    }


def _eps_closure(states: list[dict[str, Any]], seeds: set[int]) -> set[int]:
    closure = set(seeds)
    stack = list(seeds)
    while stack:
        cur = stack.pop()
        for nxt in states[cur]["epsilon"]:
            if nxt not in closure:
                closure.add(nxt)
                stack.append(nxt)
    return closure


def trace_match(pattern: str, text: str) -> dict[str, Any]:
    nfa = compile_nfa(pattern)
    states = nfa["states"]
    current = _eps_closure(states, {nfa["start"]})
    steps: list[dict[str, Any]] = [{"index": 0, "char": "", "states": sorted(current)}]
    for idx, ch in enumerate(text, start=1):
        nxt_seeds: set[int] = set()
        for sid in current:
            nxt_seeds.update(states[sid]["transitions"].get(ch, []))
            if "." in states[sid]["transitions"]:
                nxt_seeds.update(states[sid]["transitions"]["."])
        current = _eps_closure(states, nxt_seeds)
        steps.append({"index": idx, "char": ch, "states": sorted(current)})
    matched = nfa["accept"] in current
    return {"matched": matched, "nfa": nfa, "steps": steps}
