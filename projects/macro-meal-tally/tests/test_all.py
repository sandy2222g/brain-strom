import pytest
from fastapi.testclient import TestClient

from macrotally import api
from macrotally.api import app
from macrotally.core import (
    DEFAULT_TARGETS,
    DayLog,
    Food,
    TallyError,
    energy_split,
    load_foods,
    progress,
    scale,
    search,
)

FOODS = load_foods()
c = TestClient(app)


def fresh_log() -> None:
    api.LOG = DayLog(api.FOODS)


def test_data_is_loaded_with_expected_shape():
    assert len(FOODS) >= 60
    for f in FOODS.values():
        assert f.kcal > 0 and f.protein_g >= 0 and f.carb_g >= 0 and f.fat_g >= 0


def test_scale_by_hand():
    chicken = FOODS["chicken-breast"]
    got = scale(chicken, 200)
    assert got["kcal"] == pytest.approx(330.0)
    assert got["protein_g"] == pytest.approx(62.0)
    assert got["fat_g"] == pytest.approx(7.2)


def test_search_puts_prefix_matches_first():
    names = [f.name for f in search(FOODS, "chick")]
    assert names[0].lower().startswith("chick")
    assert search(FOODS, "zzzz-not-a-food") == []
    assert len(search(FOODS, "")) == 20


def test_energy_split_by_hand():
    split = energy_split({"kcal": 0, "protein_g": 10, "carb_g": 20, "fat_g": 5})
    assert split == {"protein_pct": 24.2, "carb_pct": 48.5, "fat_pct": 27.3}
    zero = {"protein_pct": 0.0, "carb_pct": 0.0, "fat_pct": 0.0}
    assert energy_split({"protein_g": 0, "carb_g": 0, "fat_g": 0}) == zero


def test_progress_caps_percent_and_reports_remaining():
    p = progress({"kcal": 2500, "protein_g": 50, "carb_g": 0, "fat_g": 0},
                 {"kcal": 2000, "protein_g": 100, "carb_g": 250, "fat_g": 70})
    assert p["kcal"]["pct"] == 100.0 and p["kcal"]["remaining"] == -500.0
    assert p["protein_g"]["pct"] == 50.0 and p["protein_g"]["remaining"] == 50.0


def test_day_totals_sum_meals_by_hand():
    log = DayLog(FOODS)
    log.add("lunch", "chicken-breast", 200)
    log.add("breakfast", "oats", 50)
    view = log.view()
    assert view["meals"]["lunch"]["totals"]["kcal"] == pytest.approx(330.0)
    assert view["meals"]["breakfast"]["totals"]["kcal"] == pytest.approx(194.5, abs=0.1)
    assert view["totals"]["kcal"] == pytest.approx(524.5, abs=0.1)
    assert view["targets"] == DEFAULT_TARGETS


def test_remove_and_bad_inputs():
    log = DayLog(FOODS)
    item = log.add("snacks", "apple", 100)
    assert log.remove(item["id"]) is True and log.remove(item["id"]) is False
    with pytest.raises(TallyError):
        log.add("brunch", "apple", 100)
    with pytest.raises(TallyError):
        log.add("snacks", "no-such-food", 100)
    with pytest.raises(TallyError):
        log.add("snacks", "apple", 0)


def test_targets_must_be_positive():
    log = DayLog(FOODS)
    with pytest.raises(TallyError):
        log.set_targets({"kcal": 0, "protein_g": 10, "carb_g": 10, "fat_g": 10})
    log.set_targets({"kcal": 1800, "protein_g": 120, "carb_g": 200, "fat_g": 60})
    assert log.targets["protein_g"] == 120.0


def test_api_round_trip():
    fresh_log()
    assert c.get("/health").json() == {"status": "ok"}
    found = c.get("/api/foods", params={"q": "oat"}).json()["foods"]
    assert found[0]["id"] == "oats"
    r = c.post("/api/day/items", json={"meal": "breakfast", "food_id": "oats", "grams": 50})
    assert r.status_code == 200
    item_id = r.json()["id"]
    day = c.get("/api/day").json()
    assert day["meals"]["breakfast"]["totals"]["kcal"] == pytest.approx(194.5, abs=0.1)
    assert day["progress"]["kcal"]["target"] == 2000.0
    assert c.delete(f"/api/day/items/{item_id}").status_code == 200
    assert c.delete(f"/api/day/items/{item_id}").status_code == 404


def test_api_validation():
    fresh_log()
    assert c.post("/api/day/items", json={"meal": "brunch", "food_id": "oats", "grams": 50}).status_code == 422
    assert c.post("/api/day/items", json={"meal": "lunch", "food_id": "oats", "grams": -5}).status_code == 422
    assert c.put("/api/targets", json={"kcal": 0, "protein_g": 1, "carb_g": 1, "fat_g": 1}).status_code == 422
    ok = c.put("/api/targets", json={"kcal": 1800, "protein_g": 120, "carb_g": 200, "fat_g": 60})
    assert ok.status_code == 200 and ok.json()["protein_g"] == 120.0


def test_index_serves_page():
    assert c.get("/").status_code == 200


def test_food_model_is_frozen():
    f = Food("x", "X", "c", 1.0, 1.0, 1.0, 1.0)
    with pytest.raises(AttributeError):
        f.kcal = 2.0  # type: ignore[misc]
