"""Lightweight pure-stdlib JSON Schema validator."""

from __future__ import annotations

from typing import Any


def _matches_type(data: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(data, dict)
    if expected == "array":
        return isinstance(data, list)
    if expected == "string":
        return isinstance(data, str)
    if expected == "integer":
        return isinstance(data, int) and not isinstance(data, bool)
    if expected == "number":
        return isinstance(data, (int, float)) and not isinstance(data, bool)
    if expected == "boolean":
        return isinstance(data, bool)
    if expected == "null":
        return data is None
    return False


def validate_instance(
    data: Any,
    schema: dict[str, Any],
    path: str = "$",
) -> list[str]:
    """Validate ``data`` against a subset of JSON Schema and return error messages."""
    errors: list[str] = []

    expected_type = schema.get("type")
    if isinstance(expected_type, str) and not _matches_type(data, expected_type):
        errors.append(f"{path}: expected type {expected_type!r}")
        return errors

    if "enum" in schema and data not in schema["enum"]:
        errors.append(f"{path}: value {data!r} not in enum {schema['enum']!r}")

    if isinstance(data, str):
        if "minLength" in schema and len(data) < schema["minLength"]:
            errors.append(f"{path}: length {len(data)} < minLength {schema['minLength']}")
        if "maxLength" in schema and len(data) > schema["maxLength"]:
            errors.append(f"{path}: length {len(data)} > maxLength {schema['maxLength']}")

    if isinstance(data, (int, float)) and not isinstance(data, bool):
        if "minimum" in schema and data < schema["minimum"]:
            errors.append(f"{path}: {data} < minimum {schema['minimum']}")
        if "maximum" in schema and data > schema["maximum"]:
            errors.append(f"{path}: {data} > maximum {schema['maximum']}")

    if isinstance(data, dict):
        for req in schema.get("required", []):
            if req not in data:
                errors.append(f"{path}: missing required property {req!r}")
        props = schema.get("properties", {})
        if isinstance(props, dict):
            for key, subschema in props.items():
                if key in data and isinstance(subschema, dict):
                    errors.extend(validate_instance(data[key], subschema, f"{path}.{key}"))

    if isinstance(data, list) and isinstance(schema.get("items"), dict):
        item_schema = schema["items"]
        for idx, item in enumerate(data):
            errors.extend(validate_instance(item, item_schema, f"{path}[{idx}]"))

    return errors
