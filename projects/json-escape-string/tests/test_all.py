from fastapi.testclient import TestClient
from jstresc.api import app
from jstresc.core import escape_json_string

client = TestClient(app)


def test_escape_json_string_options() -> None:
    quoted = escape_json_string('a "b"\nc', include_quotes=True, ensure_ascii=False)
    assert quoted["output"] == '"a \\"b\\"\\nc"'
    assert quoted["input_chars"] == 7
    assert quoted["output_chars"] == len(quoted["output"])

    unquoted = escape_json_string('a "b"\nc', include_quotes=False, ensure_ascii=False)
    assert unquoted["output"] == 'a \\"b\\"\\nc'

    ascii_only = escape_json_string("café", include_quotes=False, ensure_ascii=True)
    assert ascii_only["output"] == "caf\\u00e9"


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "JSON Escape String" in index_res.text

    res = client.post(
        "/escape",
        json={"text": "hi\nthere", "include_quotes": False, "ensure_ascii": False},
    )
    assert res.status_code == 200
    assert res.json()["output"] == "hi\\nthere"
