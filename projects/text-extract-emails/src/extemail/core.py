from __future__ import annotations

import re
from typing import Any

_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def extract_emails(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract email addresses from text, optionally deduplicating case-insensitively."""
    found = _EMAIL_RE.findall(text)
    emails: list[str] = []
    seen_emails: set[str] = set()

    for email in found:
        if unique:
            key = email.lower()
            if key in seen_emails:
                continue
            seen_emails.add(key)
        emails.append(email)

    domains: list[str] = []
    seen_domains: set[str] = set()
    for email in emails:
        domain = email.rsplit("@", 1)[1].lower()
        if domain not in seen_domains:
            seen_domains.add(domain)
            domains.append(domain)

    return {
        "emails": emails,
        "count": len(emails),
        "domains": domains,
    }
