"""Mini-RISC assembler and cycle-accurate 5-stage pipeline simulator."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Instr:
    pc: int
    raw: str
    op: str
    rd: int | None = None
    rs1: int | None = None
    rs2: int | None = None
    imm: int = 0
    target_pc: int | None = None

    def writes_reg(self) -> int | None:
        if self.op in ("ADD", "SUB", "ADDI", "LW") and self.rd and self.rd != 0:
            return self.rd
        return None

    def reads_regs(self) -> list[int]:
        regs: list[int] = []
        if self.rs1 is not None and self.rs1 != 0:
            regs.append(self.rs1)
        if self.rs2 is not None and self.rs2 != 0:
            regs.append(self.rs2)
        return regs


def _parse_reg(tok: str) -> int:
    t = tok.strip().upper()
    if t.startswith("R"):
        return int(t[1:])
    if t.startswith("X"):
        return int(t[1:])
    raise ValueError(f"Invalid register {tok!r}")


def assemble(source: str) -> list[Instr]:
    """Assemble mini-RISC assembly with labels into Instr list."""
    lines: list[str] = []
    labels: dict[str, int] = {}
    for raw_line in source.splitlines():
        line = raw_line.split("#")[0].split(";")[0].strip()
        if not line:
            continue
        if ":" in line:
            lbl, rest = line.split(":", 1)
            labels[lbl.strip()] = len(lines)
            line = rest.strip()
            if not line:
                continue
        lines.append(line)

    program: list[Instr] = []
    for pc, line in enumerate(lines):
        parts = [p.strip() for p in line.replace(",", " ").split() if p.strip()]
        op = parts[0].upper()
        if op in ("NOP", "HALT"):
            program.append(Instr(pc=pc, raw=line, op=op))
        elif op in ("ADD", "SUB"):
            rd, rs1, rs2 = _parse_reg(parts[1]), _parse_reg(parts[2]), _parse_reg(parts[3])
            program.append(Instr(pc=pc, raw=line, op=op, rd=rd, rs1=rs1, rs2=rs2))
        elif op == "ADDI":
            rd, rs1, imm = _parse_reg(parts[1]), _parse_reg(parts[2]), int(parts[3])
            program.append(Instr(pc=pc, raw=line, op=op, rd=rd, rs1=rs1, imm=imm))
        elif op == "LW":
            # LW R1, offset(R2) or LW R1, R2, offset
            rd = _parse_reg(parts[1])
            if "(" in parts[2]:
                off_s, reg_s = parts[2].split("(")
                imm = int(off_s) if off_s else 0
                rs1 = _parse_reg(reg_s.rstrip(")"))
            else:
                rs1 = _parse_reg(parts[2])
                imm = int(parts[3]) if len(parts) > 3 else 0
            program.append(Instr(pc=pc, raw=line, op=op, rd=rd, rs1=rs1, imm=imm))
        elif op == "SW":
            # SW R1, offset(R2) -> mem[R2 + offset] = R1
            rs2 = _parse_reg(parts[1])
            if "(" in parts[2]:
                off_s, reg_s = parts[2].split("(")
                imm = int(off_s) if off_s else 0
                rs1 = _parse_reg(reg_s.rstrip(")"))
            else:
                rs1 = _parse_reg(parts[2])
                imm = int(parts[3]) if len(parts) > 3 else 0
            program.append(Instr(pc=pc, raw=line, op=op, rs1=rs1, rs2=rs2, imm=imm))
        elif op in ("BEQ", "BNE"):
            rs1, rs2 = _parse_reg(parts[1]), _parse_reg(parts[2])
            tgt = labels[parts[3]] if parts[3] in labels else int(parts[3])
            program.append(Instr(pc=pc, raw=line, op=op, rs1=rs1, rs2=rs2, target_pc=tgt))
        else:
            raise ValueError(f"Unknown opcode {op!r}")
    return program


def simulate_pipeline(
    assembly: str,
    forwarding_enabled: bool = True,
    max_cycles: int = 80,
) -> dict[str, Any]:
    """Run cycle-accurate 5-stage pipeline simulation."""
    program = assemble(assembly)
    regs = [0] * 16
    mem: dict[int, int] = {0: 10, 4: 20, 8: 30, 12: 40}

    # Pipeline registers hold dicts: {"uid": int, "instr": Instr, "alu": int, "mem_val": int} or None
    if_id: dict[str, Any] | None = None
    id_ex: dict[str, Any] | None = None
    ex_mem: dict[str, Any] | None = None
    mem_wb: dict[str, Any] | None = None

    pc = 0
    uid_counter = 0
    cycles_log: list[dict[str, Any]] = []
    hazards: list[str] = []
    stalls = 0
    flushes = 0
    retired = 0
    halted = False

    for cycle in range(1, max_cycles + 1):
        if halted and not if_id and not id_ex and not ex_mem and not mem_wb:
            break

        stage_events: dict[str, Any] = {"cycle": cycle, "IF": None, "ID": None, "EX": None, "MEM": None, "WB": None}

        # 1. WB stage
        if mem_wb is not None:
            ins: Instr = mem_wb["instr"]
            stage_events["WB"] = {"uid": mem_wb["uid"], "pc": ins.pc, "raw": ins.raw}
            wreg = ins.writes_reg()
            if wreg is not None:
                regs[wreg] = mem_wb["mem_val"] if ins.op == "LW" else mem_wb["alu"]
            if ins.op != "NOP":
                retired += 1

        # 2. MEM stage
        next_mem_wb: dict[str, Any] | None = None
        if ex_mem is not None:
            ins = ex_mem["instr"]
            stage_events["MEM"] = {"uid": ex_mem["uid"], "pc": ins.pc, "raw": ins.raw}
            mem_val = 0
            if ins.op == "LW":
                mem_val = mem.get(ex_mem["alu"], 0)
            elif ins.op == "SW":
                mem[ex_mem["alu"]] = ex_mem["rs2_val"]
            next_mem_wb = {**ex_mem, "mem_val": mem_val}

        # 3. EX stage (also resolves branches)
        next_ex_mem: dict[str, Any] | None = None
        branch_taken = False
        branch_target = 0
        if id_ex is not None:
            ins = id_ex["instr"]
            stage_events["EX"] = {"uid": id_ex["uid"], "pc": ins.pc, "raw": ins.raw}

            # Read register values (with optional forwarding from ex_mem / mem_wb)
            v1 = regs[ins.rs1] if ins.rs1 is not None else 0
            v2 = regs[ins.rs2] if ins.rs2 is not None else 0
            if forwarding_enabled:
                if mem_wb is not None:
                    w_wb = mem_wb["instr"].writes_reg()
                    val_wb = mem_wb["mem_val"] if mem_wb["instr"].op == "LW" else mem_wb["alu"]
                    if w_wb is not None and ins.rs1 == w_wb:
                        v1 = val_wb
                    if w_wb is not None and ins.rs2 == w_wb:
                        v2 = val_wb
                if ex_mem is not None and ex_mem["instr"].op != "LW":
                    w_em = ex_mem["instr"].writes_reg()
                    if w_em is not None and ins.rs1 == w_em:
                        v1 = ex_mem["alu"]
                    if w_em is not None and ins.rs2 == w_em:
                        v2 = ex_mem["alu"]

            alu = 0
            if ins.op == "ADD":
                alu = v1 + v2
            elif ins.op == "SUB":
                alu = v1 - v2
            elif ins.op == "ADDI" or ins.op in ("LW", "SW"):
                alu = v1 + ins.imm
            elif ins.op == "BEQ" and v1 == v2 or ins.op == "BNE" and v1 != v2:
                branch_taken = True
                branch_target = ins.target_pc or 0

            next_ex_mem = {**id_ex, "alu": alu, "rs2_val": v2}

        # 4. ID stage + Hazard detection
        stall_id = False
        next_id_ex: dict[str, Any] | None = None
        if branch_taken:
            flushes += 1
            hazards.append(f"Cycle {cycle}: Branch taken -> FLUSH IF/ID")
            if_id = None
            pc = branch_target
            halted = False
        elif if_id is not None:
            ins = if_id["instr"]
            needed = ins.reads_regs()
            # Check hazard against id_ex (EX stage) and ex_mem (MEM stage)
            if id_ex is not None:
                w_ex = id_ex["instr"].writes_reg()
                if w_ex is not None and w_ex in needed and (not forwarding_enabled or id_ex["instr"].op == "LW"):
                    stall_id = True
                    hazards.append(f"Cycle {cycle}: RAW/Load-Use stall on R{w_ex} (EX)")
            if not stall_id and not forwarding_enabled and ex_mem is not None:
                w_em = ex_mem["instr"].writes_reg()
                if w_em is not None and w_em in needed:
                    stall_id = True
                    hazards.append(f"Cycle {cycle}: RAW stall on R{w_em} (MEM, no forwarding)")

            if stall_id:
                stalls += 1
                stage_events["ID"] = {"uid": if_id["uid"], "pc": ins.pc, "raw": f"STALL ({ins.raw})"}
            else:
                stage_events["ID"] = {"uid": if_id["uid"], "pc": ins.pc, "raw": ins.raw}
                next_id_ex = if_id

        # 5. IF stage
        next_if_id = if_id
        if not branch_taken and not stall_id:
            if not halted and pc < len(program):
                fetched = program[pc]
                uid_counter += 1
                next_if_id = {"uid": uid_counter, "instr": fetched}
                stage_events["IF"] = {"uid": uid_counter, "pc": fetched.pc, "raw": fetched.raw}
                if fetched.op == "HALT":
                    halted = True
                pc += 1
            else:
                next_if_id = None

        mem_wb = next_mem_wb
        ex_mem = next_ex_mem
        id_ex = next_id_ex
        if_id = next_if_id
        cycles_log.append(stage_events)

    total_cycles = len(cycles_log)
    cpi = round(total_cycles / max(1, retired), 2)
    return {
        "instructions": [{"pc": i.pc, "raw": i.raw} for i in program],
        "cycles": cycles_log,
        "registers": {f"R{i}": regs[i] for i in range(16)},
        "memory": {str(k): v for k, v in sorted(mem.items())},
        "hazards": hazards,
        "stats": {
            "total_cycles": total_cycles,
            "stalls": stalls,
            "flushes": flushes,
            "retired": retired,
            "cpi": cpi,
        },
    }


PRESETS: dict[str, dict[str, Any]] = {
    "raw_hazard": {
        "title": "ALU-to-ALU RAW Hazard",
        "forwarding": True,
        "assembly": (
            "ADDI R1, R0, 5\n"
            "ADDI R2, R1, 3\n"
            "ADD R3, R1, R2\n"
            "HALT\n"
        ),
    },
    "load_use": {
        "title": "Load-Use Stall",
        "forwarding": True,
        "assembly": (
            "LW R1, 0(R0)\n"
            "ADDI R2, R1, 5\n"
            "SW R2, 4(R0)\n"
            "HALT\n"
        ),
    },
    "branch_loop": {
        "title": "Branch Loop Sum",
        "forwarding": True,
        "assembly": (
            "ADDI R1, R0, 3\n"
            "ADDI R2, R0, 0\n"
            "loop:\n"
            "ADD R2, R2, R1\n"
            "ADDI R1, R1, -1\n"
            "BNE R1, R0, loop\n"
            "HALT\n"
        ),
    },
}
