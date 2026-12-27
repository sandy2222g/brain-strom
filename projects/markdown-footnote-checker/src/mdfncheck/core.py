"""Pure stdlib Markdown footnote reference/definition checker."""

from __future__ import annotations

import re

_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
_DEF_RE = re.compile(r"^\s*\[\^([^\]]+)\]:")
_REF_RE = re.compile(r"\[\^([^\]]+)\]")


def check_footnotes(markdown_text: str) -> dict:
    """Find missing and unused Markdown footnote definitions."""
    definitions: set[str] = set()
    references: set[str] = set()
    in_fence = False
    fence_marker = ""

    for line in markdown_text.splitlines():
        fence_match = _FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""
            continue
        if in_fence:
            continue

        def_match = _DEF_RE.match(line)
        if def_match:
            definitions.add(def_match.group(1).strip())
            rest = line[def_match.end() :]
            for ref in _REF_RE.findall(rest):
                references.add(ref.strip())
        else:
            for ref in _REF_RE.findall(line):
                references.add(ref.strip())

    missing = sorted(references - definitions)
    unused = sorted(definitions - references)
    return {
        "valid": not (missing or unused),
        "references": sorted(references),
        "definitions": sorted(definitions),
        "missing_definitions": missing,
        "unused_definitions": unused,
    }
