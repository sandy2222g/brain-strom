import pytest
from casestyle.api import app
from casestyle.core import convert_all, split_words
from fastapi.testclient import TestClient

client = TestClient(app)


def test_split_words_variants():
    assert split_words("HTTPServerError") == ["http", "server", "error"]
    assert split_words("my_snake-case.value") == ["my", "snake", "case", "value"]
    assert split_words("camelCaseInput") == ["camel", "case", "input"]


def test_convert_all_outputs():
    res = convert_all("hello world example")
    assert res == {
        "snake_case": "hello_world_example",
        "camelCase": "helloWorldExample",
        "PascalCase": "HelloWorldExample",
        "kebab-case": "hello-world-example",
        "CONSTANT_CASE": "HELLO_WORLD_EXAMPLE",
        "Title Case": "Hello World Example",
    }


def test_empty_or_punctuation_raises():
    with pytest.raises(ValueError):
        convert_all("   ---   ")


def test_api_health_index_and_convert():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"text": "user_id"})
    assert ok.status_code == 200
    assert ok.json()["camelCase"] == "userId"

    assert client.post("/convert", json={"text": "!!!"}).status_code == 400
