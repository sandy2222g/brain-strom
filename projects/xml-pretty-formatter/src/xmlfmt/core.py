"""Pure stdlib XML validator and pretty-printer."""

from __future__ import annotations

import xml.etree.ElementTree as ET


def format_xml(raw_xml: str, indent: int = 2) -> dict:
    """Parse, validate, and pretty-print an XML document."""
    if isinstance(indent, bool) or not isinstance(indent, int) or indent < 1 or indent > 8:
        raise ValueError("indent must be an integer between 1 and 8")
    if not raw_xml.strip():
        raise ValueError("raw_xml must not be empty")

    try:
        root = ET.fromstring(raw_xml)
    except ET.ParseError as exc:
        raise ValueError(f"invalid XML: {exc}") from exc

    element_count = sum(1 for _ in root.iter())
    ET.indent(root, space=" " * indent)
    output = ET.tostring(root, encoding="unicode")
    return {
        "output": output,
        "root_tag": root.tag,
        "element_count": element_count,
    }
