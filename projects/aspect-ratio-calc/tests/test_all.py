import pytest
from aspectcalc.api import app
from aspectcalc.core import compute_ratio
from fastapi.testclient import TestClient

client = TestClient(app)


def test_compute_ratio_variants():
    hd = compute_ratio(1920, 1080)
    assert hd["ratio"] == "16:9"
    assert hd["orientation"] == "landscape"
    assert hd["css"] == "16 / 9"

    sq = compute_ratio(1080, 1080)
    assert sq["ratio"] == "1:1"
    assert sq["orientation"] == "square"

    pt = compute_ratio(1080, 1920, target_height=960)
    assert pt["orientation"] == "portrait"
    assert pt["resized"] == {"width": 540, "height": 960}


def test_invalid_dimensions_raise():
    with pytest.raises(ValueError):
        compute_ratio(0, 100)
    with pytest.raises(ValueError):
        compute_ratio(100, -5)
    with pytest.raises(ValueError):
        compute_ratio(100, 100, target_width=0)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/compute", json={"width": 1920, "height": 1080, "target_width": 1280})
    assert ok.status_code == 200
    assert ok.json()["resized"] == {"width": 1280, "height": 720}

    assert client.post("/compute", json={"width": 0, "height": 100}).status_code == 400
