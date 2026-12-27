import pytest
from fastapi.testclient import TestClient
from semverexp.api import app
from semverexp.core import explain_range

client = TestClient(app)


def test_explain_range_variants():
    assert explain_range("^1.2.3")["min_version"] == "1.2.3"
    assert explain_range("^1.2.3")["max_version"] == "<2.0.0"
    assert explain_range("~1.2.3")["max_version"] == "<1.3.0"
    assert explain_range("1.2.3")["explanation"] == "Exactly version 1.2.3"
    assert explain_range("*")["explanation"] == "Any version"
    assert explain_range("1.2.*")["max_version"] == "<1.3.0"

    comp = explain_range(">=1.0.0 <2.0.0")
    assert comp["min_version"] == "1.0.0"
    assert comp["max_version"] == "<2.0.0"


def test_invalid_spec_raises():
    with pytest.raises(ValueError):
        explain_range("   ")
    with pytest.raises(ValueError):
        explain_range("latest")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/explain", json={"spec": "^0.2.3"})
    assert ok.status_code == 200
    assert ok.json()["max_version"] == "<0.3.0"

    assert client.post("/explain", json={"spec": "bad"}).status_code == 400
