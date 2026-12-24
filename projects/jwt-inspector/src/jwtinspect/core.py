from __future__ import annotations

import base64
import json


class JwtError(ValueError):
    """Invalid JWT format."""


def _b64json(segment: str) -> dict[str, object]:
    padded = segment + "=" * ((4 - len(segment) % 4) % 4)
    try:
        raw = base64.urlsafe_b64decode(padded.encode("ascii"))
        data = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as err:
        raise JwtError(f"invalid JWT segment: {err}") from err
    if not isinstance(data, dict):
        raise JwtError("JWT segment must decode to a JSON object")
    return data


def decode_jwt(token: str) -> dict[str, object]:
    parts = token.strip().split(".")
    if len(parts) != 3 or not all(parts[:2]):
        raise JwtError("token must have 3 dot-separated parts")
    return {"header": _b64json(parts[0]), "payload": _b64json(parts[1]), "has_signature": bool(parts[2])}
