"""Pure stdlib Base64 validator."""

import base64
import binascii


def is_valid_base64(
    text: str,
    urlsafe: bool = False,
) -> dict[str, bool | int | str | None]:
    """Validate whether text is valid standard or URL-safe Base64."""
    decoder = base64.urlsafe_b64decode if urlsafe else base64.b64decode
    try:
        raw = decoder(text.encode("ascii"), validate=True)
    except (binascii.Error, ValueError, UnicodeEncodeError) as exc:
        return {"valid": False, "decoded_bytes": None, "error": str(exc)}
    return {"valid": True, "decoded_bytes": len(raw), "error": None}
