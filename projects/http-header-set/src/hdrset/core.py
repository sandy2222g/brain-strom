"""Pure-stdlib HTTP header setter/replacer."""

from __future__ import annotations


def set_header(raw_headers: str, name: str, value: str) -> dict:
    """Replace an existing header matching name case-insensitively or append it."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("name must not be empty")
    target = clean_name.lower()

    out_lines: list[str] = []
    replaced = False
    for line in raw_headers.splitlines():
        if not line.strip():
            continue
        if ":" in line and line.split(":", 1)[0].strip().lower() == target:
            if not replaced:
                out_lines.append(f"{clean_name}: {value}")
                replaced = True
        else:
            out_lines.append(line)

    if not replaced:
        out_lines.append(f"{clean_name}: {value}")

    return {"output": "\n".join(out_lines), "replaced": replaced, "count": len(out_lines)}
