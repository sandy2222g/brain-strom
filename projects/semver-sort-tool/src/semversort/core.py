"""Pure stdlib semantic version sorter."""

from __future__ import annotations

import re

_SEMVER_RE = re.compile(
    r"^v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?$"
)


def _pre_key(pre: str | None) -> tuple:
    # Release (no prerelease) sorts after any prerelease.
    if not pre:
        return (1, ())
    tokens = []
    for part in pre.split("."):
        if part.isdigit():
            tokens.append((0, int(part), ""))
        else:
            tokens.append((1, 0, part))
    return (0, tuple(tokens))


def sort_versions(
    versions: list[str],
    descending: bool = False,
    unique: bool = False,
) -> dict:
    """Sort valid SemVer strings by precedence and collect invalid entries."""
    parsed: list[tuple[tuple, str]] = []
    invalid: list[str] = []
    seen: set[str] = set()

    for raw_item in versions:
        item = raw_item.strip()
        if not item:
            continue
        match = _SEMVER_RE.match(item)
        if not match:
            invalid.append(item)
            continue
        if unique and item in seen:
            continue
        seen.add(item)
        major, minor, patch = int(match.group(1)), int(match.group(2)), int(match.group(3))
        pre = match.group(4)
        key = (major, minor, patch, _pre_key(pre))
        parsed.append((key, item))

    parsed.sort(key=lambda pair: pair[0], reverse=descending)
    ordered = [item for _, item in parsed]
    if ordered:
        oldest = ordered[-1] if descending else ordered[0]
        latest = ordered[0] if descending else ordered[-1]
    else:
        oldest = None
        latest = None

    return {
        "sorted": ordered,
        "latest": latest,
        "oldest": oldest,
        "invalid": invalid,
        "count": len(ordered),
    }
