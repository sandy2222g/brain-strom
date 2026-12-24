"""Pure stdlib raw email header parser."""

from __future__ import annotations

from email.parser import HeaderParser


def _unfold(value: str | None) -> str | None:
    if value is None:
        return None
    return " ".join(value.split())


def parse_email_headers(raw_headers: str) -> dict:
    """Parse raw RFC 5322 headers into structured metadata."""
    if not raw_headers.strip():
        raise ValueError("raw_headers must not be empty")

    msg = HeaderParser().parsestr(raw_headers)
    items = msg.items()
    received_hops = [_unfold(v) or "" for v in msg.get_all("Received", [])]
    auth_results = [_unfold(v) or "" for v in msg.get_all("Authentication-Results", [])]
    header_names = sorted({name.lower() for name, _ in items})

    return {
        "from": _unfold(msg.get("From")),
        "to": _unfold(msg.get("To")),
        "subject": _unfold(msg.get("Subject")),
        "date": _unfold(msg.get("Date")),
        "message_id": _unfold(msg.get("Message-ID")),
        "reply_to": _unfold(msg.get("Reply-To")),
        "received_hops": received_hops,
        "authentication_results": auth_results,
        "header_count": len(items),
        "header_names": header_names,
    }
