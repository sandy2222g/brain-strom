from __future__ import annotations

import re
import uuid
from typing import Any

_UUID_RE = re.compile(
    r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"
)


def extract_uuids(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract and validate canonical UUID strings from text."""
    uuids: list[str] = []
    seen: set[str] = set()

    for candidate in _UUID_RE.findall(text):
        try:
            normalized = str(uuid.UUID(candidate))
        except ValueError:
            continue
        if unique:
            if normalized in seen:
                continue
            seen.add(normalized)
        uuids.append(normalized)

    return {"uuids": uuids, "count": len(uuids)}
