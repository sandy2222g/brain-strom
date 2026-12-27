"""Pure stdlib .gitignore composer with built-in templates."""

from __future__ import annotations

TEMPLATES: dict[str, list[str]] = {
    "python": [
        "__pycache__/",
        "*.py[cod]",
        ".venv/",
        "venv/",
        ".pytest_cache/",
        ".ruff_cache/",
        "dist/",
        "build/",
        "*.egg-info/",
    ],
    "node": [
        "node_modules/",
        "dist/",
        "build/",
        ".env",
        "npm-debug.log*",
        "yarn-error.log*",
    ],
    "go": [
        "bin/",
        "*.exe",
        "*.test",
        "coverage.out",
        ".env",
    ],
    "rust": [
        "target/",
        "Cargo.lock",
        "*.rs.bk",
    ],
    "macos": [
        ".DS_Store",
        ".AppleDouble",
        ".LSOverride",
    ],
    "windows": [
        "Thumbs.db",
        "ehthumbs.db",
        "Desktop.ini",
    ],
    "vscode": [
        ".vscode/",
        "*.code-workspace",
    ],
    "jetbrains": [
        ".idea/",
        "*.iml",
    ],
}


def build_gitignore(
    templates: list[str],
    extra_lines: list[str] | None = None,
) -> dict:
    """Build a deduplicated .gitignore file from selected templates and extra lines."""
    extras = [line.strip() for line in (extra_lines or []) if line.strip()]
    selected: list[str] = []
    for name in templates:
        key = name.strip().lower()
        if key not in TEMPLATES:
            raise ValueError(f"unknown template: {name!r}")
        if key not in selected:
            selected.append(key)

    if not selected and not extras:
        raise ValueError("select at least one template or provide extra rules")

    seen_rules: set[str] = set()
    sections: list[str] = []
    rule_count = 0

    for key in selected:
        lines = [f"# === {key} ==="]
        for pattern in TEMPLATES[key]:
            if pattern in seen_rules:
                continue
            seen_rules.add(pattern)
            lines.append(pattern)
            rule_count += 1
        sections.append("\n".join(lines))

    if extras:
        lines = ["# === custom ==="]
        for pattern in extras:
            if not pattern.startswith("#") and pattern in seen_rules:
                continue
            if not pattern.startswith("#"):
                seen_rules.add(pattern)
                rule_count += 1
            lines.append(pattern)
        sections.append("\n".join(lines))

    return {
        "content": "\n\n".join(sections) + "\n",
        "templates": selected,
        "rule_count": rule_count,
    }
