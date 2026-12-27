"""Pure stdlib HTTP response header security auditor."""

from __future__ import annotations

RECOMMENDED_HEADERS = (
    "strict-transport-security",
    "content-security-policy",
    "x-content-type-options",
    "x-frame-options",
    "referrer-policy",
    "permissions-policy",
)

RISKY_HEADERS = (
    "server",
    "x-powered-by",
)


def _grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 60:
        return "C"
    if score >= 40:
        return "D"
    return "F"


def audit_headers(raw_headers: str) -> dict:
    """Parse raw HTTP headers and score security posture from 0 to 100."""
    parsed: dict[str, str] = {}
    for raw_line in raw_headers.splitlines():
        line = raw_line.strip()
        if not line or line.upper().startswith("HTTP/"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip().lower()
        if key:
            parsed[key] = value.strip()

    present = [h for h in RECOMMENDED_HEADERS if h in parsed]
    missing = [h for h in RECOMMENDED_HEADERS if h not in parsed]
    warnings = [
        f"{h}: {parsed[h]}"
        for h in RISKY_HEADERS
        if parsed.get(h)
    ]

    base_score = round(100 * len(present) / len(RECOMMENDED_HEADERS))
    score = max(0, base_score - 5 * len(warnings))
    return {
        "score": score,
        "grade": _grade(score),
        "present": present,
        "missing": missing,
        "warnings": warnings,
    }
