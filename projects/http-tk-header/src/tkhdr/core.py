"""Core logic for parsing W3C HTTP Tk (Tracking Status) headers."""

from __future__ import annotations

from typing import Any

TK_STATUS: dict[str, tuple[str, str]] = {
    "!": ("under construction", "Testing or not yet configured to report tracking status."),
    "?": ("dynamic", "Server determines tracking status dynamically per request."),
    "G": ("gateway", "Server acts as a gateway to third-party resources."),
    "N": ("not tracking", "Server does not track the user."),
    "T": ("tracking", "Server tracks the user."),
    "C": ("tracking with consent", "Server tracks the user with prior consent."),
    "P": ("potential consent", "Server will track only if consent is received."),
    "D": ("disregarding DNT", "Server is disregarding the user's DNT preference."),
    "U": ("updated", "Server has updated its tracking status since a prior request."),
    "X": ("none", "No tracking status value specified."),
}


def parse_tk(header: str) -> dict[str, Any]:
    """Parse a W3C HTTP Tk header code into its meaning."""
    if not isinstance(header, str) or not header.strip():
        msg = "Tk header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("tk:"):
        raw = raw.split(":", 1)[1].strip()
    if raw not in TK_STATUS:
        msg = f"Unknown Tk status code: {raw!r}."
        raise ValueError(msg)

    status, description = TK_STATUS[raw]
    return {"code": raw, "status": status, "description": description}
