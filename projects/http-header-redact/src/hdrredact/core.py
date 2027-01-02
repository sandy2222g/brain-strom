"""Pure-stdlib HTTP sensitive header redactor."""

from __future__ import annotations

SENSITIVE_HEADERS = frozenset(
    {"authorization", "proxy-authorization", "cookie", "set-cookie", "x-api-key"}
)


def redact_headers(raw_headers: str, mask: str = "[REDACTED]") -> dict:
    """Mask sensitive HTTP header values case-insensitively."""
    out_lines: list[str] = []
    redacted_names: list[str] = []

    for line in raw_headers.splitlines():
        if ":" not in line:
            out_lines.append(line)
            continue
        name, _ = line.split(":", 1)
        lower_name = name.strip().lower()
        if lower_name in SENSITIVE_HEADERS:
            out_lines.append(f"{name}: {mask}")
            redacted_names.append(lower_name)
        else:
            out_lines.append(line)

    return {
        "output": "\n".join(out_lines),
        "redacted_names": redacted_names,
        "count": len(redacted_names),
    }
