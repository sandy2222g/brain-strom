"""Pure stdlib line ending detector."""


def detect_line_endings(text: str) -> dict[str, int | str]:
    """Count CRLF, LF, and CR line endings and determine the dominant style."""
    crlf = text.count("\r\n")
    stripped = text.replace("\r\n", "")
    lf = stripped.count("\n")
    cr = stripped.count("\r")

    present = [
        name
        for name, count in (("crlf", crlf), ("lf", lf), ("cr", cr))
        if count > 0
    ]
    if not present:
        dominant = "none"
    elif len(present) == 1:
        dominant = present[0]
    else:
        dominant = "mixed"

    return {
        "crlf": crlf,
        "lf": lf,
        "cr": cr,
        "dominant": dominant,
    }
