"""Pure stdlib line ending detector and normalizer."""

from __future__ import annotations

_EOLS = {
    "lf": "\n",
    "crlf": "\r\n",
    "cr": "\r",
}


def normalize_text(
    text: str,
    target_eol: str = "lf",
    trim_trailing: bool = False,
    ensure_final_newline: bool = False,
) -> dict:
    """Detect line endings in ``text`` and normalize them to ``target_eol``."""
    eol_key = target_eol.strip().lower()
    if eol_key not in _EOLS:
        raise ValueError(f"target_eol must be one of {sorted(_EOLS)}")

    crlf_count = text.count("\r\n")
    without_crlf = text.replace("\r\n", "")
    lf_count = without_crlf.count("\n")
    cr_count = without_crlf.count("\r")

    present = [
        name
        for name, count in (("crlf", crlf_count), ("lf", lf_count), ("cr", cr_count))
        if count > 0
    ]
    if not present:
        detected = "none"
    elif len(present) == 1:
        detected = present[0]
    else:
        detected = "mixed"

    canonical = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = canonical.split("\n")
    if trim_trailing:
        lines = [line.rstrip(" \t") for line in lines]

    eol = _EOLS[eol_key]
    output = eol.join(lines)
    if ensure_final_newline and output and not output.endswith(eol):
        output += eol

    line_count = len(canonical.splitlines()) if canonical else 0
    return {
        "output": output,
        "detected": detected,
        "crlf_count": crlf_count,
        "lf_count": lf_count,
        "cr_count": cr_count,
        "line_count": line_count,
    }
