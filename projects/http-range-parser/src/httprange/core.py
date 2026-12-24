"""Pure stdlib HTTP Range header parser."""

from __future__ import annotations


def parse_range_header(header: str, total_size: int) -> dict:
    """Parse an HTTP ``bytes=`` Range header against ``total_size``."""
    if isinstance(total_size, bool) or not isinstance(total_size, int) or total_size < 1:
        raise ValueError("total_size must be an integer >= 1")

    raw = header.strip()
    if raw.lower().startswith("range:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw.lower().startswith("bytes="):
        raise ValueError("header must start with 'bytes='")

    spec_list = raw[6:].strip()
    if not spec_list:
        raise ValueError("range specification must not be empty")

    ranges: list[dict[str, int]] = []
    for part in spec_list.split(","):
        token = part.strip()
        if "-" not in token:
            raise ValueError(f"invalid byte range: {token!r}")
        start_str, end_str = token.split("-", 1)
        start_str = start_str.strip()
        end_str = end_str.strip()

        if start_str == "" and end_str == "":
            raise ValueError(f"invalid byte range: {token!r}")

        if start_str == "":
            if not end_str.isdigit():
                raise ValueError(f"invalid suffix length: {token!r}")
            suffix = int(end_str)
            if suffix < 1:
                raise ValueError(f"suffix length must be >= 1: {token!r}")
            start = max(0, total_size - suffix)
            end = total_size - 1
        elif end_str == "":
            if not start_str.isdigit():
                raise ValueError(f"invalid start byte: {token!r}")
            start = int(start_str)
            end = total_size - 1
        else:
            if not start_str.isdigit() or not end_str.isdigit():
                raise ValueError(f"invalid byte range: {token!r}")
            start = int(start_str)
            end = min(int(end_str), total_size - 1)

        if start >= total_size or start > end:
            raise ValueError(f"unsatisfiable range: {token!r}")

        ranges.append({"start": start, "end": end, "length": end - start + 1})

    total_bytes = sum(r["length"] for r in ranges)
    content_range = (
        f"bytes {ranges[0]['start']}-{ranges[0]['end']}/{total_size}"
        if len(ranges) == 1
        else None
    )
    return {
        "total_size": total_size,
        "ranges": ranges,
        "total_bytes": total_bytes,
        "content_range": content_range,
    }
