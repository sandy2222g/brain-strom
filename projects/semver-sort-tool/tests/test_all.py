from fastapi.testclient import TestClient
from semversort.api import app
from semversort.core import sort_versions

client = TestClient(app)


def test_sort_numeric_and_prerelease():
    res = sort_versions(
        ["1.10.0", "1.2.0", "1.0.0", "1.0.0-alpha.2", "1.0.0-alpha.1", "1.0.0-alpha.1", "bad"],
        descending=False,
        unique=True,
    )
    assert res["sorted"] == ["1.0.0-alpha.1", "1.0.0-alpha.2", "1.0.0", "1.2.0", "1.10.0"]
    assert res["oldest"] == "1.0.0-alpha.1"
    assert res["latest"] == "1.10.0"
    assert res["invalid"] == ["bad"]


def test_sort_descending():
    res = sort_versions(["1.0.0", "2.0.0", "1.5.0"], descending=True)
    assert res["sorted"] == ["2.0.0", "1.5.0", "1.0.0"]
    assert res["latest"] == "2.0.0"
    assert res["oldest"] == "1.0.0"


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/sort", json={"text": "1.10.0, 1.2.0, bad", "descending": False})
    assert res.status_code == 200
    assert res.json()["sorted"] == ["1.2.0", "1.10.0"]
    assert res.json()["invalid"] == ["bad"]
