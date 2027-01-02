from __future__ import annotations

from typing import Any

_BOM = "\ufeff"


def check_bom(text: str) -> dict[str, Any]:
    """Detect leading and embedded U+FEFF BOM characters and return stripped text."""
    return {
        "has_leading_bom": text.startswith(_BOM),
        "bom_count": text.count(_BOM),
        "stripped": text.replace(_BOM, ""),
    }
