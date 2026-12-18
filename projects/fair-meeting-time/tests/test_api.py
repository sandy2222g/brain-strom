from __future__ import annotations

from fastapi.testclient import TestClient

from meetfair.api import app


def test_flow() -> None:
    with TestClient(app) as c:
        assert c.get("/health").json() == {"status": "ok"}
        assert "Same Time Zone" in c.get("/").text
        sample = c.get("/sample").json()
        best = c.post("/best", json=sample).json()
        assert len(best["slots"]) == 5
        rot = c.post("/rotation", json=sample).json()
        assert len(rot["weeks"]) == sample["weeks"] and rot["max_pain"] < rot["fixed_max_pain"]


def test_validation() -> None:
    with TestClient(app) as c:
        base = {
            "start_date": "2026-11-16",
            "people": [{"name": "A", "tz": "UTC"}, {"name": "B", "tz": "Europe/Berlin"}],
        }
        assert c.post("/best", json=base).status_code == 200
        assert c.post("/best", json={**base, "people": [{"name": "A", "tz": "UTC"}]}).status_code == 422
        assert (
            c.post(
                "/best", json={**base, "people": [{"name": "A", "tz": "UTC"}, {"name": "B", "tz": "Nowhere/Land"}]}
            ).status_code
            == 422
        )
        assert c.post("/best", json={**base, "duration_min": 20}).status_code == 422
        assert c.post("/rotation", json={**base, "weeks": 1}).status_code == 422


def test_bands_cover_the_day() -> None:
    with TestClient(app) as c:
        sample = c.get("/sample").json()
        b = c.post("/bands", json=sample).json()
        assert set(b) == {p["name"] for p in sample["people"]} and all(len(v) == 48 for v in b.values())
        assert c.post("/bands", json={**sample, "duration_min": 20}).status_code == 422


def test_index_has_error_text_and_live_verdict():
    with TestClient(app) as c:
        page = c.get("/").text
    assert "Could not load meeting times" in page
    assert 'id="verdict" role="status"' in page


def test_sample_name_is_utf8():
    with TestClient(app) as c:
        assert "Tomás" in c.get("/sample").text


def test_api_cached_sample():
    with TestClient(app) as c:
        assert c.get("/sample").json() == c.get("/sample").json()


def test_index_abort_and_ok_checks():
    with TestClient(app) as c:
        html = c.get("/").text
    assert "AbortController" in html and "if (!r.ok)" in html
