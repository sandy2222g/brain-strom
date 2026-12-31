from __future__ import annotations

import re
from typing import Any

_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def group_emails_by_domain(text: str) -> dict[str, Any]:
    """Extract unique lowercased emails from text and group them by sorted domain."""
    grouped: dict[str, set[str]] = {}
    for raw in _EMAIL_RE.findall(text):
        email = raw.lower()
        domain = email.rsplit("@", 1)[1]
        grouped.setdefault(domain, set()).add(email)

    domains = {domain: sorted(addrs) for domain, addrs in sorted(grouped.items())}
    email_count = sum(len(addrs) for addrs in domains.values())
    return {
        "domains": domains,
        "domain_count": len(domains),
        "email_count": email_count,
    }
