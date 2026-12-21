"""Three-Address Code (TAC) IR parser, CFG, Dominator Tree, and optimization passes."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

BIN_OP_RE = re.compile(r"^([A-Za-z_]\w*)\s*=\s*([A-Za-z0-9_-]+)\s*([+\-*/])\s*([A-Za-z0-9_-]+)$")
ASSIGN_RE = re.compile(r"^([A-Za-z_]\w*)\s*=\s*([A-Za-z0-9_-]+)$")
BR_COND_RE = re.compile(r"^br\s+([A-Za-z0-9_-]+),\s*([A-Za-z_]\w*),\s*([A-Za-z_]\w*)$")
JMP_RE = re.compile(r"^jmp\s+([A-Za-z_]\w*)$")
RET_RE = re.compile(r"^ret\s+([A-Za-z0-9_-]+)$")


class IRError(ValueError):
    """Raised for invalid TAC IR syntax."""


@dataclass
class Instr:
    op: str  # binop, assign, br, jmp, ret
    dst: str = ""
    lhs: str = ""
    rhs: str = ""
    binop: str = ""
    t_label: str = ""
    f_label: str = ""
    raw: str = ""


def _is_int(s: str) -> bool:
    return bool(re.fullmatch(r"-?\d+", s))


def parse_ir(source: str) -> dict[str, list[Instr]]:
    blocks: dict[str, list[Instr]] = {}
    cur_label = "entry"
    blocks[cur_label] = []
    for raw_line in source.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        if line.endswith(":"):
            cur_label = line[:-1].strip()
            if not cur_label:
                raise IRError("empty block label")
            blocks.setdefault(cur_label, [])
            continue
        if m := BIN_OP_RE.match(line):
            blocks[cur_label].append(
                Instr(op="binop", dst=m.group(1), lhs=m.group(2), binop=m.group(3), rhs=m.group(4), raw=line)
            )
        elif m := ASSIGN_RE.match(line):
            blocks[cur_label].append(Instr(op="assign", dst=m.group(1), lhs=m.group(2), raw=line))
        elif m := BR_COND_RE.match(line):
            blocks[cur_label].append(
                Instr(op="br", lhs=m.group(1), t_label=m.group(2), f_label=m.group(3), raw=line)
            )
        elif m := JMP_RE.match(line):
            blocks[cur_label].append(Instr(op="jmp", t_label=m.group(1), raw=line))
        elif m := RET_RE.match(line):
            blocks[cur_label].append(Instr(op="ret", lhs=m.group(1), raw=line))
        else:
            raise IRError(f"unrecognized IR instruction: {line!r}")
    return {k: v for k, v in blocks.items() if v or k == "entry"}


def build_cfg(blocks: dict[str, list[Instr]]) -> list[tuple[str, str]]:
    edges: list[tuple[str, str]] = []
    labels = list(blocks.keys())
    for idx, lbl in enumerate(labels):
        ins = blocks[lbl]
        if not ins:
            if idx + 1 < len(labels):
                edges.append((lbl, labels[idx + 1]))
            continue
        last = ins[-1]
        if last.op == "jmp" and last.t_label in blocks:
            edges.append((lbl, last.t_label))
        elif last.op == "br":
            if last.t_label in blocks:
                edges.append((lbl, last.t_label))
            if last.f_label in blocks:
                edges.append((lbl, last.f_label))
        elif last.op != "ret" and idx + 1 < len(labels):
            edges.append((lbl, labels[idx + 1]))
    return edges


def compute_dominators(labels: list[str], edges: list[tuple[str, str]]) -> dict[str, str]:
    if not labels:
        return {}
    entry = labels[0]
    preds: dict[str, list[str]] = {lbl: [] for lbl in labels}
    for u, v in edges:
        preds[v].append(u)
    dom: dict[str, set[str]] = {entry: {entry}}
    all_set = set(labels)
    for lbl in labels[1:]:
        dom[lbl] = set(all_set)
    changed = True
    while changed:
        changed = False
        for lbl in labels[1:]:
            if not preds[lbl]:
                continue
            new_dom = set.intersection(*(dom[p] for p in preds[lbl])) | {lbl}
            if new_dom != dom[lbl]:
                dom[lbl] = new_dom
                changed = True
    idom: dict[str, str] = {entry: entry}
    for lbl in labels[1:]:
        cands = [d for d in dom[lbl] if d != lbl]
        idom[lbl] = max(cands, key=lambda d: len(dom[d])) if cands else entry
    return idom


def _eval_binop(a: int, op: str, b: int) -> int | None:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/" and b != 0:
        return int(a / b)
    return None


def optimize_ir(source: str, passes: list[str] | None = None) -> dict[str, Any]:
    active = set(passes or ["const_fold", "copy_prop", "dce"])
    blocks = parse_ir(source)
    orig_count = sum(len(v) for v in blocks.values())
    folded = 0
    removed = 0

    if "const_fold" in active:
        for ins_list in blocks.values():
            for ins in ins_list:
                if ins.op == "binop" and _is_int(ins.lhs) and _is_int(ins.rhs):
                    val = _eval_binop(int(ins.lhs), ins.binop, int(ins.rhs))
                    if val is not None:
                        ins.op = "assign"
                        ins.lhs = str(val)
                        ins.rhs = ""
                        ins.binop = ""
                        ins.raw = f"{ins.dst} = {val}"
                        folded += 1

    if "copy_prop" in active:
        for ins_list in blocks.values():
            copies: dict[str, str] = {}
            for ins in ins_list:
                if ins.lhs in copies:
                    ins.lhs = copies[ins.lhs]
                if ins.rhs in copies:
                    ins.rhs = copies[ins.rhs]
                if ins.op == "assign":
                    copies[ins.dst] = ins.lhs
                    ins.raw = f"{ins.dst} = {ins.lhs}"
                elif ins.op == "binop":
                    copies.pop(ins.dst, None)
                    ins.raw = f"{ins.dst} = {ins.lhs} {ins.binop} {ins.rhs}"
                elif ins.op == "ret":
                    ins.raw = f"ret {ins.lhs}"

    if "dce" in active:
        used: set[str] = set()
        for ins_list in blocks.values():
            for ins in ins_list:
                if ins.lhs and not _is_int(ins.lhs):
                    used.add(ins.lhs)
                if ins.rhs and not _is_int(ins.rhs):
                    used.add(ins.rhs)
        for lbl, ins_list in blocks.items():
            kept = [ins for ins in ins_list if ins.op not in {"assign", "binop"} or ins.dst in used]
            removed += len(ins_list) - len(kept)
            blocks[lbl] = kept

    edges = build_cfg(blocks)
    doms = compute_dominators(list(blocks.keys()), edges)
    opt_lines: list[str] = []
    for lbl, ins_list in blocks.items():
        opt_lines.append(f"{lbl}:")
        for ins in ins_list:
            opt_lines.append(f"  {ins.raw}")

    return {
        "blocks": {k: [i.raw for i in v] for k, v in blocks.items()},
        "cfg_edges": edges,
        "dominators": doms,
        "optimized_ir": "\n".join(opt_lines),
        "stats": {
            "original_instrs": orig_count,
            "optimized_instrs": sum(len(v) for v in blocks.values()),
            "folded_consts": folded,
            "removed_instrs": removed,
        },
    }
