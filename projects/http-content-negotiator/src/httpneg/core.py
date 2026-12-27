"""Pure stdlib HTTP Accept header content negotiator."""

from __future__ import annotations


def _specificity(media_range: str) -> int:
    if media_range == "*/*":
        return 0
    if media_range.endswith("/*"):
        return 1
    return 2


def _matches(media_range: str, candidate: str) -> bool:
    if media_range == "*/*":
        return True
    if "/" not in media_range or "/" not in candidate:
        return False
    r_type, r_sub = media_range.split("/", 1)
    c_type, c_sub = candidate.split("/", 1)
    if r_type != c_type:
        return False
    return r_sub == "*" or r_sub == c_sub


def negotiate_media(accept_header: str, available: list[str]) -> dict:
    """Select the best matching media type from ``available`` for ``accept_header``."""
    avail_clean = [m.strip().lower() for m in available if m and m.strip()]
    if not avail_clean:
        raise ValueError("available must contain at least one media type")

    raw = accept_header.strip()
    if raw.lower().startswith("accept:"):
        raw = raw.split(":", 1)[1].strip()

    parsed_accept: list[dict] = []
    if raw:
        for part in raw.split(","):
            token = part.strip()
            if not token:
                continue
            pieces = [p.strip() for p in token.split(";")]
            media_range = pieces[0].lower()
            q = 1.0
            for param in pieces[1:]:
                if param.lower().startswith("q="):
                    try:
                        q = float(param.split("=", 1)[1].strip())
                    except ValueError as exc:
                        raise ValueError(f"invalid q value in {token!r}") from exc
                    if q < 0.0 or q > 1.0:
                        raise ValueError(f"q value must be between 0 and 1 in {token!r}")
            parsed_accept.append({"type": media_range, "q": q})

    parsed_accept.sort(key=lambda item: (item["q"], _specificity(item["type"])), reverse=True)

    best_type: str | None = None
    best_score: tuple[float, int] = (0.0, -1)
    for cand in avail_clean:
        best_for_cand: tuple[float, int] | None = None
        for pref in parsed_accept:
            if _matches(pref["type"], cand):
                spec = _specificity(pref["type"])
                score = (pref["q"], spec)
                if best_for_cand is None or spec > best_for_cand[1]:
                    best_for_cand = score
        if best_for_cand is not None and best_for_cand[0] > 0.0 and best_for_cand > best_score:
            best_score = best_for_cand
            best_type = cand

    return {
        "selected": best_type,
        "parsed_accept": parsed_accept,
        "available": avail_clean,
    }
