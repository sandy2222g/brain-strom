"""Core logic for building HTTP Warning headers."""

from __future__ import annotations

from typing import Any

VALID_CODES = {
    110: "Response is Stale",
    111: "Revalidation Failed",
    112: "Disconnected Operation",
    113: "Heuristic Expiration",
    199: "Miscellaneous Warning",
    214: "Transformation Applied",
    299: "Miscellaneous Persistent Warning",
}


def build_warning(
    code: int,
    agent: str,
    text: str,
    date_http: str | None = None,
) -> dict[str, Any]:
    """Build an RFC 7234 HTTP Warning header value."""
    if isinstance(code, bool) or not isinstance(code, int) or code not in VALID_CODES:
        msg = f"Unsupported HTTP Warning code: {code}. Choose from: {sorted(VALID_CODES)}."
        raise ValueError(msg)
    clean_agent = agent.strip() if isinstance(agent, str) else ""
    if not clean_agent:
        msg = "agent must be a non-empty string."
        raise ValueError(msg)
    clean_text = text.strip() if isinstance(text, str) else ""
    if not clean_text:
        msg = "text must be a non-empty string."
        raise ValueError(msg)

    escaped_text = clean_text.replace("\\", "\\\\").replace('"', '\\"')
    header = f'{code} {clean_agent} "{escaped_text}"'
    if date_http and date_http.strip():
        header = f'{header} "{date_http.strip()}"'
    return {
        "header": header,
        "code": code,
        "warn_text": clean_text,
    }
