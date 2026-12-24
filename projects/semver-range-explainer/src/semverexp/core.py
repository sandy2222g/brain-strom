"""Pure stdlib SemVer range explainer."""

from __future__ import annotations

import re

_VER_RE = re.compile(r"^(\d+)(?:\.(\d+))?(?:\.(\d+))?$")
_COMP_RE = re.compile(r"^(>=|<=|>|<|=)(\d+\.\d+\.\d+)$")


def _explain_caret(ver: str) -> tuple[str, str | None, str | None]:
    match = _VER_RE.match(ver)
    if not match:
        raise ValueError(f"invalid caret version: ^{ver}")
    major = int(match.group(1))
    minor = int(match.group(2) or 0)
    patch = int(match.group(3) or 0)
    min_v = f"{major}.{minor}.{patch}"
    if major > 0:
        max_v = f"{major + 1}.0.0"
    elif minor > 0:
        max_v = f"0.{minor + 1}.0"
    else:
        max_v = f"0.0.{patch + 1}"
    return (
        f"Any version >= {min_v} and < {max_v}",
        min_v,
        f"<{max_v}",
    )


def _explain_tilde(ver: str) -> tuple[str, str | None, str | None]:
    match = _VER_RE.match(ver)
    if not match:
        raise ValueError(f"invalid tilde version: ~{ver}")
    major = int(match.group(1))
    minor = int(match.group(2) or 0)
    patch = int(match.group(3) or 0)
    min_v = f"{major}.{minor}.{patch}"
    max_v = f"{major + 1}.0.0" if match.group(2) is None else f"{major}.{minor + 1}.0"
    return (
        f"Any version >= {min_v} and < {max_v}",
        min_v,
        f"<{max_v}",
    )


def explain_range(spec: str) -> dict:
    """Explain a SemVer range specifier in plain English."""
    raw = spec.strip()
    if not raw:
        raise ValueError("spec must not be empty")

    tokens = raw.split()
    if len(tokens) == 1:
        tok = tokens[0]
        if tok == "*":
            return {
                "spec": raw,
                "explanation": "Any version",
                "min_version": None,
                "max_version": None,
                "clauses": ["*"],
            }
        if tok.startswith("^"):
            expl, min_v, max_v = _explain_caret(tok[1:])
            return {
                "spec": raw,
                "explanation": expl,
                "min_version": min_v,
                "max_version": max_v,
                "clauses": [tok],
            }
        if tok.startswith("~"):
            expl, min_v, max_v = _explain_tilde(tok[1:])
            return {
                "spec": raw,
                "explanation": expl,
                "min_version": min_v,
                "max_version": max_v,
                "clauses": [tok],
            }
        if tok.endswith(".*"):
            prefix = tok[:-2]
            parts = prefix.split(".")
            if len(parts) == 1 and parts[0].isdigit():
                m = int(parts[0])
                return {
                    "spec": raw,
                    "explanation": f"Any version >= {m}.0.0 and < {m + 1}.0.0",
                    "min_version": f"{m}.0.0",
                    "max_version": f"<{m + 1}.0.0",
                    "clauses": [tok],
                }
            if len(parts) == 2 and all(p.isdigit() for p in parts):
                m, n = int(parts[0]), int(parts[1])
                return {
                    "spec": raw,
                    "explanation": f"Any version >= {m}.{n}.0 and < {m}.{n + 1}.0",
                    "min_version": f"{m}.{n}.0",
                    "max_version": f"<{m}.{n + 1}.0",
                    "clauses": [tok],
                }
            raise ValueError(f"invalid wildcard range: {raw!r}")
        if _VER_RE.match(tok) and tok.count(".") == 2:
            return {
                "spec": raw,
                "explanation": f"Exactly version {tok}",
                "min_version": tok,
                "max_version": tok,
                "clauses": [f"={tok}"],
            }

    clauses: list[str] = []
    min_version: str | None = None
    max_version: str | None = None
    for tok in tokens:
        comp = _COMP_RE.match(tok)
        if not comp:
            raise ValueError(f"invalid range clause: {tok!r}")
        op, ver = comp.group(1), comp.group(2)
        clauses.append(f"{op}{ver}")
        if op in {">=", ">", "="}:
            min_version = ver if op in {">=", "="} else f">{ver}"
        if op in {"<=", "<", "="}:
            max_version = ver if op in {"<=", "="} else f"<{ver}"

    explanation = "Any version matching " + " and ".join(clauses)
    return {
        "spec": raw,
        "explanation": explanation,
        "min_version": min_version,
        "max_version": max_version,
        "clauses": clauses,
    }
