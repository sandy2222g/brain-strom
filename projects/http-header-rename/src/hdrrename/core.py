"""Pure-stdlib HTTP header renamer."""

from __future__ import annotations


def rename_header(raw_headers: str, old_name: str, new_name: str) -> dict:
    """Rename HTTP header lines matching old_name case-insensitively to new_name."""
    clean_old = old_name.strip().lower()
    clean_new = new_name.strip()
    if not clean_old:
        raise ValueError("old_name must not be empty")
    if not clean_new:
        raise ValueError("new_name must not be empty")

    out_lines: list[str] = []
    renamed = 0
    for line in raw_headers.splitlines():
        if ":" in line:
            name, value = line.split(":", 1)
            if name.strip().lower() == clean_old:
                out_lines.append(f"{clean_new}:{value}")
                renamed += 1
                continue
        out_lines.append(line)

    return {"output": "\n".join(out_lines), "renamed_count": renamed}
