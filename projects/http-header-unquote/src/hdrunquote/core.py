"""Pure-stdlib RFC 9110 HTTP header parameter unquoter."""

from __future__ import annotations


def unquote_header_param(value: str) -> dict:
    """Strip surrounding double quotes and unescape \\\" and \\\\ per RFC 9110."""
    stripped = value.strip()
    if len(stripped) >= 2 and stripped[0] == '"' and stripped[-1] == '"':
        inner = stripped[1:-1]
        out: list[str] = []
        i = 0
        while i < len(inner):
            ch = inner[i]
            if ch == "\\" and i + 1 < len(inner):
                out.append(inner[i + 1])
                i += 2
            else:
                out.append(ch)
                i += 1
        return {"output": "".join(out), "was_quoted": True}
    return {"output": stripped, "was_quoted": False}
