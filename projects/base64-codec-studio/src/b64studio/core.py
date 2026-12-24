"""Pure stdlib Base64 / Base64URL / Hex encoder and decoder."""

from __future__ import annotations

import base64
import binascii

_VALID_MODES = {"encode", "decode"}
_VALID_CODECS = {"base64", "base64url", "hex"}


def _pad_b64(data: str) -> str:
    rem = len(data) % 4
    return data + ("=" * (4 - rem) if rem else "")


def transform_text(text: str, mode: str, codec: str = "base64") -> dict:
    """Encode or decode ``text`` using ``base64``, ``base64url``, or ``hex``."""
    if mode not in _VALID_MODES:
        raise ValueError(f"mode must be one of {sorted(_VALID_MODES)}")
    if codec not in _VALID_CODECS:
        raise ValueError(f"codec must be one of {sorted(_VALID_CODECS)}")

    if mode == "encode":
        raw_bytes = text.encode("utf-8")
        if codec == "base64":
            output = base64.b64encode(raw_bytes).decode("ascii")
        elif codec == "base64url":
            output = base64.urlsafe_b64encode(raw_bytes).decode("ascii")
        else:
            output = raw_bytes.hex()
        return {
            "output": output,
            "input_bytes": len(raw_bytes),
            "output_bytes": len(output.encode("utf-8")),
            "mode": mode,
            "codec": codec,
        }

    compact = text.strip()
    input_bytes = len(compact.encode("utf-8"))
    try:
        if codec == "base64":
            decoded = base64.b64decode(_pad_b64(compact), validate=True)
        elif codec == "base64url":
            decoded = base64.urlsafe_b64decode(_pad_b64(compact))
        else:
            decoded = bytes.fromhex(compact)
        output = decoded.decode("utf-8")
    except (binascii.Error, ValueError, UnicodeDecodeError) as exc:
        raise ValueError(f"invalid {codec} input: {exc}") from exc

    return {
        "output": output,
        "input_bytes": input_bytes,
        "output_bytes": len(decoded),
        "mode": mode,
        "codec": codec,
    }
