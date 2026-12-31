"""Core logic for building COEP, COOP, and CORP isolation headers."""

from __future__ import annotations

from typing import Any

VALID_COEP = {"unsafe-none", "require-corp", "credentialless"}
VALID_COOP = {"unsafe-none", "same-origin-allow-popups", "same-origin"}
VALID_CORP = {"same-site", "same-origin", "cross-origin"}


def build_isolation_headers(
    coep: str = "require-corp",
    coop: str = "same-origin",
    corp: str = "same-origin",
) -> dict[str, Any]:
    """Build cross-origin isolation headers and report isolation eligibility."""
    coep_val = coep.strip().lower()
    coop_val = coop.strip().lower()
    corp_val = corp.strip().lower()

    if coep_val not in VALID_COEP:
        msg = f"Invalid COEP value: {coep!r}. Choose from: {sorted(VALID_COEP)}."
        raise ValueError(msg)
    if coop_val not in VALID_COOP:
        msg = f"Invalid COOP value: {coop!r}. Choose from: {sorted(VALID_COOP)}."
        raise ValueError(msg)
    if corp_val not in VALID_CORP:
        msg = f"Invalid CORP value: {corp!r}. Choose from: {sorted(VALID_CORP)}."
        raise ValueError(msg)

    isolated = coop_val == "same-origin" and coep_val in {"require-corp", "credentialless"}
    return {
        "headers": {
            "Cross-Origin-Embedder-Policy": coep_val,
            "Cross-Origin-Opener-Policy": coop_val,
            "Cross-Origin-Resource-Policy": corp_val,
        },
        "cross_origin_isolated": isolated,
    }
