"""Pure stdlib .env.example template generator."""

from __future__ import annotations


def generate_template(env_text: str, placeholder: str = "") -> dict:
    """Strip values from ``KEY=VALUE`` lines while preserving structure."""
    out_lines: list[str] = []
    keys: list[str] = []
    comment_count = 0

    for raw_line in env_text.splitlines():
        stripped = raw_line.strip()
        if not stripped:
            out_lines.append("")
            continue
        if stripped.startswith("#"):
            comment_count += 1
            out_lines.append(raw_line)
            continue
        if "=" not in raw_line:
            out_lines.append(raw_line)
            continue

        prefix = ""
        rest = raw_line.lstrip()
        if rest.startswith("export "):
            prefix = "export "
            rest = rest[len("export ") :].lstrip()

        key, _ = rest.split("=", 1)
        clean_key = key.strip()
        if not clean_key:
            out_lines.append(raw_line)
            continue

        keys.append(clean_key)
        out_lines.append(f"{prefix}{clean_key}={placeholder}")

    return {
        "template": "\n".join(out_lines),
        "key_count": len(keys),
        "keys": keys,
        "comment_count": comment_count,
    }
