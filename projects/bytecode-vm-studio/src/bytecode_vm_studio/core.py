"""Lexer, recursive-descent parser, bytecode compiler, and step-capable stack VM."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


class CompileError(Exception):
    """Raised on lexical, syntax, or semantic compilation errors."""

    def __init__(self, message: str, line: int = 1, col: int = 1) -> None:
        super().__init__(message)
        self.message = message
        self.line = line
        self.col = col


class VMRuntimeError(Exception):
    """Raised on runtime errors such as division by zero or stack underflow."""


@dataclass
class Token:
    kind: str
    value: str
    line: int
    col: int


KEYWORDS = {"let", "if", "else", "while", "fn", "return", "print"}

TWO_CHAR_OPS = {"==", "!=", "<=", ">="}
SINGLE_CHAR_TOKENS = {
    "+": "PLUS",
    "-": "MINUS",
    "*": "STAR",
    "/": "SLASH",
    "=": "ASSIGN",
    "<": "LT",
    ">": "GT",
    "(": "LPAREN",
    ")": "RPAREN",
    "{": "LBRACE",
    "}": "RBRACE",
    ",": "COMMA",
    ";": "SEMI",
}


def tokenize(source: str) -> list[Token]:
    """Convert source text into a list of tokens with line and column numbers."""
    tokens: list[Token] = []
    i = 0
    line = 1
    col = 1
    n = len(source)

    while i < n:
        ch = source[i]
        if ch in " \t\r":
            i += 1
            col += 1
            continue
        if ch == "\n":
            i += 1
            line += 1
            col = 1
            continue
        if ch == "#" or (ch == "/" and i + 1 < n and source[i + 1] == "/"):
            while i < n and source[i] != "\n":
                i += 1
                col += 1
            continue

        if ch.isdigit():
            start_col = col
            start = i
            while i < n and source[i].isdigit():
                i += 1
                col += 1
            tokens.append(Token("NUMBER", source[start:i], line, start_col))
            continue

        if ch.isalpha() or ch == "_":
            start_col = col
            start = i
            while i < n and (source[i].isalnum() or source[i] == "_"):
                i += 1
                col += 1
            word = source[start:i]
            kind = word.upper() if word in KEYWORDS else "IDENT"
            tokens.append(Token(kind, word, line, start_col))
            continue

        if i + 1 < n and source[i : i + 2] in TWO_CHAR_OPS:
            op = source[i : i + 2]
            kind_map = {"==": "EQ", "!=": "NEQ", "<=": "LE", ">=": "GE"}
            tokens.append(Token(kind_map[op], op, line, col))
            i += 2
            col += 2
            continue

        if ch in SINGLE_CHAR_TOKENS:
            tokens.append(Token(SINGLE_CHAR_TOKENS[ch], ch, line, col))
            i += 1
            col += 1
            continue

        raise CompileError(f"Unexpected character {ch!r}", line, col)

    tokens.append(Token("EOF", "", line, col))
    return tokens


# --- AST Nodes ---


@dataclass
class ASTNode:
    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["type"] = type(self).__name__
        return d


@dataclass
class Program(ASTNode):
    statements: list[ASTNode]


@dataclass
class LetStmt(ASTNode):
    name: str
    value: ASTNode
    line: int


@dataclass
class AssignStmt(ASTNode):
    name: str
    value: ASTNode
    line: int


@dataclass
class IfStmt(ASTNode):
    condition: ASTNode
    then_body: list[ASTNode]
    else_body: list[ASTNode]
    line: int


@dataclass
class WhileStmt(ASTNode):
    condition: ASTNode
    body: list[ASTNode]
    line: int


@dataclass
class FnDecl(ASTNode):
    name: str
    params: list[str]
    body: list[ASTNode]
    line: int


@dataclass
class ReturnStmt(ASTNode):
    value: ASTNode
    line: int


@dataclass
class PrintStmt(ASTNode):
    value: ASTNode
    line: int


@dataclass
class BinaryExpr(ASTNode):
    op: str
    left: ASTNode
    right: ASTNode
    line: int


@dataclass
class CallExpr(ASTNode):
    callee: str
    args: list[ASTNode]
    line: int


@dataclass
class Ident(ASTNode):
    name: str
    line: int


@dataclass
class NumberLit(ASTNode):
    value: int
    line: int


class Parser:
    """Recursive-descent parser for the mini imperative/functional language."""

    def __init__(self, tokens: list[Token]) -> None:
        self.tokens = tokens
        self.pos = 0

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
        return tok

    def expect(self, kind: str, msg: str | None = None) -> Token:
        tok = self.peek()
        if tok.kind != kind:
            raise CompileError(msg or f"Expected {kind}, got {tok.kind} ({tok.value!r})", tok.line, tok.col)
        return self.advance()

    def match(self, *kinds: str) -> Token | None:
        if self.peek().kind in kinds:
            return self.advance()
        return None

    def parse(self) -> Program:
        stmts: list[ASTNode] = []
        while self.peek().kind != "EOF":
            stmts.append(self.parse_stmt())
        return Program(stmts)

    def parse_block(self) -> list[ASTNode]:
        self.expect("LBRACE", "Expected '{' to start block")
        stmts: list[ASTNode] = []
        while self.peek().kind not in ("RBRACE", "EOF"):
            stmts.append(self.parse_stmt())
        self.expect("RBRACE", "Expected '}' to close block")
        return stmts

    def parse_stmt(self) -> ASTNode:
        tok = self.peek()
        if tok.kind == "LET":
            self.advance()
            name = self.expect("IDENT", "Expected variable name after 'let'").value
            self.expect("ASSIGN", "Expected '=' in let statement")
            val = self.parse_expr()
            self.match("SEMI")
            return LetStmt(name, val, tok.line)
        if tok.kind == "IF":
            self.advance()
            cond = self.parse_expr()
            then_body = self.parse_block()
            else_body: list[ASTNode] = []
            if self.match("ELSE"):
                else_body = self.parse_block()
            return IfStmt(cond, then_body, else_body, tok.line)
        if tok.kind == "WHILE":
            self.advance()
            cond = self.parse_expr()
            body = self.parse_block()
            return WhileStmt(cond, body, tok.line)
        if tok.kind == "FN":
            self.advance()
            name = self.expect("IDENT", "Expected function name").value
            self.expect("LPAREN", "Expected '(' after function name")
            params: list[str] = []
            if self.peek().kind != "RPAREN":
                params.append(self.expect("IDENT", "Expected parameter name").value)
                while self.match("COMMA"):
                    params.append(self.expect("IDENT", "Expected parameter name").value)
            self.expect("RPAREN", "Expected ')' after parameters")
            body = self.parse_block()
            return FnDecl(name, params, body, tok.line)
        if tok.kind == "RETURN":
            self.advance()
            val = self.parse_expr()
            self.match("SEMI")
            return ReturnStmt(val, tok.line)
        if tok.kind == "PRINT":
            self.advance()
            val = self.parse_expr()
            self.match("SEMI")
            return PrintStmt(val, tok.line)
        if tok.kind == "IDENT" and self.tokens[self.pos + 1].kind == "ASSIGN":
            name = self.advance().value
            self.advance()
            val = self.parse_expr()
            self.match("SEMI")
            return AssignStmt(name, val, tok.line)

        expr = self.parse_expr()
        self.match("SEMI")
        return expr

    def parse_expr(self) -> ASTNode:
        return self.parse_comparison()

    def parse_comparison(self) -> ASTNode:
        node = self.parse_additive()
        while (tok := self.match("EQ", "NEQ", "LT", "LE", "GT", "GE")) is not None:
            right = self.parse_additive()
            node = BinaryExpr(tok.value, node, right, tok.line)
        return node

    def parse_additive(self) -> ASTNode:
        node = self.parse_term()
        while (tok := self.match("PLUS", "MINUS")) is not None:
            right = self.parse_term()
            node = BinaryExpr(tok.value, node, right, tok.line)
        return node

    def parse_term(self) -> ASTNode:
        node = self.parse_primary()
        while (tok := self.match("STAR", "SLASH")) is not None:
            right = self.parse_primary()
            node = BinaryExpr(tok.value, node, right, tok.line)
        return node

    def parse_primary(self) -> ASTNode:
        tok = self.peek()
        if tok.kind == "NUMBER":
            self.advance()
            return NumberLit(int(tok.value), tok.line)
        if tok.kind == "IDENT":
            self.advance()
            if self.match("LPAREN"):
                args: list[ASTNode] = []
                if self.peek().kind != "RPAREN":
                    args.append(self.parse_expr())
                    while self.match("COMMA"):
                        args.append(self.parse_expr())
                self.expect("RPAREN", "Expected ')' after call arguments")
                return CallExpr(tok.value, args, tok.line)
            return Ident(tok.value, tok.line)
        if tok.kind == "LPAREN":
            self.advance()
            expr = self.parse_expr()
            self.expect("RPAREN", "Expected ')'")
            return expr
        raise CompileError(f"Unexpected token {tok.kind} ({tok.value!r})", tok.line, tok.col)


# --- Bytecode Compiler ---


@dataclass
class Instruction:
    op: str
    arg: Any = None
    line: int = 1


class Compiler:
    """Compiles an AST into stack-VM bytecode instructions."""

    def __init__(self) -> None:
        self.code: list[Instruction] = []
        self.functions: dict[str, tuple[int, list[str]]] = {}

    def emit(self, op: str, arg: Any = None, line: int = 1) -> int:
        idx = len(self.code)
        self.code.append(Instruction(op, arg, line))
        return idx

    def compile(self, program: Program) -> list[Instruction]:
        fn_decls = [s for s in program.statements if isinstance(s, FnDecl)]
        top_stmts = [s for s in program.statements if not isinstance(s, FnDecl)]

        for stmt in top_stmts:
            self.compile_stmt(stmt)
        self.emit("HALT", None, top_stmts[-1].line if top_stmts else 1)

        for fn in fn_decls:
            entry_ip = len(self.code)
            self.functions[fn.name] = (entry_ip, fn.params)
            for stmt in fn.body:
                self.compile_stmt(stmt)
            self.emit("LOAD_CONST", 0, fn.line)
            self.emit("RET", None, fn.line)

        return self.code

    def compile_stmt(self, node: ASTNode) -> None:
        if isinstance(node, (LetStmt, AssignStmt)):
            self.compile_expr(node.value)
            self.emit("STORE_VAR", node.name, node.line)
        elif isinstance(node, PrintStmt):
            self.compile_expr(node.value)
            self.emit("PRINT", None, node.line)
        elif isinstance(node, ReturnStmt):
            self.compile_expr(node.value)
            self.emit("RET", None, node.line)
        elif isinstance(node, IfStmt):
            self.compile_expr(node.condition)
            jmp_false = self.emit("JMP_IF_FALSE", 0, node.line)
            for s in node.then_body:
                self.compile_stmt(s)
            if node.else_body:
                jmp_end = self.emit("JMP", 0, node.line)
                self.code[jmp_false].arg = len(self.code)
                for s in node.else_body:
                    self.compile_stmt(s)
                self.code[jmp_end].arg = len(self.code)
            else:
                self.code[jmp_false].arg = len(self.code)
        elif isinstance(node, WhileStmt):
            loop_start = len(self.code)
            self.compile_expr(node.condition)
            jmp_exit = self.emit("JMP_IF_FALSE", 0, node.line)
            for s in node.body:
                self.compile_stmt(s)
            self.emit("JMP", loop_start, node.line)
            self.code[jmp_exit].arg = len(self.code)
        else:
            self.compile_expr(node)

    def compile_expr(self, node: ASTNode) -> None:
        if isinstance(node, NumberLit):
            self.emit("LOAD_CONST", node.value, node.line)
        elif isinstance(node, Ident):
            self.emit("LOAD_VAR", node.name, node.line)
        elif isinstance(node, BinaryExpr):
            self.compile_expr(node.left)
            self.compile_expr(node.right)
            op_map = {
                "+": "ADD",
                "-": "SUB",
                "*": "MUL",
                "/": "DIV",
                "==": "CMP_EQ",
                "<": "CMP_LT",
            }
            if node.op in op_map:
                self.emit(op_map[node.op], None, node.line)
            elif node.op == ">":
                # a > b is b < a
                self.emit("CMP_GT", None, node.line)
            elif node.op == "!=":
                self.emit("CMP_NEQ", None, node.line)
            elif node.op == "<=":
                self.emit("CMP_LE", None, node.line)
            elif node.op == ">=":
                self.emit("CMP_GE", None, node.line)
        elif isinstance(node, CallExpr):
            for arg in node.args:
                self.compile_expr(arg)
            self.emit("CALL", {"name": node.callee, "argc": len(node.args)}, node.line)
        else:
            raise CompileError(f"Unsupported expression node {type(node).__name__}")


# --- Stack VM ---


@dataclass
class CallFrame:
    fn_name: str
    return_ip: int
    locals: dict[str, int] = field(default_factory=dict)


class StackVM:
    """Step-capable stack virtual machine."""

    def __init__(self, code: list[Instruction], functions: dict[str, tuple[int, list[str]]]) -> None:
        self.code = code
        self.functions = functions
        self.ip = 0
        self.operand_stack: list[int] = []
        self.call_frames: list[CallFrame] = []
        self.globals: dict[str, int] = {}
        self.stdout: list[str] = []
        self.halted = False
        self.steps = 0

    def snapshot(self) -> dict[str, Any]:
        opcode = self.code[self.ip].op if 0 <= self.ip < len(self.code) else "EOF"
        return {
            "ip": self.ip,
            "opcode": opcode,
            "operand_stack": list(self.operand_stack),
            "frames": [{"fn": f.fn_name, "return_ip": f.return_ip, "locals": dict(f.locals)} for f in self.call_frames],
            "globals": dict(self.globals),
            "stdout": list(self.stdout),
        }

    def step(self) -> bool:
        if self.halted or self.ip >= len(self.code):
            self.halted = True
            return False

        instr = self.code[self.ip]
        self.steps += 1
        op = instr.op
        arg = instr.arg

        if op == "LOAD_CONST":
            self.operand_stack.append(int(arg))
            self.ip += 1
        elif op == "LOAD_VAR":
            if self.call_frames and arg in self.call_frames[-1].locals:
                self.operand_stack.append(self.call_frames[-1].locals[arg])
            elif arg in self.globals:
                self.operand_stack.append(self.globals[arg])
            else:
                raise VMRuntimeError(f"Undefined variable {arg!r}")
            self.ip += 1
        elif op == "STORE_VAR":
            val = self.operand_stack.pop()
            if self.call_frames:
                self.call_frames[-1].locals[arg] = val
            else:
                self.globals[arg] = val
            self.ip += 1
        elif op in ("ADD", "SUB", "MUL", "DIV", "CMP_EQ", "CMP_LT", "CMP_GT", "CMP_NEQ", "CMP_LE", "CMP_GE"):
            b = self.operand_stack.pop()
            a = self.operand_stack.pop()
            if op == "ADD":
                res = a + b
            elif op == "SUB":
                res = a - b
            elif op == "MUL":
                res = a * b
            elif op == "DIV":
                if b == 0:
                    raise VMRuntimeError("Division by zero")
                res = a // b
            elif op == "CMP_EQ":
                res = int(a == b)
            elif op == "CMP_LT":
                res = int(a < b)
            elif op == "CMP_GT":
                res = int(a > b)
            elif op == "CMP_NEQ":
                res = int(a != b)
            elif op == "CMP_LE":
                res = int(a <= b)
            else:
                res = int(a >= b)
            self.operand_stack.append(res)
            self.ip += 1
        elif op == "JMP":
            self.ip = int(arg)
        elif op == "JMP_IF_FALSE":
            cond = self.operand_stack.pop()
            self.ip = int(arg) if cond == 0 else self.ip + 1
        elif op == "CALL":
            fn_name = arg["name"]
            argc = arg["argc"]
            if fn_name not in self.functions:
                raise VMRuntimeError(f"Undefined function {fn_name!r}")
            entry_ip, params = self.functions[fn_name]
            if argc != len(params):
                raise VMRuntimeError(f"Function {fn_name} expects {len(params)} args, got {argc}")
            args_vals = [self.operand_stack.pop() for _ in range(argc)][::-1]
            locals_map = dict(zip(params, args_vals))
            self.call_frames.append(CallFrame(fn_name, self.ip + 1, locals_map))
            self.ip = entry_ip
        elif op == "RET":
            ret_val = self.operand_stack.pop()
            if not self.call_frames:
                raise VMRuntimeError("RET outside of function call")
            frame = self.call_frames.pop()
            self.operand_stack.append(ret_val)
            self.ip = frame.return_ip
        elif op == "PRINT":
            val = self.operand_stack.pop()
            self.stdout.append(str(val))
            self.ip += 1
        elif op == "HALT":
            self.halted = True
            return False
        else:
            raise VMRuntimeError(f"Unknown opcode {op!r}")

        return not self.halted

    def run(self, max_steps: int = 1000) -> int:
        while not self.halted and self.steps < max_steps:
            self.step()
        if not self.halted and self.steps >= max_steps:
            raise VMRuntimeError(f"Max steps ({max_steps}) exceeded")
        return self.steps


def compile_source(source: str) -> dict[str, Any]:
    """Tokenize, parse, and compile source code into a serializable bundle."""
    tokens = tokenize(source)
    ast = Parser(tokens).parse()
    compiler = Compiler()
    bytecode = compiler.compile(ast)
    return {
        "tokens": [asdict(t) for t in tokens],
        "ast": ast.to_dict(),
        "bytecode": [{"ip": i, "op": ins.op, "arg": ins.arg, "line": ins.line} for i, ins in enumerate(bytecode)],
        "functions": {k: {"entry_ip": v[0], "params": v[1]} for k, v in compiler.functions.items()},
        "diagnostics": [],
    }


def run_source(source: str, max_steps: int = 1000, step_index: int | None = None) -> dict[str, Any]:
    """Compile and execute source code up to `step_index` (if given) or completion."""
    tokens = tokenize(source)
    ast = Parser(tokens).parse()
    compiler = Compiler()
    bytecode = compiler.compile(ast)
    vm = StackVM(bytecode, compiler.functions)

    if step_index is not None:
        target = max(0, min(step_index, max_steps))
        while not vm.halted and vm.steps < target:
            vm.step()
    else:
        vm.run(max_steps=max_steps)

    return {
        "steps_executed": vm.steps,
        "halted": vm.halted,
        "snapshot": vm.snapshot(),
    }


PRESETS: dict[str, dict[str, str]] = {
    "factorial": {
        "title": "Recursive Factorial",
        "source": (
            "fn fact(n) {\n"
            "  if n < 2 {\n"
            "    return 1;\n"
            "  }\n"
            "  return n * fact(n - 1);\n"
            "}\n"
            "let ans = fact(5);\n"
            "print ans;\n"
        ),
    },
    "fibonacci": {
        "title": "Recursive Fibonacci",
        "source": (
            "fn fib(n) {\n"
            "  if n < 2 {\n"
            "    return n;\n"
            "  }\n"
            "  return fib(n - 1) + fib(n - 2);\n"
            "}\n"
            "let res = fib(6);\n"
            "print res;\n"
        ),
    },
    "loop_sum": {
        "title": "While Loop Sum",
        "source": (
            "let i = 1;\n"
            "let total = 0;\n"
            "while i <= 5 {\n"
            "  total = total + i;\n"
            "  i = i + 1;\n"
            "}\n"
            "print total;\n"
        ),
    },
}
