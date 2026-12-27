from __future__ import annotations

import re


class SemverError(ValueError):
    """Invalid version or range."""


def parse_semver(v: str) -> tuple[int, int, int]:
    m = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", v.strip())
    if not m:
        raise SemverError(f"invalid semver: {v!r}")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def satisfies(version: str, spec: str) -> dict[str, object]:
    ver = parse_semver(version)
    tokens = [t for t in spec.strip().split() if t]
    if not tokens:
        raise SemverError("range spec must not be empty")
    checks = []
    for tok in tokens:
        m = re.fullmatch(r"(>=|<=|==|>|<)(.+)", tok)
        if not m:
            raise SemverError(f"bad comparator: {tok!r}")
        op, target_s = m.group(1), m.group(2)
        target = parse_semver(target_s)
        ok = {
            ">=": ver >= target,
            "<=": ver <= target,
            "==": ver == target,
            ">": ver > target,
            "<": ver < target,
        }[op]
        checks.append({"comparator": tok, "passed": ok})
    return {"version": version.strip(), "matches": all(ch["passed"] for ch in checks), "checks": checks}
