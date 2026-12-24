from __future__ import annotations

MENU: list[dict[str, object]] = [
    {"name": "Garden Salad", "allergens": []},
    {"name": "Peanut Pad Thai", "allergens": ["peanuts", "soy", "gluten"]},
    {"name": "Grilled Salmon", "allergens": ["fish"]},
    {"name": "Mushroom Risotto", "allergens": ["dairy"]},
    {"name": "Lentil Soup", "allergens": ["celery"]},
    {"name": "Shrimp Tacos", "allergens": ["shellfish", "gluten"]},
]


def filter_menu(
    allergens: list[str], menu: list[dict[str, object]] | None = None
) -> dict[str, list[dict[str, object]]]:
    blocked = {a.strip().lower() for a in allergens if a.strip()}
    items = menu if menu is not None else MENU
    safe: list[dict[str, object]] = []
    unsafe: list[dict[str, object]] = []
    for dish in items:
        hits = sorted(blocked & {str(a).lower() for a in dish["allergens"]})  # type: ignore[attr-defined]
        if hits:
            unsafe.append({"name": dish["name"], "reasons": hits})
        else:
            safe.append({"name": dish["name"], "allergens": dish["allergens"]})
    return {"safe": safe, "unsafe": unsafe}
