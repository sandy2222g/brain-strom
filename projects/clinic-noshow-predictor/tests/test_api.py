from __future__ import annotations

from fastapi.testclient import TestClient

from conftest import RISKY, SAFE
from noshow.api import app


def test_health_index_metrics() -> None:
    with TestClient(app) as c:
        assert c.get("/health").json() == {"status": "ok"}
        assert "Day Sheet" in c.get("/").text
        assert "test_auc" in c.get("/metrics").json()


def test_predict() -> None:
    with TestClient(app) as c:
        r = c.post("/predict", json=RISKY)
        assert r.status_code == 200
        assert 0 < r.json()["probability"] < 1


def test_predict_validation() -> None:
    with TestClient(app) as c:
        assert c.post("/predict", json={**RISKY, "insurance": "gold"}).status_code == 422
        assert c.post("/predict", json={**RISKY, "age": -1}).status_code == 422
        assert c.post("/predict", json={"age": 3}).status_code == 422


def test_plan_day_and_sample() -> None:
    with TestClient(app) as c:
        r = c.post("/plan-day", json={"appointments": [SAFE, RISKY]})
        assert r.status_code == 200 and r.json()["items"][0]["probability"] >= r.json()["items"][1]["probability"]
        sample = c.get("/sample-day").json()
        assert len(sample["appointments"]) == 20
        assert c.post("/plan-day", json=sample).json()["appointments"] == 20
        assert c.post("/plan-day", json={"appointments": []}).status_code == 422


def test_index_has_error_and_guard_markers() -> None:
    with TestClient(app) as c:
        page = c.get("/").text
        assert "Could not load the day plan" in page
        assert "Could not get a prediction" in page
        assert "const my = ++seq" in page


def test_api_cached_sample_and_bounds() -> None:
    from fastapi.testclient import TestClient

    from noshow.api import app

    with TestClient(app) as c:
        s1 = c.get("/sample-day").json()
        s2 = c.get("/sample-day").json()
        assert s1 == s2 and len(s1["appointments"]) == 20
        bad = {**s1["appointments"][0], "distance_km": float("nan")}
        assert c.post("/predict", json=bad).status_code == 422


def test_index_contrast_and_ok_checks() -> None:
    from fastapi.testclient import TestClient

    from noshow.api import app

    with TestClient(app) as c:
        html = c.get("/").text
        assert "--medium:#784900" in html
        assert "AbortController" in html and "if (!sr.ok)" in html
