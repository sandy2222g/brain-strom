from fastapi.testclient import TestClient

from mdtoc.api import app
from mdtoc.core import generate_toc

c = TestClient(app)


def test_generate_toc():
    md = "# Intro\n## Setup\n```bash\n# not a heading\n```\n## Setup"
    r = generate_toc(md)
    assert r["count"] == 3 and "#setup-1" in r["toc"]


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/toc", json={"markdown": "# A\n## B"}).json()["count"] == 2
    assert c.get("/").status_code == 200
