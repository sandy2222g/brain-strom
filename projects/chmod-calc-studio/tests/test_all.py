import pytest
from chmodcalc.api import app
from chmodcalc.core import from_octal, from_symbolic
from fastapi.testclient import TestClient

client = TestClient(app)


def test_from_octal_examples():
    assert from_octal("755")["symbolic"] == "rwxr-xr-x"
    assert from_octal("644")["symbolic"] == "rw-r--r--"
    assert from_octal("0700")["symbolic"] == "rwx------"


def test_from_symbolic_and_roundtrip():
    res = from_symbolic("rwxr-xr-x")
    assert res["octal"] == "755"
    assert from_symbolic("-rw-r--r--")["octal"] == "644"
    assert from_octal(res["octal"]) == res


def test_invalid_inputs():
    with pytest.raises(ValueError):
        from_octal("999")
    with pytest.raises(ValueError):
        from_octal("75")
    with pytest.raises(ValueError):
        from_symbolic("rwxrwxrw")
    with pytest.raises(ValueError):
        from_symbolic("abcabcabc")


def test_api_health_index_and_convert():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"value": "750", "mode": "octal"})
    assert ok.status_code == 200
    assert ok.json()["symbolic"] == "rwxr-x---"

    bad = client.post("/convert", json={"value": "888", "mode": "octal"})
    assert bad.status_code == 400
