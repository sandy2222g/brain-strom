"""Pure-stdlib HTTP header value whitespace trimmer."""

from __future__ import annotations


def trim_header_values(raw_headers: str) -> dict:
    """Normalize whitespace around ':' and collapse internal whitespace runs in values."""
    out_lines: list[str] = []
    changed = 0

    for line in raw_headers.splitlines():
        if ":" not in line:
            out_lines.append(line)
            continue
        name, value = line.split(":", 1)
        clean_name = name.strip()
        clean_value = " ".join(value.split())
        new_line = f"{clean_name}: {clean_value}" if clean_value else f"{clean_name}:"
        if new_line != line:
            changed += 1
        out_lines.append(new_line)

    return {"output": "\n".join(out_lines), "changed_lines": changed}
