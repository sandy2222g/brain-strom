"""Pure stdlib glob translator."""

import fnmatch


def translate_glob(pattern: str) -> dict[str, str]:
    """Translate a glob pattern into a regular expression string."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    return {"glob": pattern, "regex": fnmatch.translate(pattern)}
