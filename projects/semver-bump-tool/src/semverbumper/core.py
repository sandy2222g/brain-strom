"""Pure stdlib semantic version bumper."""

from __future__ import annotations

import re

_SEMVER_RE = re.compile(
    r"^v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?(?:\+([0-9A-Za-z.-]+))?$"
)
_PRE_NUM_RE = re.compile(r"^(.*?)(\d+)$")
_VALID_PARTS = {"major", "minor", "patch", "prerelease", "release"}


def bump_version(
    version: str,
    part: str,
    pre: str | None = None,
    build: str | None = None,
) -> dict:
    """Parse ``version`` and bump the requested semver ``part``."""
    if part not in _VALID_PARTS:
        raise ValueError(f"part must be one of {sorted(_VALID_PARTS)}")

    raw = version.strip()
    match = _SEMVER_RE.match(raw)
    if not match:
        raise ValueError(f"invalid semantic version: {version!r}")

    major, minor, patch = int(match.group(1)), int(match.group(2)), int(match.group(3))
    cur_pre = match.group(4)
    new_pre: str | None = None
    new_build: str | None = build.strip() if build and build.strip() else None

    if part == "major":
        major, minor, patch = major + 1, 0, 0
    elif part == "minor":
        minor, patch = minor + 1, 0
    elif part == "patch":
        patch += 1
    elif part == "prerelease":
        if cur_pre:
            num_match = _PRE_NUM_RE.match(cur_pre)
            if num_match:
                new_pre = f"{num_match.group(1)}{int(num_match.group(2)) + 1}"
            else:
                new_pre = f"{cur_pre}.1"
        else:
            new_pre = pre.strip() if pre and pre.strip() else "alpha.1"
    elif part == "release":
        new_pre = None
        new_build = None

    next_ver = f"{major}.{minor}.{patch}"
    if new_pre:
        next_ver += f"-{new_pre}"
    if new_build:
        next_ver += f"+{new_build}"

    return {
        "previous": raw,
        "next": next_ver,
        "tag": f"v{next_ver}",
        "major": major,
        "minor": minor,
        "patch": patch,
        "prerelease": new_pre,
        "build": new_build,
    }
