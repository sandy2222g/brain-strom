from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from csvdelim.api import app
from csvdelim.core import convert_delimiter

client = TestClient(app)


def test_comma_to_tab() -> None:
    res = convert_delimiter("a,b\n1,2\n", from_delim="comma", to_delim="tab")
    assert res == {"output": "a\tb\n1\t2\n", "rows": 2, "cols": 2}


def test_semicolon_and_pipe_to_comma() -> None:
    semi = convert_delimiter("a;b\n1;2\n", from_delim="semicolon", to_delim=",")
    assert semi["output"] == "a,b\n1,2\n"

    pipe = convert_delimiter("a|b\n1|2\n", from_delim="pipe", to_delim="comma")
    assert pipe["output"] == "a,b\n1,2\n"


def test_quoted_fields_preserved() -> None:
    res = convert_delimiter('a,"b,c"\n1,"2,3"\n', from_delim=",", to_delim=";")
    assert res["output"] == "a;b,c\n1;2,3\n"


@pytest.mark.parametrize(
    ("text", "from_d", "to_d"),
    [
        ("", ",", "\t"),
        ("a,b", "bad", ","),
        ("a,b", ",", ""),
    ],
)
def test_invalid_inputs_raise_value_error(text: str, from_d: str, to_d: str) -> None:
    with pytest.raises(ValueError):
        convert_delimiter(text, from_delim=from_d, to_delim=to_d)


def test_api_health_index_and_convert() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CSV Delimiter Converter" in idx.text

    ok = client.post("/convert", json={"text": "a,b\n1,2\n", "from_delim": ",", "to_delim": "\t"})
    assert ok.status_code == 200
    assert ok.json()["output"] == "a\tb\n1\t2\n"

    bad = client.post("/convert", json={"text": "a,b", "from_delim": "invalid"})
    assert bad.status_code == 400
