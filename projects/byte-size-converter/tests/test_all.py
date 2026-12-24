import math

import pytest
from bytesize.api import app
from bytesize.core import convert_bytes
from fastapi.testclient import TestClient

client = TestClient(app)


def test_convert_gib_and_gb():
    gib = convert_bytes(1, "GiB")
    assert gib["bytes"] == 1073741824
    assert gib["iec"]["GiB"] == 1.0

    gb = convert_bytes(1, "gb")
    assert gb["bytes"] == 1000000000
    assert gb["si"]["GB"] == 1.0


def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        convert_bytes(-1, "B")
    with pytest.raises(ValueError):
        convert_bytes(math.nan, "MB")
    with pytest.raises(ValueError):
        convert_bytes(1, "PB")


def test_api_health_index_and_convert():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"value": 1, "unit": "KiB"})
    assert ok.status_code == 200
    assert ok.json()["bytes"] == 1024

    assert client.post("/convert", json={"value": -5, "unit": "B"}).status_code == 400
    assert client.post("/convert", json={"value": 1, "unit": "XB"}).status_code == 400
