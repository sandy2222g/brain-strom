import pytest
from csv2json.api import app
from csv2json.core import convert_csv
from fastapi.testclient import TestClient

client = TestClient(app)


def test_convert_csv_type_inference_on_and_off():
    raw = "id,name,score,active,note\n1,Ada,98.5,true,\n"
    typed = convert_csv(raw, infer_types=True)
    assert typed["rows"] == 1
    assert typed["records"] == [
        {"id": 1, "name": "Ada", "score": 98.5, "active": True, "note": None}
    ]

    untyped = convert_csv(raw, infer_types=False)
    assert untyped["records"] == [
        {"id": "1", "name": "Ada", "score": "98.5", "active": "true", "note": ""}
    ]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        convert_csv("   ")
    with pytest.raises(ValueError):
        convert_csv("a\n1", indent=9)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"csv_text": "k,v\na,1", "infer_types": True})
    assert ok.status_code == 200
    assert ok.json()["records"] == [{"k": "a", "v": 1}]

    assert client.post("/convert", json={"csv_text": ""}).status_code == 400
