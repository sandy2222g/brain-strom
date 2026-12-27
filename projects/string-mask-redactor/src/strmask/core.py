"""Pure stdlib sensitive-string redactor."""

from __future__ import annotations

import re

_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
_TOKEN_RE = re.compile(
    r"\b(?:sk-[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{8,})\b|(?i:\bBearer\s+)[A-Za-z0-9._\-]{8,}"
)


def redact_text(
    text: str,
    mask_emails: bool = True,
    mask_ips: bool = True,
    mask_tokens: bool = True,
) -> dict:
    """Redact emails, IPv4 addresses, and common secret tokens from ``text``."""
    out = text
    email_count = 0
    ip_count = 0
    token_count = 0

    if mask_tokens:
        out, token_count = _TOKEN_RE.subn("[TOKEN]", out)
    if mask_emails:
        out, email_count = _EMAIL_RE.subn("[EMAIL]", out)
    if mask_ips:
        out, ip_count = _IPV4_RE.subn("[IP]", out)

    counts = {
        "emails": email_count,
        "ips": ip_count,
        "tokens": token_count,
    }
    return {
        "redacted": out,
        "counts": counts,
        "total_redactions": email_count + ip_count + token_count,
    }
