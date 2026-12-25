from __future__ import annotations


def reverse_text(text: str, mode: str = "chars") -> dict[str, str | int]:
    """Reverse text by characters, words, or lines."""
    if mode == "chars":
        output = text[::-1]
    elif mode == "words":
        output = " ".join(reversed(text.split()))
    elif mode == "lines":
        output = "\n".join(reversed(text.splitlines()))
    else:
        raise ValueError(f"Unsupported mode: {mode!r}. Expected 'chars', 'words', or 'lines'.")

    return {
        "output": output,
        "mode": mode,
        "length": len(output),
    }
