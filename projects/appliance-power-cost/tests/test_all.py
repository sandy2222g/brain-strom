import pytest
from fastapi.testclient import TestClient

from powercost.api import app
from powercost.core import PowerError, cost, kwh_per_month, load, report

H = load()
T = H["tariff"]
A = {a["name"]: a for a in H["appliances"]}
c = TestClient(app)


def test_kwh_by_hand():
    assert kwh_per_month(A["Dishwasher"], 30) == pytest.approx(54.0)  # 1.8 kW * 1 h * 30
    assert kwh_per_month(A["Fridge"], 30) == pytest.approx(86.4)


def test_cost_by_hand():
    # dishwasher: 54 kWh, 90% peak
    assert cost(A["Dishwasher"], 30, T) == pytest.approx(54 * (0.9 * 0.34 + 0.1 * 0.14), abs=0.01)


def test_shifting_only_affects_shiftable():
    assert cost(A["Fridge"], 30, T, shifted=True) == cost(A["Fridge"], 30, T)
    assert cost(A["EV charger"], 30, T, shifted=True) < cost(A["EV charger"], 30, T)


def test_shifted_cost_is_off_peak_rate():
    assert cost(A["Dishwasher"], 30, T, shifted=True) == pytest.approx(54 * 0.14, abs=0.01)


def test_report_sorted_and_totals():
    r = report(H)
    assert [x["cost"] for x in r["rows"]] == sorted((x["cost"] for x in r["rows"]), reverse=True)
    assert r["total"] == pytest.approx(sum(x["cost"] for x in r["rows"]))
    assert r["total_saving"] == pytest.approx(sum(x["saving"] for x in r["rows"]))
    assert r["total_saving"] > 0


def test_flat_rate_misses_the_pattern():
    r = {x["name"]: x for x in report(H)["rows"]}
    assert r["Fridge"]["flat_cost"] > r["Fridge"]["cost"]  # a mostly off-peak load is cheaper than the flat average
    assert r["Electric oven"]["flat_cost"] < r["Electric oven"]["cost"]  # all-peak load is dearer


def test_validation():
    with pytest.raises(PowerError):
        kwh_per_month({"name": "x", "watts": 0, "hours_per_day": 1, "peak_share": 0.5}, 30)
    with pytest.raises(PowerError):
        kwh_per_month({"name": "x", "watts": 5, "hours_per_day": 25, "peak_share": 0.5}, 30)
    with pytest.raises(PowerError):
        report({**H, "appliances": []})


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    r = c.post("/report", json=c.get("/sample").json()).json()
    assert r["total"] > 0 and r["rows"][0]["name"] == "EV charger"
    assert c.get("/").status_code == 200
    empty = {"tariff": {"peak": 1, "off_peak": 1, "flat": 1}, "appliances": []}
    assert c.post("/report", json=empty).status_code == 422


def test_all_unshiftable_means_no_saving():
    body = {**H, "appliances": [{**a, "shiftable": False} for a in H["appliances"]]}
    r = c.post("/report", json=body).json()
    assert r["total_saving"] == pytest.approx(0)


def test_index_has_error_text():
    assert "Could not load the report" in c.get("/").text


def test_non_finite_and_negative_tariff_rejected():
    with pytest.raises(PowerError):
        kwh_per_month({"name": "x", "watts": float("nan"), "hours_per_day": 1, "peak_share": 0.5}, 30)
    with pytest.raises(PowerError):
        cost(
            {"name": "x", "watts": 100, "hours_per_day": 1, "peak_share": 0.5},
            30,
            {"peak": -1, "off_peak": 1, "flat": 1},
        )


def test_zero_hours_and_zero_rate_report():
    r = report({
        "days": 30,
        "tariff": {"peak": 0.0, "off_peak": 0.0, "flat": 0.0},
        "appliances": [{"name": "Lamp", "watts": 10, "hours_per_day": 0, "peak_share": 0.5, "shiftable": True}],
    })
    assert r["total"] == 0.0 and r["total_saving"] == 0.0


def test_api_tariff_validation_and_missing_keys():
    app_row = {"name": "x", "watts": 10, "hours_per_day": 1, "peak_share": 0.5}
    bad = {"tariff": {"peak": -0.1, "off_peak": 0.1, "flat": 0.1}, "appliances": [app_row]}
    assert c.post("/report", json=bad).status_code == 422
    missing = {"tariff": {"peak": 0.1, "off_peak": 0.1}, "appliances": [app_row]}
    assert c.post("/report", json=missing).status_code == 422


def test_index_guards_zero_max_and_http_errors():
    html = c.get("/").text
    assert "mx?x.cost/mx*100:0" in html
    assert "AbortController" in html and "if(!resp.ok)" in html


def test_index_has_light_scheme():
    assert "prefers-color-scheme: light" in c.get("/").text
