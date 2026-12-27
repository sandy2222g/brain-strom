"""Pure stdlib INI config validator and linter."""

from __future__ import annotations

import configparser


def lint_ini(raw_text: str) -> dict:
    """Validate and lint INI text with strict duplicate option/section checks."""
    if not raw_text.strip():
        raise ValueError("raw_text must not be empty")

    parser = configparser.ConfigParser(strict=True, interpolation=None)
    try:
        parser.read_string(raw_text)
    except configparser.Error as exc:
        return {
            "valid": False,
            "error": str(exc),
            "sections": [],
            "warnings": [],
            "data": {},
        }

    warnings: list[str] = []
    data: dict[str, dict[str, str]] = {}
    sections = parser.sections()
    for section in sections:
        items = dict(parser.items(section))
        data[section] = items
        if not items:
            warnings.append(f"section [{section}] is empty")
        for key, value in items.items():
            if value == "":
                warnings.append(f"key '{section}.{key}' has an empty value")

    return {
        "valid": True,
        "error": None,
        "sections": sections,
        "warnings": warnings,
        "data": data,
    }
