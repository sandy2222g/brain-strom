"""Core logic for building HTTP Content-Security-Policy headers."""

from __future__ import annotations

from typing import Any


def build_csp(
    directives: dict[str, list[str]],
    report_only: bool = False,
) -> dict[str, Any]:
    """Build a CSP header value and report warnings for risky sources."""
    if not isinstance(directives, dict) or not directives:
        msg = "directives must be a non-empty dict."
        raise ValueError(msg)

    keys = sorted(directives.keys())
    if "default-src" in keys:
        keys.remove("default-src")
        keys.insert(0, "default-src")

    parts: list[str] = []
    warnings: list[str] = []
    for name in keys:
        clean_name = name.strip().lower()
        sources = [s.strip() for s in directives[name] if s.strip()]
        if not clean_name:
            continue
        if sources:
            parts.append(f"{clean_name} {' '.join(sources)}")
        else:
            parts.append(clean_name)
        for src in sources:
            if src == "'unsafe-inline'":
                warnings.append(f"{clean_name} allows 'unsafe-inline', which weakens XSS protection.")
            elif src == "'unsafe-eval'":
                warnings.append(f"{clean_name} allows 'unsafe-eval', which enables dynamic code execution.")
            elif src == "*":
                warnings.append(f"{clean_name} uses wildcard '*', allowing any origin.")

    if not parts:
        msg = "directives must contain at least one valid directive."
        raise ValueError(msg)

    header_name = (
        "Content-Security-Policy-Report-Only"
        if report_only
        else "Content-Security-Policy"
    )
    header_value = "; ".join(parts)
    return {
        "header_name": header_name,
        "header_value": header_value,
        "full_header": f"{header_name}: {header_value}",
        "warnings": warnings,
    }
