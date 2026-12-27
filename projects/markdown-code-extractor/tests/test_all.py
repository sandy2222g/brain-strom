from fastapi.testclient import TestClient
from mdcode.api import app
from mdcode.core import extract_code_blocks

client = TestClient(app)


def test_extract_backtick_tilde_and_filter():
    md = (
        "Intro\n"
        "```python\n"
        "x = 1\n"
        "print(x)\n"
        "```\n"
        "~~~bash\n"
        "echo hi\n"
        "~~~\n"
    )
    all_blocks = extract_code_blocks(md)
    assert all_blocks["count"] == 2
    assert all_blocks["languages"] == ["bash", "python"]
    assert all_blocks["blocks"][0]["lines"] == 2

    py_only = extract_code_blocks(md, language="PYTHON")
    assert py_only["count"] == 1
    assert py_only["blocks"][0]["language"] == "python"


def test_empty_markdown():
    res = extract_code_blocks("No code here.")
    assert res["count"] == 0
    assert res["blocks"] == []


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/extract", json={"markdown_text": "```js\nlet a = 1;\n```"})
    assert res.status_code == 200
    assert res.json()["count"] == 1
