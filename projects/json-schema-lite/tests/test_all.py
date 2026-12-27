from fastapi.testclient import TestClient
from jschemalite.api import app
from jschemalite.core import validate_instance

client = TestClient(app)


def test_primitive_types_and_bool_not_number():
    assert validate_instance("hi", {"type": "string"}) == []
    assert validate_instance(42, {"type": "integer"}) == []
    assert validate_instance(3.5, {"type": "number"}) == []
    assert validate_instance(True, {"type": "boolean"}) == []
    assert validate_instance(None, {"type": "null"}) == []
    assert validate_instance(True, {"type": "integer"})
    assert validate_instance(False, {"type": "number"})


def test_object_required_properties_and_nested_array():
    schema = {
        "type": "object",
        "required": ["name", "tags"],
        "properties": {
            "name": {"type": "string", "minLength": 2, "maxLength": 10},
            "role": {"enum": ["admin", "user"]},
            "score": {"type": "number", "minimum": 0, "maximum": 100},
            "tags": {"type": "array", "items": {"type": "string"}},
        },
    }
    assert validate_instance({"name": "Ada", "role": "admin", "score": 95, "tags": ["py"]}, schema) == []
    errs = validate_instance({"name": "A", "role": "guest", "score": 150, "tags": ["ok", 1]}, schema)
    assert any("$.name" in e for e in errs)
    assert any("$.role" in e for e in errs)
    assert any("$.score" in e for e in errs)
    assert any("$.tags[1]" in e for e in errs)


def test_api_health_index_and_validate():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/validate", json={"data": {"a": 1}, "schema": {"type": "object", "required": ["a"]}})
    assert ok.status_code == 200
    assert ok.json() == {"valid": True, "errors": []}

    bad = client.post("/validate", json={"data": {}, "schema": {"type": "object", "required": ["a"]}})
    assert bad.status_code == 200
    assert bad.json()["valid"] is False
    assert bad.json()["errors"]
