"""Pure stdlib regex replacer."""

import re


def regex_replace(
    text: str,
    pattern: str,
    replacement: str = "",
    ignore_case: bool = False,
) -> dict[str, str | int]:
    """Replace regex matches in text and report replacement count."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    flags = re.IGNORECASE if ignore_case else 0
    try:
        compiled = re.compile(pattern, flags)
    except re.error as exc:
        raise ValueError(f"invalid regex pattern: {exc}") from exc

    output, count = compiled.subn(replacement, text)
    return {"output": output, "replacements": count}
