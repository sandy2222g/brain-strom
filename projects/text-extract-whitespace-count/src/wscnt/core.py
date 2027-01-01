from __future__ import annotations


def count_whitespace(text: str) -> dict[str, int]:
    """Count spaces, tabs, newlines, and carriage returns in text."""
    spaces = text.count(" ")
    tabs = text.count("\t")
    newlines = text.count("\n")
    carriage_returns = text.count("\r")
    total = spaces + tabs + newlines + carriage_returns
    return {
        "total": total,
        "spaces": spaces,
        "tabs": tabs,
        "newlines": newlines,
        "carriage_returns": carriage_returns,
    }
