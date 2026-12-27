"""Pure stdlib RFC 9110 HTTP ETag matcher."""

from __future__ import annotations

import re

_ETAG_RE = re.compile(r'^(W/)?"([^"]*)"$')


def _parse_etag(raw: str) -> tuple[bool, str]:
    text = raw.strip()
    match = _ETAG_RE.match(text)
    if not match:
        raise ValueError(f"invalid ETag: {raw!r}")
    return bool(match.group(1)), match.group(2)


def check_etag(current_etag: str, if_none_match: str, strong: bool = False) -> dict:
    """Compare ``current_etag`` against ``if_none_match`` using RFC 9110 rules."""
    cur_weak, cur_val = _parse_etag(current_etag)
    raw_inm = if_none_match.strip()
    if not raw_inm:
        raise ValueError("if_none_match must not be empty")

    if raw_inm == "*":
        return {
            "matched": True,
            "status_code": 304,
            "comparison": "strong" if strong else "weak",
            "current_weak": cur_weak,
            "candidates": ["*"],
        }

    candidates = [part.strip() for part in raw_inm.split(",") if part.strip()]
    if not candidates:
        raise ValueError("if_none_match must contain at least one ETag")

    matched = False
    for cand in candidates:
        cand_weak, cand_val = _parse_etag(cand)
        if strong:
            if not cur_weak and not cand_weak and cur_val == cand_val:
                matched = True
                break
        else:
            if cur_val == cand_val:
                matched = True
                break

    return {
        "matched": matched,
        "status_code": 304 if matched else 200,
        "comparison": "strong" if strong else "weak",
        "current_weak": cur_weak,
        "candidates": candidates,
    }
