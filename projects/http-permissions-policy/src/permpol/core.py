"""Core logic for building HTTP Permissions-Policy headers."""

from __future__ import annotations

from typing import Any

MODE_MAP = {
    "none": "()",
    "self": "(self)",
    "all": "*",
}


def build_permissions_policy(features: dict[str, str]) -> dict[str, Any]:
    """Build a Permissions-Policy header value from feature->mode mappings."""
    if not isinstance(features, dict) or not features:
        msg = "features must be a non-empty dict."
        raise ValueError(msg)

    parts: list[str] = []
    disabled_count = 0
    for feature in sorted(features):
        clean_feature = feature.strip().lower()
        mode = features[feature].strip().lower()
        if not clean_feature:
            continue
        if mode not in MODE_MAP:
            msg = f"Invalid mode '{mode}' for feature '{clean_feature}'. Choose from: none, self, all."
            raise ValueError(msg)
        if mode == "none":
            disabled_count += 1
        parts.append(f"{clean_feature}={MODE_MAP[mode]}")

    if not parts:
        msg = "features must contain at least one valid feature."
        raise ValueError(msg)

    return {
        "header": ", ".join(parts),
        "feature_count": len(parts),
        "disabled_count": disabled_count,
    }
