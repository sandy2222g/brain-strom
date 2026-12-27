from __future__ import annotations

import re


class ReadError(ValueError):
    """Invalid text input."""


def count_syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    groups = re.findall(r"[aeiouy]{1,2}", w)
    return max(1, len(groups))


def analyze_text(text: str) -> dict[str, object]:
    cleaned = text.strip()
    if not cleaned:
        raise ReadError("text must not be empty")
    raw_sents = [s.strip() for s in re.split(r"[.!?]+", cleaned) if s.strip()]
    if not raw_sents:
        raise ReadError("no sentences found")
    sent_rows = []
    total_words = 0
    total_syl = 0
    for s in raw_sents:
        words = re.findall(r"[A-Za-z']+", s)
        wc = len(words)
        if wc == 0:
            continue
        syl = sum(count_syllables(w) for w in words)
        fk = 0.39 * wc + 11.8 * (syl / wc) - 15.59
        sent_rows.append({"sentence": s, "words": wc, "syllables": syl, "fk_grade": round(fk, 2)})
        total_words += wc
        total_syl += syl
    if total_words == 0 or not sent_rows:
        raise ReadError("no words found")
    ns = len(sent_rows)
    flesch = 206.835 - 1.015 * (total_words / ns) - 84.6 * (total_syl / total_words)
    fk_grade = 0.39 * (total_words / ns) + 11.8 * (total_syl / total_words) - 15.59
    return {
        "words": total_words,
        "sentences": ns,
        "syllables": total_syl,
        "flesch": round(flesch, 2),
        "fk_grade": round(fk_grade, 2),
        "per_sentence": sent_rows,
    }
