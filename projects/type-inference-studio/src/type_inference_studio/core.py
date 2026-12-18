"""Lexer, mini-ML parser, and Hindley-Milner Algorithm W type inference engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class TypeCheckError(Exception):
    """Raised on syntax or Hindley-Milner type inference errors."""


# --- Lexer & Parser ---


@dataclass
class Token:
    kind: str
    value: str


KEYWORDS = {"let", "in", "fn", "if", "then", "else", "true", "false"}


def tokenize(source: str) -> list[Token]:
    tokens: list[Token] = []
    i = 0
    n = len(source)
    while i < n:
        ch = source[i]
        if ch in " \t\r\n":
            i += 1
            continue
        if source[i : i + 2] == "->":
            tokens.append(Token("ARROW", "->"))
            i += 2
            continue
        if ch in "()=,":
            kind_map = {"(": "LPAREN", ")": "RPAREN", "=": "EQ", ",": "COMMA"}
            tokens.append(Token(kind_map[ch], ch))
            i += 1
            continue
        if ch.isdigit():
            start = i
            while i < n and source[i].isdigit():
                i += 1
            tokens.append(Token("INT", source[start:i]))
            continue
        if ch.isalpha() or ch == "_":
            start = i
            while i < n and (source[i].isalnum() or source[i] == "_"):
                i += 1
            word = source[start:i]
            kind = word.upper() if word in KEYWORDS else "IDENT"
            tokens.append(Token(kind, word))
            continue
        raise TypeCheckError(f"Unexpected character {ch!r}")
    tokens.append(Token("EOF", ""))
    return tokens


@dataclass
class Expr:
    inferred_type: str = ""

    def to_dict(self) -> dict[str, Any]:
        raise NotImplementedError


@dataclass
class IntLit(Expr):
    value: int = 0

    def to_dict(self) -> dict[str, Any]:
        return {"type": "IntLit", "value": self.value, "inferred_type": self.inferred_type}


@dataclass
class BoolLit(Expr):
    value: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {"type": "BoolLit", "value": self.value, "inferred_type": self.inferred_type}


@dataclass
class Var(Expr):
    name: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {"type": "Var", "name": self.name, "inferred_type": self.inferred_type}


@dataclass
class Lam(Expr):
    param: str = ""
    body: Expr = field(default_factory=IntLit)

    def to_dict(self) -> dict[str, Any]:
        return {"type": "Lam", "param": self.param, "body": self.body.to_dict(), "inferred_type": self.inferred_type}


@dataclass
class App(Expr):
    fn: Expr = field(default_factory=IntLit)
    arg: Expr = field(default_factory=IntLit)

    def to_dict(self) -> dict[str, Any]:
        return {"type": "App", "fn": self.fn.to_dict(), "arg": self.arg.to_dict(), "inferred_type": self.inferred_type}


@dataclass
class Let(Expr):
    name: str = ""
    value: Expr = field(default_factory=IntLit)
    body: Expr = field(default_factory=IntLit)

    def to_dict(self) -> dict[str, Any]:
        return {
            "type": "Let",
            "name": self.name,
            "value": self.value.to_dict(),
            "body": self.body.to_dict(),
            "inferred_type": self.inferred_type,
        }


@dataclass
class IfExpr(Expr):
    cond: Expr = field(default_factory=IntLit)
    then_branch: Expr = field(default_factory=IntLit)
    else_branch: Expr = field(default_factory=IntLit)

    def to_dict(self) -> dict[str, Any]:
        return {
            "type": "IfExpr",
            "cond": self.cond.to_dict(),
            "then_branch": self.then_branch.to_dict(),
            "else_branch": self.else_branch.to_dict(),
            "inferred_type": self.inferred_type,
        }


@dataclass
class PairExpr(Expr):
    first: Expr = field(default_factory=IntLit)
    second: Expr = field(default_factory=IntLit)

    def to_dict(self) -> dict[str, Any]:
        return {
            "type": "PairExpr",
            "first": self.first.to_dict(),
            "second": self.second.to_dict(),
            "inferred_type": self.inferred_type,
        }


class Parser:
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

    def expect(self, kind: str) -> Token:
        tok = self.peek()
        if tok.kind != kind:
            raise TypeCheckError(f"Expected {kind}, got {tok.kind} ({tok.value!r})")
        return self.advance()

    def parse(self) -> Expr:
        expr = self.parse_expr()
        if self.peek().kind != "EOF":
            raise TypeCheckError(f"Unexpected trailing token {self.peek().value!r}")
        return expr

    def parse_expr(self) -> Expr:
        tok = self.peek()
        if tok.kind == "LET":
            self.advance()
            name = self.expect("IDENT").value
            self.expect("EQ")
            val = self.parse_expr()
            self.expect("IN")
            body = self.parse_expr()
            return Let(name=name, value=val, body=body)
        if tok.kind == "FN":
            self.advance()
            param = self.expect("IDENT").value
            self.expect("ARROW")
            body = self.parse_expr()
            return Lam(param=param, body=body)
        if tok.kind == "IF":
            self.advance()
            cond = self.parse_expr()
            self.expect("THEN")
            t_br = self.parse_expr()
            self.expect("ELSE")
            e_br = self.parse_expr()
            return IfExpr(cond=cond, then_branch=t_br, else_branch=e_br)
        return self.parse_app()

    def parse_app(self) -> Expr:
        expr = self.parse_atom()
        while self.peek().kind in ("INT", "TRUE", "FALSE", "IDENT", "LPAREN"):
            arg = self.parse_atom()
            expr = App(fn=expr, arg=arg)
        return expr

    def parse_atom(self) -> Expr:
        tok = self.peek()
        if tok.kind == "INT":
            self.advance()
            return IntLit(value=int(tok.value))
        if tok.kind == "TRUE":
            self.advance()
            return BoolLit(value=True)
        if tok.kind == "FALSE":
            self.advance()
            return BoolLit(value=False)
        if tok.kind == "IDENT":
            self.advance()
            return Var(name=tok.value)
        if tok.kind == "LPAREN":
            self.advance()
            first = self.parse_expr()
            if self.peek().kind == "COMMA":
                self.advance()
                second = self.parse_expr()
                self.expect("RPAREN")
                return PairExpr(first=first, second=second)
            self.expect("RPAREN")
            return first
        raise TypeCheckError(f"Unexpected token {tok.kind} ({tok.value!r})")


# --- Hindley-Milner Types & Algorithm W ---


@dataclass(frozen=True)
class TConst:
    name: str

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class TVar:
    name: str

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class TFun:
    arg: Type
    ret: Type

    def __str__(self) -> str:
        arg_s = f"({self.arg})" if isinstance(self.arg, TFun) else str(self.arg)
        return f"{arg_s} -> {self.ret}"


@dataclass(frozen=True)
class TPair:
    first: Type
    second: Type

    def __str__(self) -> str:
        return f"({self.first}, {self.second})"


Type = TConst | TVar | TFun | TPair


@dataclass(frozen=True)
class Scheme:
    vars: tuple[str, ...]
    type: Type

    def __str__(self) -> str:
        if not self.vars:
            return str(self.type)
        return f"∀{' '.join(self.vars)}. {self.type}"


T_INT = TConst("Int")
T_BOOL = TConst("Bool")


def ftv_type(t: Type) -> set[str]:
    if isinstance(t, TConst):
        return set()
    if isinstance(t, TVar):
        return {t.name}
    if isinstance(t, TFun):
        return ftv_type(t.arg) | ftv_type(t.ret)
    if isinstance(t, TPair):
        return ftv_type(t.first) | ftv_type(t.second)
    return set()


def ftv_scheme(s: Scheme) -> set[str]:
    return ftv_type(s.type) - set(s.vars)


def ftv_env(env: dict[str, Scheme]) -> set[str]:
    res: set[str] = set()
    for s in env.values():
        res |= ftv_scheme(s)
    return res


def apply_subst_type(subst: dict[str, Type], t: Type) -> Type:
    if isinstance(t, TConst):
        return t
    if isinstance(t, TVar):
        return apply_subst_type(subst, subst[t.name]) if t.name in subst else t
    if isinstance(t, TFun):
        return TFun(apply_subst_type(subst, t.arg), apply_subst_type(subst, t.ret))
    if isinstance(t, TPair):
        return TPair(apply_subst_type(subst, t.first), apply_subst_type(subst, t.second))
    return t


def apply_subst_scheme(subst: dict[str, Type], s: Scheme) -> Scheme:
    filtered = {k: v for k, v in subst.items() if k not in s.vars}
    return Scheme(s.vars, apply_subst_type(filtered, s.type))


def apply_subst_env(subst: dict[str, Type], env: dict[str, Scheme]) -> dict[str, Scheme]:
    return {k: apply_subst_scheme(subst, v) for k, v in env.items()}


def compose_subst(s1: dict[str, Type], s2: dict[str, Type]) -> dict[str, Type]:
    res = {k: apply_subst_type(s1, v) for k, v in s2.items()}
    res.update(s1)
    return res


class Inferencer:
    """Algorithm W type inferencer with structured trace."""

    def __init__(self) -> None:
        self.counter = 0
        self.trace: list[dict[str, Any]] = []
        self.env_snapshots: list[dict[str, str]] = []

    def fresh(self) -> TVar:
        name = f"t{self.counter}"
        self.counter += 1
        return TVar(name)

    def unify(self, t1: Type, t2: Type) -> dict[str, Type]:
        self.trace.append({"op": "unify", "detail": f"{t1} ~ {t2}"})
        if isinstance(t1, TConst) and isinstance(t2, TConst) and t1.name == t2.name:
            return {}
        if isinstance(t1, TVar):
            return self._bind(t1.name, t2)
        if isinstance(t2, TVar):
            return self._bind(t2.name, t1)
        if isinstance(t1, TFun) and isinstance(t2, TFun):
            s1 = self.unify(t1.arg, t2.arg)
            s2 = self.unify(apply_subst_type(s1, t1.ret), apply_subst_type(s1, t2.ret))
            return compose_subst(s2, s1)
        if isinstance(t1, TPair) and isinstance(t2, TPair):
            s1 = self.unify(t1.first, t2.first)
            s2 = self.unify(apply_subst_type(s1, t1.second), apply_subst_type(s1, t2.second))
            return compose_subst(s2, s1)
        raise TypeCheckError(f"Type mismatch: cannot unify {t1} with {t2}")

    def _bind(self, var_name: str, t: Type) -> dict[str, Type]:
        if isinstance(t, TVar) and t.name == var_name:
            return {}
        if var_name in ftv_type(t):
            raise TypeCheckError(f"Occurs check failed: {var_name} occurs in {t}")
        return {var_name: t}

    def instantiate(self, scheme: Scheme) -> Type:
        subst = {v: self.fresh() for v in scheme.vars}
        res = apply_subst_type(subst, scheme.type)
        if scheme.vars:
            self.trace.append({"op": "instantiate", "detail": f"{scheme} -> {res}"})
        return res

    def generalize(self, env: dict[str, Scheme], t: Type) -> Scheme:
        vars_ = tuple(sorted(ftv_type(t) - ftv_env(env)))
        scheme = Scheme(vars_, t)
        if vars_:
            self.trace.append({"op": "generalize", "detail": f"{t} -> {scheme}"})
        return scheme

    def infer(self, env: dict[str, Scheme], expr: Expr) -> tuple[dict[str, Type], Type]:
        if isinstance(expr, IntLit):
            expr.inferred_type = str(T_INT)
            return {}, T_INT
        if isinstance(expr, BoolLit):
            expr.inferred_type = str(T_BOOL)
            return {}, T_BOOL
        if isinstance(expr, Var):
            if expr.name not in env:
                raise TypeCheckError(f"Unbound variable {expr.name!r}")
            t = self.instantiate(env[expr.name])
            expr.inferred_type = str(t)
            return {}, t
        if isinstance(expr, Lam):
            tv = self.fresh()
            new_env = dict(env)
            new_env[expr.param] = Scheme((), tv)
            s1, body_t = self.infer(new_env, expr.body)
            res_t = TFun(apply_subst_type(s1, tv), body_t)
            expr.inferred_type = str(res_t)
            self.trace.append({"op": "infer", "detail": f"fn {expr.param} -> ... : {res_t}"})
            return s1, res_t
        if isinstance(expr, App):
            tv = self.fresh()
            s1, fn_t = self.infer(env, expr.fn)
            s2, arg_t = self.infer(apply_subst_env(s1, env), expr.arg)
            s3 = self.unify(apply_subst_type(s2, fn_t), TFun(arg_t, tv))
            subst = compose_subst(s3, compose_subst(s2, s1))
            res_t = apply_subst_type(s3, tv)
            expr.inferred_type = str(res_t)
            return subst, res_t
        if isinstance(expr, Let):
            s1, val_t = self.infer(env, expr.value)
            env1 = apply_subst_env(s1, env)
            scheme = self.generalize(env1, val_t)
            env2 = dict(env1)
            env2[expr.name] = scheme
            self.env_snapshots.append({k: str(v) for k, v in env2.items()})
            s2, body_t = self.infer(env2, expr.body)
            subst = compose_subst(s2, s1)
            expr.inferred_type = str(body_t)
            return subst, body_t
        if isinstance(expr, IfExpr):
            s1, cond_t = self.infer(env, expr.cond)
            s2 = self.unify(cond_t, T_BOOL)
            s12 = compose_subst(s2, s1)
            s3, then_t = self.infer(apply_subst_env(s12, env), expr.then_branch)
            s123 = compose_subst(s3, s12)
            s4, else_t = self.infer(apply_subst_env(s123, env), expr.else_branch)
            s5 = self.unify(apply_subst_type(s4, then_t), else_t)
            subst = compose_subst(s5, compose_subst(s4, s123))
            res_t = apply_subst_type(s5, else_t)
            expr.inferred_type = str(res_t)
            return subst, res_t
        if isinstance(expr, PairExpr):
            s1, t1 = self.infer(env, expr.first)
            s2, t2 = self.infer(apply_subst_env(s1, env), expr.second)
            subst = compose_subst(s2, s1)
            res_t = TPair(apply_subst_type(s2, t1), t2)
            expr.inferred_type = str(res_t)
            return subst, res_t
        raise TypeCheckError(f"Unsupported AST node {type(expr).__name__}")


def infer_source(source: str) -> dict[str, Any]:
    """Parse and run Hindley-Milner type inference on mini-ML source."""
    tokens = tokenize(source)
    ast = Parser(tokens).parse()
    engine = Inferencer()
    try:
        subst, typ = engine.infer({}, ast)
        final_type = str(engine.generalize({}, apply_subst_type(subst, typ)))
        return {
            "ast": ast.to_dict(),
            "inferred_type": final_type,
            "substitution": {k: str(v) for k, v in subst.items()},
            "env": engine.env_snapshots[-1] if engine.env_snapshots else {},
            "trace": engine.trace,
            "diagnostics": [],
        }
    except TypeCheckError as exc:
        return {
            "ast": ast.to_dict(),
            "inferred_type": None,
            "substitution": {},
            "env": engine.env_snapshots[-1] if engine.env_snapshots else {},
            "trace": engine.trace,
            "diagnostics": [{"message": str(exc)}],
        }


PRESETS: dict[str, dict[str, str]] = {
    "id": {
        "title": "Polymorphic Identity",
        "source": "fn x -> x",
    },
    "let_poly": {
        "title": "Let-Polymorphism",
        "source": "let id = fn x -> x in (id 1, id true)",
    },
    "compose": {
        "title": "Function Composition",
        "source": "fn f -> fn g -> fn x -> f (g x)",
    },
    "occurs_error": {
        "title": "Occurs-Check Error",
        "source": "fn x -> x x",
    },
    "if_mismatch": {
        "title": "If-Condition Type Mismatch",
        "source": "if 1 then 2 else 3",
    },
}
