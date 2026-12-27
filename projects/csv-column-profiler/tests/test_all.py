import pytest
from csvprof.api import app
from csvprof.core import profile_csv
from fastapi.testclient import TestClient

client = TestClient(app)


def test_profile_csv_types_and_stats():
    text = """name,age,score,notes
Ada,36,98.5,
Grace,85,99.0,
Alan,,92.5,
"""
    res = profile_csv(text)
    assert res["rows"] == 3
    by_name = {c["name"]: c for c in res["columns"]}
    assert by_name["name"]["inferred_type"] == "string"
    assert by_name["name"]["unique"] == 3
    assert by_name["age"]["inferred_type"] == "integer"
    assert by_name["age"]["nulls"] == 1
    assert by_name["age"]["min"] == 36
    assert by_name["age"]["max"] == 85
    assert by_name["age"]["mean"] == 60.5
    assert by_name["score"]["inferred_type"] == "float"
    assert by_name["score"]["mean"] == 96.6667
    assert by_name["notes"]["inferred_type"] == "empty"
    assert by_name["notes"]["nulls"] == 3


def test_profile_csv_empty_raises():
    with pytest.raises(ValueError):
        profile_csv("   \n  ")


def test_api_health_index_and_profile():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/profile", json={"csv_text": "x,y\n1,a\n2,b"})
    assert ok.status_code == 200
    assert ok.json()["rows"] == 2

    bad = client.post("/profile", json={"csv_text": ""})
    assert bad.status_code == 400
