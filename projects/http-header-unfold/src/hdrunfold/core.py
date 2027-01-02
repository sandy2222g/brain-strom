"""Pure-stdlib HTTP obs-fold header unfolder."""

from __future__ import annotations


def unfold_headers(raw_headers: str) -> dict:
    """Join RFC 7230 obs-fold continuation lines onto the previous header line."""
    out_lines: list[str] = []
    folded = 0

    for line in raw_headers.splitlines():
        if out_lines and line.startswith((" ", "\t")):
            out_lines[-1] = f"{out_lines[-1].rstrip()} {line.strip()}"
            folded += 1
        else:
            out_lines.append(line)

    return {"output": "\n".join(out_lines), "folded_lines": folded}
