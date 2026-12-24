"""Pure stdlib string escaper/unescaper for JSON, HTML, and URL."""

from __future__ import annotations

import html
import json
from urllib.parse import quote, unquote

_VALID_MODES = {"escape", "unescape"}
_VALID_KINDS = {"json", "html", "url"}


def transform_string(text: str, mode: str, kind: str) -> dict:
    """Escape or unescape ``text`` according to ``kind`` (``json``, ``html``, ``url``)."""
    if mode not in _VALID_MODES:
        raise ValueError(f"mode must be one of {sorted(_VALID_MODES)}")
    if kind not in _VALID_KINDS:
        raise ValueError(f"kind must be one of {sorted(_VALID_KINDS)}")

    if kind == "json":
        if mode == "escape":
            output = json.dumps(text)
        else:
            try:
                loaded = json.loads(text)
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid JSON string: {exc}") from exc
            if not isinstance(loaded, str):
                raise ValueError("JSON input must decode to a string")
            output = loaded
    elif kind == "html":
        output = html.escape(text, quote=True) if mode == "escape" else html.unescape(text)
    else:
        output = quote(text, safe="") if mode == "escape" else unquote(text)

    return {
        "output": output,
        "mode": mode,
        "kind": kind,
        "input_length": len(text),
        "output_length": len(output),
    }
