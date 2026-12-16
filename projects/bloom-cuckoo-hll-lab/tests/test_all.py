"""Tests for Bloom, Cuckoo, and HyperLogLog Lab."""

from __future__ import annotations

from fastapi.testclient import TestClient

from bloom_cuckoo_hll_lab.api import app
from bloom_cuckoo_hll_lab.core import CountMinSketch, CuckooFilter, HyperLogLog

client = TestClient(app)


def test_hll_cardinality_within_error() -> None:
    hll = HyperLogLog(p=6)
    for i in range(500):
        hll.add(f"user_{i}")
    est = hll.estimate()
    assert abs(est - 500) / 500 < 0.25


def test_cms_never_underestimates() -> None:
    cms = CountMinSketch(depth=4, width=32)
    counts = {"a": 15, "b": 7, "c": 3}
    for k, v in counts.items():
        cms.add(k, v)
    for k, v in counts.items():
        assert cms.query(k) >= v


def test_cuckoo_filter_zero_false_negatives_and_delete() -> None:
    cf = CuckooFilter(num_buckets=16, bucket_size=4)
    items = [f"k_{i}" for i in range(20)]
    for it in items:
        assert cf.insert(it) is True
    for it in items:
        assert cf.contains(it) is True
    assert cf.delete("k_5") is True
    assert cf.contains("k_5") is False


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "unique_hll" in presets
    p = presets["unique_hll"]
    r = client.post("/api/simulate", json={"structure": p["structure"], "params": p["params"], "stream": p["stream"]})
    assert r.status_code == 200
    assert r.json()["exact"] == 120
