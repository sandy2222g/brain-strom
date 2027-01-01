# Text Extract Vowel & Consonant Count

Count ASCII vowels (`a`, `e`, `i`, `o`, `u`) case-insensitively and ASCII consonants in plain text.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn vowelcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"vowels", "consonants", "by_vowel"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```
