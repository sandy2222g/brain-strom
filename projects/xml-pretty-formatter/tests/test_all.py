import pytest
from fastapi.testclient import TestClient
from xmlfmt.api import app
from xmlfmt.core import format_xml

client = TestClient(app)


def test_format_xml_valid():
    res = format_xml("<root><a>1</a><b>2</b></root>", indent=2)
    assert res["root_tag"] == "root"
    assert res["element_count"] == 3
    assert "\n  <a>1</a>" in res["output"]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        format_xml("   ")
    with pytest.raises(ValueError):
        format_xml("<root><unclosed>")
    with pytest.raises(ValueError):
        format_xml("<root/>", indent=0)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/format", json={"raw_xml": "<x><y/></x>", "indent": 2})
    assert ok.status_code == 200
    assert ok.json()["root_tag"] == "x"

    assert client.post("/format", json={"raw_xml": "<broken"}).status_code == 400
