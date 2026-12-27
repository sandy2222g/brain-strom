"""Pure stdlib JSON to TypeScript interface generator."""

from __future__ import annotations

import json
import re
from typing import Any

_IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def _pascal(name: str) -> str:
    parts = re.split(r"[^A-Za-z0-9]+", name)
    return "".join(p[:1].upper() + p[1:] for p in parts if p) or "Item"


def _infer_type(value: Any, hint: str, interfaces: list[str]) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        if not value:
            return "unknown[]"
        elem_types = sorted({_infer_type(el, hint, interfaces) for el in value})
        if len(elem_types) == 1:
            return f"{elem_types[0]}[]"
        return f"({' | '.join(elem_types)})[]"
    if isinstance(value, dict):
        iface_name = _pascal(hint)
        lines = [f"export interface {iface_name} {{"]
        for k, v in value.items():
            key_str = k if _IDENT_RE.match(k) else json.dumps(k)
            field_type = _infer_type(v, f"{iface_name}_{k}", interfaces)
            lines.append(f"  {key_str}: {field_type};")
        lines.append("}")
        interfaces.append("\n".join(lines))
        return iface_name
    return "unknown"


def generate_ts(raw_json: str, root_name: str = "Root") -> dict:
    """Parse ``raw_json`` and emit TypeScript interface declarations."""
    clean_root = root_name.strip()
    if not _IDENT_RE.match(clean_root):
        raise ValueError(f"invalid root_name: {root_name!r}")
    if not raw_json.strip():
        raise ValueError("raw_json must not be empty")

    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc

    interfaces: list[str] = []
    if isinstance(data, dict):
        _infer_type(data, clean_root, interfaces)
        ts = "\n\n".join(interfaces)
    else:
        inferred = _infer_type(data, f"{clean_root}Item", interfaces)
        header = f"export type {clean_root} = {inferred};"
        ts = "\n\n".join([*interfaces, header])

    return {
        "typescript": ts,
        "interface_count": len(interfaces),
        "root_name": clean_root,
    }
