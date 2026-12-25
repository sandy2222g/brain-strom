# String Palindrome & Anagram Checker

Check whether strings are palindromes or anagrams using case-insensitive alphanumeric normalization.

## Run

```bash
PYTHONPATH=src uvicorn palichk.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```
