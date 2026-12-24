"""Pure stdlib HTTP Basic Auth encoder and decoder."""

from __future__ import annotations

import base64
import binascii


def encode_basic(username: str, password: str) -> dict:
    """Encode ``username`` and ``password`` into an HTTP Basic auth header."""
    if ":" in username:
        raise ValueError("username must not contain ':'")
    raw = f"{username}:{password}".encode("utf-8")
    token = base64.b64encode(raw).decode("ascii")
    header = f"Authorization: Basic {token}"
    return {
        "token": token,
        "header": header,
        "curl_flag": f'-H "{header}"',
    }


def decode_basic(header_or_token: str) -> dict:
    """Decode a Basic auth header, ``Basic <token>``, or raw base64 token."""
    text = header_or_token.strip()
    if not text:
        raise ValueError("header or token must not be empty")

    if text.lower().startswith("authorization:"):
        text = text.split(":", 1)[1].strip()
    if text.lower().startswith("basic "):
        text = text[6:].strip()

    try:
        decoded = base64.b64decode(text, validate=True).decode("utf-8")
    except (binascii.Error, ValueError, UnicodeDecodeError) as exc:
        raise ValueError(f"invalid base64 token: {exc}") from exc

    if ":" not in decoded:
        raise ValueError("decoded token must contain ':' separator")
    username, password = decoded.split(":", 1)
    return {
        "username": username,
        "password": password,
        "token": text,
    }
