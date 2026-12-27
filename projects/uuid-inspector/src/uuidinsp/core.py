"""Pure stdlib UUID inspector and UUIDv4 batch generator."""

from __future__ import annotations

import uuid


def inspect_uuid(raw: str) -> dict:
    """Parse ``raw`` as a UUID and return its normalized representations and metadata."""
    text = raw.strip()
    if not text:
        raise ValueError("UUID string must not be empty")
    parsed = uuid.UUID(text)
    return {
        "canonical": str(parsed),
        "hex": parsed.hex,
        "urn": parsed.urn,
        "int": str(parsed.int),
        "version": parsed.version,
        "variant": parsed.variant,
        "is_nil": parsed.int == 0,
    }


def generate_uuids(count: int = 5) -> list[str]:
    """Generate ``count`` UUIDv4 strings (1 <= count <= 100)."""
    if isinstance(count, bool) or not isinstance(count, int) or count < 1 or count > 100:
        raise ValueError("count must be an integer between 1 and 100")
    return [str(uuid.uuid4()) for _ in range(count)]
