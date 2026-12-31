from __future__ import annotations

import random


def shuffle_lines(
    text: str,
    seed: int | None = None,
    drop_blank: bool = True,
) -> dict[str, str | int | None]:
    """Shuffle lines of text, optionally with a deterministic seed and blank-line removal."""
    if not text:
        return {"output": "", "line_count": 0, "seed": seed}

    lines = text.splitlines()
    if drop_blank:
        lines = [line for line in lines if line.strip()]

    rng = random.Random(seed)
    rng.shuffle(lines)

    return {
        "output": "\n".join(lines),
        "line_count": len(lines),
        "seed": seed,
    }
