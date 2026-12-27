import math

import pytest
from epochstudio.api import app
from epochstudio.core import from_epoch, from_iso
from fastapi.testclient import TestClient

client = TestClient(app)


def test_from_epoch_seconds_and_auto_ms():
    s = from_epoch(1700000000)
    assert s["detected_unit"] == "s"
    assert s["iso_utc"] == "2023-11-14T22:13:20Z"

    ms = from_epoch(1700000000000)
    assert ms["detected_unit"] == "ms"
    assert ms["epoch_s"] == 1700000000


def test_from_iso_z_offset_and_naive():
    assert from_iso("2023-11-14T22:13:20Z")["epoch_s"] == 1700000000
    assert from_iso("2023-11-14T22:13:20")["epoch_s"] == 1700000000
    assert from_iso("2023-11-15T00:13:20+02:00")["epoch_s"] == 1700000000


def test_invalid_inputs():
    with pytest.raises(ValueError):
        from_epoch(math.nan)
    with pytest.raises(ValueError):
        from_epoch(100, unit="ns")
    with pytest.raises(ValueError):
        from_iso("not-a-date")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    e = client.post("/from-epoch", json={"value": 0, "unit": "s"})
    assert e.status_code == 200
    assert e.json()["iso_utc"] == "1970-01-01T00:00:00Z"

    i = client.post("/from-iso", json={"iso_text": "1970-01-01T00:00:00Z"})
    assert i.status_code == 200
    assert i.json()["epoch_s"] == 0

    assert client.post("/from-iso", json={"iso_text": "bad"}).status_code == 400
