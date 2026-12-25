import math

import pytest
from fastapi.testclient import TestClient
from jarrstats.api import app
from jarrstats.core import compute_stats

client = TestClient(app)


def test_compute_stats_multi_and_single():
    res = compute_stats([10, 20, 30, 40, 50])
    assert res["count"] == 5
    assert res["sum"] == 150.0
    assert res["mean"] == 30.0
    assert res["median"] == 30.0
    assert res["min"] == 10.0
    assert res["max"] == 50.0
    assert res["range"] == 40.0
    assert res["stdev"] == 15.8114

    single = compute_stats([42])
    assert single["stdev"] == 0.0


def test_invalid_values_raise():
    with pytest.raises(ValueError):
        compute_stats([])
    with pytest.raises(ValueError):
        compute_stats([1, True])
    with pytest.raises(ValueError):
        compute_stats([1, math.nan])
    with pytest.raises(ValueError):
        compute_stats([1, "2"])


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/stats", json={"values": [1, 2, 3]})
    assert ok.status_code == 200
    assert ok.json()["mean"] == 2.0

    assert client.post("/stats", json={"values": []}).status_code == 400
