"""Pure stdlib MIME type lookup helper."""

from __future__ import annotations

import mimetypes

_COMMON_TYPES = {
    ".json": "application/json",
    ".js": "text/javascript",
    ".css": "text/css",
    ".html": "text/html",
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".pdf": "application/pdf",
    ".webp": "image/webp",
    ".wasm": "application/wasm",
    ".csv": "text/csv",
    ".txt": "text/plain",
    ".md": "text/markdown",
}

for _ext, _mime in _COMMON_TYPES.items():
    mimetypes.add_type(_mime, _ext)


def by_filename(filename: str) -> dict:
    """Guess the MIME type and encoding for a filename or extension."""
    query = filename.strip()
    if not query:
        raise ValueError("filename must not be empty")

    target = f"file{query}" if query.startswith(".") else query
    mime_type, encoding = mimetypes.guess_type(target)
    return {
        "query": query,
        "mime_type": mime_type,
        "encoding": encoding,
        "found": mime_type is not None,
    }


def by_mime(mime_type: str) -> dict:
    """Return known file extensions for a MIME type."""
    norm = mime_type.strip().lower()
    if not norm:
        raise ValueError("mime_type must not be empty")

    extensions = sorted(set(mimetypes.guess_all_extensions(norm)))
    return {
        "mime_type": norm,
        "extensions": extensions,
        "found": bool(extensions),
    }
