"""Pure stdlib batch regex tester."""

from __future__ import annotations

import re


def test_batch(
    pattern: str,
    lines: list[str],
    ignore_case: bool = False,
    full_match: bool = False,
) -> dict:
    """Compile ``pattern`` and evaluate it against each line in ``lines``."""
    if not pattern:
        raise ValueError("pattern must not be empty")

    flags = re.IGNORECASE if ignore_case else 0
    try:
        compiled = re.compile(pattern, flags)
    except re.error as exc:
        raise ValueError(f"invalid regex pattern: {exc}") from exc

    matcher = compiled.fullmatch if full_match else compiled.search
    results: list[dict] = []
    matched_count = 0

    for line in lines:
        match = matcher(line)
        if match is not None:
            matched_count += 1
            results.append(
                {
                    "line": line,
                    "matched": True,
                    "match": match.group(0),
                    "groups": [g if g is not None else "" for g in match.groups()],
                }
            )
        else:
            results.append(
                {
                    "line": line,
                    "matched": False,
                    "match": None,
                    "groups": [],
                }
            )

    return {
        "pattern": pattern,
        "matched_count": matched_count,
        "total_count": len(lines),
        "results": results,
    }
