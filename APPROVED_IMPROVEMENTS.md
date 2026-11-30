# Approved Project Improvement Plans

> **Rule:** Only improvement plans that **Agent 2 (Plan Critic)** has explicitly marked **`VERDICT: APPROVED`** (solid and ready to execute) are added here in detail.

---

## 1. `mini-spreadsheet`
- **Path:** `D:\github local repo\wt\work-planner\projects\mini-spreadsheet`
- **Approved By:** Agent 2 (`plan-critic`) after 1 revision cycle

### 1. Complete Dark Mode, Fix Contrast (Including `th.r`) & `#sheeterr` Layout
- **File:** `static/index.html` (lines 4–12, 16)
- **Changes:**
  - Add CSS variables in `:root`: `--surface:#ffffff`, `--border:#cfdcd2`, `--code-bg:#ffffff`, `--row-ink:#2f5d46`, and darken `--mut` to `#4a5d50` (>= 5.5:1 on `#eef5ee`).
  - Use `var(--surface)` on `.fx input` and `.wrap`, `var(--code-bg)` and `var(--border)` on `code` and `td`, `var(--row-ink)` on `th.r`, and `color:var(--ink)` on `.fx input` and `td input`.
  - Add `#sheeterr{margin:8px 0 0;color:var(--err);font-weight:600}#sheeterr:empty{display:none}`.
  - Expand `@media (prefers-color-scheme: dark)` with `--bg:#1c1b19;--ink:#eeeeea;--surface:#252623;--border:#3e4741;--hd:#35694f;--mint:#26382d;--row-ink:#eeeeea;--sel:#4d4319;--dep:#1e3a52;--err:#ff8a80;--mut:#b9c9bf;--code-bg:#2a2c29`, removing the broad `p{color:#b9c9bf}` rule.

### 2. Fix HTTP Error Handling & Race Conditions in `calc()` and `/sample` Fetch
- **File:** `static/index.html` (lines 21, 33)
- **Changes:**
  - Add `let reqId = 0;`.
  - In `calc()`: capture `const id = ++reqId;`, check `if (!r.ok) throw new Error(String(r.status));`, guard success with `if (id !== reqId) return;`, clear `$('sheeterr').textContent = ''`, assign `V = j.values; deps = j.deps; paint()`, and guard `catch (e)` with `if (id === reqId) $('sheeterr').textContent = 'Could not recalculate the sheet. Try again.';`.
  - In `fetch('/sample')`: check `if (!r.ok) throw new Error(String(r.status));` before `r.json()`, and clear `$('sheeterr').textContent = ''` on success.

### 3. Improve Accessibility, Mobile Flex Layout, and Keyboard Navigation
- **File:** `static/index.html` (lines 7, 15, 26–31)
- **Changes:**
  - Add `aria-label="Formula bar"` to `<input id="fb" ...>` and `aria-label="Cell ${c}${r}"` to each cell `<input>`.
  - Add `min-width:0` to `.fx input`.
  - In `build()` (`document.querySelectorAll('td[data-c]').forEach(...)`), derive `c = k[0]` and `r = Number(k.slice(1))` from `k = td.dataset.c`, and add `i.onkeydown`: `Enter` moves focus to `td[data-c="${c}${r+1}"] input` (if `r < 10`, else `i.blur()`); `Escape` restores `V[k]` and blurs.

### 4. Guard Against Non-Finite Floats (`inf`/`nan`) and `ROUND` Overflow in Backend
- **File:** `src/minisheet/core.py` (lines 66–98, 262–263, 274)
- **Changes:**
  - `Sheet.literal`: parse `v = float(text)` and return `v if math.isfinite(v) else text`.
  - `Sheet.get()`: inside `try:`, if `isinstance(val, float) and not math.isfinite(val): raise SheetError("#NUM!")`.
  - `Parser.call()`: wrap `round(flat[0] + 0.0, int(flat[1]))` in `try ... except (OverflowError, ValueError) as e: raise SheetError("#NUM!") from e`.
  - `sample()`: change `SAMPLE.read_text()` to `SAMPLE.read_text(encoding="utf-8")`.

### 5. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_round_overflow()`, `test_case_insensitive_formulas()`, and `test_index_accessibility_and_error_guards()`, then verify with `pytest && ruff check .`.

---
## 2. `morning-routine-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\morning-routine-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Dark-Mode Contrast on `.axis` and Improve Mobile Gantt Layout
- **File:** `static/index.html` (lines 5, 10, 12, 14)
- **Changes:**
  - Inside `@media (prefers-color-scheme: dark)` (line 14), override `--mute` in `:root`: `:root{--mute:#c9b3b9}` (> 6.5:1 contrast on `#2a2622e8`).
  - Add `@media (max-width:520px){.row{grid-template-columns:1fr;gap:4px;margin:8px 0}.axis{margin-left:0}}` so task labels stack above full-width timeline tracks on phones.

### 2. Check `res.ok` on `/sample` and `/plan` Fetches, Escape HTML, and Add Segment Tooltips
- **File:** `static/index.html` (lines 20–28)
- **Changes:**
  - Add `esc(s)` HTML-escaping helper and `getJson(url, opts)` checking `if (!res.ok) throw new Error(String(res.status));`.
  - Use `getJson("/sample")` and `getJson("/plan", ...)` in lines 21–22.
  - Render `${esc(x.name)}` and add `title="${esc(x.name)}: ${x.start}-${x.end} min (${x.hands_free?'hands-free':'hands-on'})"` and `aria-label="${esc(x.name)}: ${x.start} to ${x.end} minutes"` on `.seg`.

### 3. Harden `_validate()` Type/Value Checks and UTF-8 File Reading in Backend
- **File:** `src/morningplan/core.py` (lines 18, 37–49)
- **Changes:**
  - In `load()` (line 18): use `DATA.read_text(encoding="utf-8")`.
  - In `_validate()` (lines 37–49): validate `isinstance(name, str) and name.strip()`, `isinstance(mins, int) and not isinstance(mins, bool) and mins > 0`, and `isinstance(after, list) and all(isinstance(d, str) for d in after)` before building `by_name`, raising `RoutineError` on invalid types/values.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 86–95, after line 108)
- **Changes:** Extend `test_validation()`, add `test_api_rejects_invalid_task_types()`, and add `test_index_dark_mute_responsive_and_fetch_guard()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 3. `palette-extractor`
- **Path:** `D:\github local repo\wt\work-planner\projects\palette-extractor`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Guard Against Decompression Bombs and Alpha-Channel Black Bias in `pixels_from_bytes`
- **File:** `src/palettex/core.py` (lines 22–30)
- **Changes:**
  - Catch `Image.DecompressionBombError` alongside `(UnidentifiedImageError, OSError)` and raise `PaletteError("image dimensions too large")`.
  - Call `img.thumbnail((MAX_SIDE, MAX_SIDE))` *before* converting color mode.
  - Composite `RGBA`, `LA`, or transparent `P` (`"transparency" in img.info`) images onto a white background via `Image.alpha_composite(Image.new("RGBA", img.size, (255, 255, 255, 255)), img.convert("RGBA")).convert("RGB")`; otherwise `img = img.convert("RGB")`.

### 2. Bound Streaming Upload Read in `POST /palette`
- **File:** `src/palettex/api.py` (line 30)
- **Changes:** Import `MAX_BYTES` from `palettex.core` and use `data = await file.read(MAX_BYTES + 1) if file else SAMPLE.read_bytes()`.

### 3. Fix Slider Race Conditions, File-Picker Cancel Bug, and Blob URL Leak
- **File:** `static/index.html` (lines 25–31)
- **Changes:**
  - Add `let reqId = 0, ac = null, objUrl = null;`.
  - In `run()`: abort any previous `ac`, create a new `AbortController()`, increment `const id = ++reqId;`, pass `signal: ac.signal` to `fetch`, ignore `AbortError` in `catch`, and check `if (id !== reqId) return;` before updating `#sw`, `#cmp`, or `#err`.
  - In `$('f').onchange`: return early if `!e.target.files[0]`, revoke previous `objUrl` via `URL.revokeObjectURL(objUrl)`, create new `objUrl`, update `$('img').src`, and call `run()`.

### 4. Fix Keyboard Accessibility, Screen-Reader Status, and Swatch Crispness
- **File:** `static/index.html` (lines 9, 10, 12, 14, 17, 18)
- **Changes:**
  - Replace `label.f input{display:none}` with visually-hidden CSS + `label.f:focus-within{outline:2px solid #fff;outline-offset:2px}`.
  - Add `aria-label="Number of colours"` to `#k` and `role="status" aria-live="polite"` to `#err`.
  - Remove `text-shadow:0 0 6px #0004` from `.sw`, and override `:root{--bg:#15161c;--ink:#eceef5}` in `@media (prefers-color-scheme: dark)`.

### 5. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 91)
- **Changes:** Add `test_transparent_png_composited_on_white()`, `test_decompression_bomb_returns_422(monkeypatch)`, `test_api_rejects_oversized_upload()`, and `test_index_accessibility_and_request_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 4. `ab-test-judge`
- **Path:** `D:\github local repo\wt\work-planner\projects\ab-test-judge`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Dark-Mode Verdict Contrast Failure and Light-Mode `--b` Contrast
- **File:** `static/index.html` (lines 8–21, 42, 49–50)
- **Changes:**
  - Add `--verdict-ink:#ffffff` in `:root` (line 10), and set `--verdict-ink:#0d1714` in both `@media (prefers-color-scheme: dark)` (lines 13–16) and `:root[data-theme="dark"]` (lines 18–21).
  - Update `.verdict` (line 49) to `color:var(--verdict-ink)` so `.verdict` and `.verdict.ok` stay high-contrast in dark mode.
  - Darken light-mode `--b` (line 10) from `#0d9488` to `#0f766e` (~5.4:1 on `#ffffff`).

### 2. Add `try/catch`, `r.ok` Checks, and Request-Order Guards in `go()`, `size()`, and `/peeking`
- **File:** `static/index.html` (lines 112, 150–186, 202–203)
- **Changes:**
  - Add `let goId = 0, sizeId = 0;`.
  - Wrap `go()` in `try/catch` with `const id = ++goId;` and `if (id !== goId) return;`; on error (`if (id === goId)`), show `'Could not analyse the test. Try again.'` and clear `#rates` / `#d`.
  - Update the `422` message in `go()` to `'Check the numbers: visitors must be at least 1 and 0 <= conversions <= visitors.'`.
  - In `size()`: add `const id = ++sizeId;`, check `r.ok` (distinguishing `422` validation errors from network/500 errors), and guard updates with `if (id !== sizeId) return;`.
  - In `fetch('/peeking')`: check `if (!r.ok) throw new Error(String(r.status));` before `r.json()`.
  - Add `aria-live="polite"` to `<p class="note" id="ss" ...>`.

### 3. Validate `alpha`/`power` in `sample_size()` and Make `/peeking` Cache Thread-Safe
- **File:** `src/abjudge/core.py` (lines 43–51) & `src/abjudge/api.py` (lines 45–52)
- **Changes:**
  - In `sample_size()`: add `if not 0 < alpha < 1 or not 0 < power < 1: raise ABError("alpha and power must be between 0 and 1")`.
  - In `api.py`: replace `_PEEK` mutation with `@lru_cache(maxsize=1)` on `_peeking_rates() -> dict[str, float]` returning `{str(k): false_positive_rate(k, trials=600) for k in (1, 5, 10)}` and return `{"rates": _peeking_rates()}` from `peeking()`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 58)
- **Changes:** Add `test_boundary_zero_and_full_conversions()`, `test_sample_size_invalid_alpha_power()`, `test_peeking_endpoint()`, and `test_index_contrast_and_error_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 5. `bloom-spellcheck`
- **Path:** `D:\github local repo\wt\work-planner\projects\bloom-spellcheck`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Add Error Handling, `r.ok` Checks, Request-Order Guard, and HTML Escaping
- **File:** `static/index.html` (lines 25–31)
- **Changes:**
  - Add `esc(s)` HTML-escaping helper and `let reqId = 0, ac = null;`.
  - In `go()`: abort any in-flight `ac`, create a new `AbortController()`, capture `const id = ++reqId;`, wrap `fetch` + `r.json()` in `try/catch` (ignoring `AbortError`), check `if (id !== reqId) return;`, and on `!r.ok` or network failure set `$('out').textContent` to `j.detail` or `'Could not check the text right now. Try again.'`.
  - Escape `u.word` and `u.suggestions` with `esc(...)` when building `#out` HTML.
  - In `fetch('/sample')`: check `if (!r.ok) throw new Error(String(r.status))` before `r.json()`, and append `.catch(() => { $('out').textContent = 'Sample text is unavailable right now.'; })`.

### 2. Fix Label Associations, Live Status Region, Focus Styles, and Long-Word Mobile Overflow
- **File:** `static/index.html` (lines 9–11, 18–19)
- **Changes:**
  - Add `for="t"` on the textarea label, `for="p"` on the range label, and `role="status" aria-live="polite"` on `#out`.
  - Add `overflow-wrap:anywhere` on `.out`, `.w`, `.s`, and visible focus styling `textarea:focus,input[type=range]:focus{outline:2px solid var(--cy);outline-offset:2px}`.

### 3. Bound `edits1` Word Length, Isolate `STRICT_P` Cache, and Specify UTF-8
- **File:** `src/bloomcheck/core.py` (lines 62, 108–121) & `src/bloomcheck/api.py` (line 34)
- **Changes:**
  - In `load_words()` (`core.py`, line 62): use `path.read_text(encoding="utf-8")`.
  - In `check_text()` (`core.py`, line 113): only generate `edits1(w)` when `len(w) <= 32` (otherwise `suggestions = []`).
  - In `core.py`: add `@lru_cache(maxsize=1) def strict_filter() -> Bloom: return build(load_words(), STRICT_P)` and use `strict_filter()` in `api.py` line 34.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 84)
- **Changes:** Add `test_long_unknown_word_skips_edits1()`, `test_strict_filter_cached_separately()`, and `test_index_accessibility_and_error_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 6. `birthday-countdown`
- **Path:** `D:\github local repo\wt\work-planner\projects\birthday-countdown`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode `--mute` Contrast, Singular/Plural `"day"`, and Long-Name Mobile Wrapping
- **File:** `static/index.html` (lines 5, 19, 23–27, 36)
- **Changes:**
  - Darken light-mode `--mute` (line 5) from `#7a6e5f` to `#63594c` (~5.8:1 contrast on `#f5efe3`).
  - Add `min-width:0;overflow-wrap:anywhere` to `.nm` (line 19).
  - In line 36, render `x.days===0?"":x.days===1?"day":"days"` inside `<small>`.

### 2. Add `try/catch`, `res.ok` Checks, and HTML Escaping
- **File:** `static/index.html` (lines 29, 31–38)
- **Changes:**
  - Add `role="status" aria-live="polite"` on `<p id="sub" ...>` (line 29).
  - Add `esc(s)` HTML-escaping helper and `getJson(url, opts)` checking `if (!r.ok) throw new Error(String(r.status));`.
  - Wrap lines 33–36 in `try/catch`, setting `#sub` to `"Could not load the birthday countdown. Refresh to try again."` on failure, and escape `x.name` with `esc(x.name)`.

### 3. Validate Non-Empty Person Names, Guard Year-9999 Overflow, and Use UTF-8
- **File:** `src/bdaycount/core.py` (lines 19, 36–41, 44–53, 58)
- **Changes:**
  - In `load()` (line 19): use `DATA.read_text(encoding="utf-8")`.
  - In `next_birthday()` (line 41): if `this < today` and `today.year >= 9999`, raise `BirthdayError("next birthday is out of supported year range")`.
  - In `upcoming()` (lines 46–51): validate `name = p["name"].strip()`; if `not name`, raise `BirthdayError("person name must not be empty")`.
  - In `calendar_order()` (line 58): parse each `p["born"]` once per item before sorting.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 60)
- **Changes:** Add `test_leap_day_when_today_is_leap_day()`, `test_empty_name_and_max_year_validation()`, and `test_index_contrast_and_error_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 7. `golden-hour-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\golden-hour-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix HTTP 500 Crash in `rule_of_thumb()` on Post-Midnight Sunsets (`(+1)`)
- **File:** `src/goldenhour/core.py` (lines 24, 139–154)
- **Changes:**
  - In `rule_of_thumb()` (`mins(s: str)`, lines 145–147): parse the `HH:MM` prefix and add `1440` when `"(+1)"` is present:
    `h, m = s.split(" ")[0].split(":"); return int(h) * 60 + int(m) + (1440 if "(+1)" in s else 0)`
  - In `load()` (line 24): use `DATA.read_text(encoding="utf-8")`.

### 2. Avoid Duplicate `plan()` Computation in `/plan`
- **File:** `src/goldenhour/core.py` (lines 139–141) & `src/goldenhour/api.py` (lines 38–43)
- **Changes:**
  - Add `real: dict[str, Any] | None = None` to `rule_of_thumb(day, lat, lon, tz, *, real=None)` so `real = real or plan(day, lat, lon, tz)`.
  - In `api.py` `run()`, compute `p = plan(...)` once and pass `real=p` to `rule_of_thumb(...)`.

### 3. Add `/sample` Error Handling, Request-Order Guard, and SVG Band Clamping
- **File:** `static/index.html` (lines 88–107, 113–146)
- **Changes:**
  - Add `let reqId = 0;` in `<script>`.
  - In `run()`: return early if `!DATA`; capture `const id = ++reqId;`; check `if (id !== reqId) return;` after `fetch` and `r.json()`, and guard `catch` with `if (id === reqId)`.
  - In `fetch('/sample')`: check `if (!r.ok) throw new Error(String(r.status));` before `r.json()`, and add `.catch(() => { $('err').textContent = 'Sample places are unavailable right now.'; })`.
  - In `drawStrip(p)` `band()`: clamp `const a = Math.min(1440, toMin(w[0])), b = Math.min(1440, toMin(w[1]));` and skip rendering if `b <= a`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 85)
- **Changes:** Add `test_reykjavik_post_midnight_rule_of_thumb_and_api()` and `test_index_error_guards_and_svg_clamping()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 8. `hall-booking-optimizer`
- **Path:** `D:\github local repo\wt\work-planner\projects\hall-booking-optimizer`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Dark-Mode Contrast on Accepted (`.bk.y`) and Declined (`.bk.n`) Booking Bars
- **File:** `static/index.html` (lines 8–17, 39–40)
- **Changes:**
  - Add `--navy-ink:#ffffff` in `:root` (line 10) and `--navy-ink:#0b1220` in `@media (prefers-color-scheme: dark)` (line 15) (~6.3:1 on `#6d93d1`).
  - Update `.bk.y` (line 39) to `color:var(--navy-ink)` and `.bk.n` (line 40) to `color:var(--ink)`.

### 2. Add `try/catch`, `res.ok` Checks, HTML Escaping, and Tighter Lane Packing
- **File:** `static/index.html` (lines 60–98)
- **Changes:**
  - Add `esc(s)` HTML-escaping helper and `getJson(url, opts)` checking `if (!r.ok) throw new Error(String(r.status));`.
  - Wrap the IIFE body in `try/catch`, showing `'Could not load the hall schedule. Refresh to try again.'` in `#l` on failure.
  - Sort a copy of `d.requests` by `(mn(a.start) - mn(b.start)) || (mn(a.end) - mn(b.end))` before lane assignment, and escape `q.name` with `esc(q.name)`.

### 3. Fix `_minutes()` Range Bug (`"09:99"`, `"10:-5"`), Blank Names, `NaN` Fees, and UTF-8 Reading
- **File:** `src/hallbook/core.py` (lines 32–55) & `src/hallbook/api.py` (line 60)
- **Changes:**
  - In `_minutes()`: validate `hh, mm = int(h), int(m)` and `0 <= hh <= 24 and 0 <= mm < 60 and not (hh == 24 and mm > 0)`.
  - In `build()`: require `r["name"].strip()` to be non-empty and check `not math.isfinite(r.fee) or r.fee < 0`.
  - Use `read_text(encoding="utf-8")` in `core.py` line 55 and `api.py` line 60.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 59–69, after line 79)
- **Changes:** Add `test_validation_time_name_and_fee_edges()`, `test_api_rejects_bad_minutes_and_blank_name()`, and `test_index_contrast_and_error_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 9. `recipe-scaler-shopping-list`
- **Path:** `D:\github local repo\wt\work-planner\projects\recipe-scaler-shopping-list`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Dark-Mode Contrast Failure on Selected Dish Chips and Prevent Grid/Flex Overflow
- **File:** `static/index.html` (lines 3–5, 15, 19, 22–24)
- **Changes:**
  - Add `--pop-ink:#ffffff` in `:root` (line 3) and `--pop-ink:#1c1119` in both `@media(prefers-color-scheme:dark)` (line 4) and `:root[data-theme="dark"]` (line 5) (~7.1:1 on `#f06ad0`).
  - Update `.pick label:has(input:checked)` (line 15) to `color:var(--pop-ink)`.
  - Use `minmax(0,1.6fr) minmax(0,1fr)` / `minmax(0,1fr)` in `.layout`, and `min-width:0` on `.card` and `input[type=range]`.

### 2. Add Error Handling, `r.ok` Checks, Request-Order Guard, and HTML Escaping
- **File:** `static/index.html` (lines 37–48)
- **Changes:**
  - Add `esc(s)` HTML-escaping helper and `let reqId = 0;`.
  - Wrap `init()` in `try/catch` checking `r.ok` on `fetch("/recipes")`, showing `'Could not load recipes. Refresh to try again.'` in `#list` on failure.
  - In `go()`: capture `const id = ++reqId;`, wrap `fetch("/shop", ...)` in `try/catch`, check `if (!r.ok) throw new Error(String(r.status));`, check `if (id !== reqId) return;`, and on error (`id === reqId`) set `$("list").textContent = "Could not update the shopping list. Try again."`, clearing `#tot` and `#note`.
  - Escape `n`, `x.item`, and `x.unit` with `esc(...)`.

### 3. Guard `on_hand` Against Negative / `NaN` / `inf` Values and Use UTF-8
- **File:** `src/cookscale/core.py` (lines 42, 63–76)
- **Changes:**
  - In `load()` (line 42): use `path.read_text(encoding="utf-8")`.
  - In `shopping_list()` (around line 67): validate each `(k, v)` in `on_hand.items()` with `if not math.isfinite(v) or v < 0: raise CookError(...)`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 74)
- **Changes:** Add `test_on_hand_rejects_negative_and_non_finite()`, `test_api_on_hand_reduces_total()`, and `test_index_contrast_and_error_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 10. `moon-phase-calendar`
- **Path:** `D:\github local repo\wt\work-planner\projects\moon-phase-calendar`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix `--mut` Contrast in Both Light and Dark Modes and Brighten Dark-Mode `--ac`
- **File:** `static/index.html` (lines 4, 15)
- **Changes:**
  - Darken `:root` `--mut` (line 4) from `#7a739e` to `#554e78` (~6.8:1 on `#f8f6ff`, ~6.0:1 on `#e9e6f5`).
  - Inside `@media (prefers-color-scheme: dark)` (line 15), override `:root{--mut:#b3add0;--ac:#9b87ff}` (~7.5:1 for `--mut` on `#22242d`, ~6.3:1 for `--ac` on `#15161c`).

### 2. Add `r.ok` Checks, Request-Order Guard, and Note Restoration
- **File:** `static/index.html` (lines 26–33)
- **Changes:**
  - Store `const NOTE = ...;` and `let reqId = 0;`.
  - In `load()`: capture `const id = ++reqId;`, check `if (!r.ok) throw new Error(String(r.status));`, check `if (id !== reqId) return;`, restore `$('note').textContent = NOTE;` on success, and guard `catch` with `if (id === reqId)`.
  - In `fetch('/accuracy')`: check `if (!r.ok) throw new Error(String(r.status));` before `r.json()`.

### 3. Add Navigation Button Labels, Focus Ring, and SVG Accessibility Attributes
- **File:** `static/index.html` (lines 8, 17, 25)
- **Changes:**
  - Add `aria-label="Previous month"` to `#p`, `aria-label="Next month"` to `#n`, and `aria-live="polite"` to `#ym`.
  - Add `.nav button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}`.
  - Add `aria-hidden="true"` to the `<svg>` returned by `moon()`.

### 4. Specify UTF-8 in `reference()` and Expand Test Coverage
- **File:** `src/moonphase/core.py` (line 91) & `tests/test_all.py` (after line 86)
- **Changes:**
  - In `core.py` line 91: use `DATA.read_text(encoding="utf-8")`.
  - In `tests/test_all.py`: add `test_year_boundaries()` and `test_index_contrast_accessibility_and_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 11. `playlist-arc-builder`
- **Path:** `D:\github local repo\wt\work-planner\projects\playlist-arc-builder`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Empty `points: []` Fallback Bug in `POST /build`
- **File:** `src/arcmix/api.py` (line 67)
- **Changes:** Change `points = body.points or ARCS.get(body.arc or "")` to `points = body.points if body.points is not None else ARCS.get(body.arc or "")` so `points: []` is rejected with HTTP `422` instead of silently falling back to the default arc.

### 2. Add `r.ok` Checks, Request-Order Guard in `build()`, Clear Stale UI on Error, and SVG Span Clamping
- **File:** `static/index.html` (lines 69, 80–88, 101–115)
- **Changes:**
  - Add `role="status" aria-live="polite"` to `<p class="label" id="count">Playlist</p>` (line 69).
  - Add `let reqId = 0, ac = null;`.
  - In `build()`: abort any previous `ac`, create a new `AbortController`, capture `const id = ++reqId;`, pass `signal: ac.signal`, ignore `AbortError` in `catch`, check `if (id !== reqId) return;`, and on `!r.ok` or error clear `$("chart").textContent = ""`, `$("stats").textContent = ""`, `$("list").textContent = ""` before setting `$("count").textContent`.
  - In the init IIFE (line 111): check `if (!ra.ok || !rm.ok) throw new Error("init")` before `.json()`.
  - In `chart()` (line 85): compute `const span = Math.max(d.total_s, ...d.tracks.map(t => t.start_s + t.duration_s), 1);` and scale `x0` / `w` against `span` so all bars stay within `L .. L + plotW`.

### 3. Expand Test Coverage
- **File:** `tests/test_api.py` (lines 20–29)
- **Changes:** Add assertions for `points: []` -> `422`, valid mood-filtered `/build` -> `200`, and `role="status"`, `AbortController`, `id !== reqId` in `GET /`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 12. `playlist-fitter`
- **Path:** `D:\github local repo\wt\work-planner\projects\playlist-fitter`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix `< 352px` Mobile Grid Overflow, Focus Ring, `r.ok` Checks, and HTML Escaping
- **File:** `static/index.html` (lines 9, 10, 18, 21–35)
- **Changes:**
  - Update `.row` (line 10) to `grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))`.
  - Add `button:focus-visible{outline:2px solid var(--ink);outline-offset:3px}` and `type="button"` on `<button id="go">`.
  - Add `esc(s)` HTML-escaping helper and `let reqId = 0;`.
  - In `onclick`: capture `const id = ++reqId;`, check `if (!r.ok) throw new Error(String(r.status));` on both `/sample` and `/fit`, check `if (id !== reqId) return;`, escape `x.title` with `esc(x.title)`, and guard `catch` with `if (id === reqId)`.

### 2. Harden `build()` Validation, Specify UTF-8 in `load()`, and Fix `pyproject.toml` Package Name
- **File:** `src/playfit/core.py` (lines 26–32, 68) & `pyproject.toml` (line 2)
- **Changes:**
  - Change `name = "transit-pass-chooser"` in `pyproject.toml` line 2 to `name = "playlist-fitter"`.
  - In `build()` (`core.py`, lines 29–31): validate `isinstance(s["title"], str)` and `s["title"].strip()` non-empty, and `isinstance(s["seconds"], int) and not isinstance(s["seconds"], bool)` (raising `PlaylistError` otherwise).
  - In `load()` (`core.py`, line 68): use `path.read_text(encoding="utf-8")`.

### 3. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 63–77)
- **Changes:** Add `test_validation_title_and_seconds_types()` and `test_index_responsive_focus_and_fetch_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 13. `potluck-dish-matcher`
- **Path:** `D:\github local repo\wt\work-planner\projects\potluck-dish-matcher`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Bound Total Dish Slots (`MAX_SLOTS`), Fix `#` in Category Names, and Harden `_check()` / `load()`
- **File:** `src/potluck/core.py` (lines 17, 20–35, 47, 76)
- **Changes:**
  - Add `MAX_SLOTS = 500`. In `_slots()`, validate that every count is an `int` (not `bool`) `>= 1` and `sum(needs.values()) <= MAX_SLOTS` (else raise `PotluckError`).
  - Use `slot.rsplit("#", 1)[0]` in `match()` (line 47) and `_report()` (line 76) so category names containing `#` match properly.
  - In `_check()` (lines 29–35): require `isinstance(g["name"], str) and g["name"].strip()` and `isinstance(g["can"], list) and all(isinstance(c, str) for c in g["can"])`.
  - In `load()` (line 17): use `DATA.read_text(encoding="utf-8")`.

### 2. Add `r.ok` Checks, `#cmp` Live Region, and `.col` `min-width:0`
- **File:** `static/index.html` (lines 17–18, 27, 32–33)
- **Changes:**
  - Add `min-width:0` on `.col` and `overflow-wrap:anywhere` on `.col h3`.
  - Add `role="status" aria-live="polite"` to `<section class="cmp" id="cmp">`.
  - Add `getJson(u, o)` checking `if (!r.ok) throw new Error(String(r.status));` and use it for `/sample` and `/match`.

### 3. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 67–84)
- **Changes:** Add `test_validation_bounds_and_types()`, `test_api_rejects_excessive_slots()`, and `test_index_a11y_and_fetch_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 14. `sudoku-coach`
- **Path:** `D:\github local repo\wt\work-planner\projects\sudoku-coach`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Critical `UNITS` Column Bug
- **File:** `src/sudokucoach/core.py` (line 18)
- **Changes:** Change line 18 from `+ [[r * 9 + c for c in range(9)] for r in range(9)]` (duplicate of row units) to `+ [[r * 9 + c for r in range(9)] for c in range(9)]`, restoring column constraints in `consistent()`, `PEERS`, `solve()`, `count_solutions()`, `generate()`, and `find_hint()`.

### 2. Fix Selected-Cell Error/Digit Contrast in Light and Dark Modes
- **File:** `static/index.html` (lines 4–5)
- **Changes:**
  - In light `:root` (line 4): darken `--red` from `#c0392b` to `#a93226`.
  - In dark mode (line 5): set `--red:#ff8a7a` and `--hl:#453910` (~5.4:1 contrast on selected cells).

### 3. Add `try/catch`, `r.ok` Checks, and `type="button"`
- **File:** `static/index.html` (lines 20, 24–26, 32, 34–38)
- **Changes:**
  - Set `b.type = "button"` on grid/pad buttons and `type="button"` on `#nw`, `#ht`, `#ck`, `#sv`.
  - Wrap `load()`, `#ht`, `#ck`, and `#sv` in `try/catch` calling `say("Could not reach the server. Try again.")`, and check `if (!r.ok)` in `load()` and `#sv`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 24–36, after line 116)
- **Changes:** Add column-duplicate rejection test, explicit column-uniqueness assertion in `test_solver_solves_the_classic_example_correctly()`, and `test_index_contrast_and_error_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 15. `sleep-cycle-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\sleep-cycle-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode `--mute` Contrast Failure, Add Dark Mode, and Fix `input` Text Color
- **File:** `static/index.html` (lines 5–14)
- **Changes:**
  - Darken light-mode `--mute` (line 5) to `#6c4f3d` (~5.7:1 on `#f3e3d0`) and add `--clay-ink:#ffffff`.
  - Set `color:var(--ink)` on `input` (line 9), `color:var(--clay-ink)` on `button` (line 10), and add `:focus-visible{outline:2px solid var(--clay);outline-offset:2px}`.
  - Add `@media (prefers-color-scheme: dark){:root{--bg:#1c1410;--ink:#f5e9de;--clay:#e27a54;--clay-ink:#1c1410;--mute:#c2ab99;--line:#4a372c}}`.

### 2. Add `try/catch`, `r.ok` Check, Stale `#w8` Clearing, and Accessibility Attributes
- **File:** `static/index.html` (lines 18–28)
- **Changes:**
  - Add `type="button"` to `#go` and `aria-live="polite"` to `<ol id="out">`.
  - Wrap `run()` in `try/catch` (setting `#out` to `"<li>Could not calculate bedtimes. Try again.</li>"` and clearing `#w8` on failure), check `r.ok` before `.json()`, and clear `#w8` in the `!r.ok || !r.options` branch (keeping `422` showing `"Use HH:MM, e.g. 06:45"` while `>=500`/network errors hit `catch`).
  - Add `document.getElementById("w").onkeydown = e => { if (e.key === "Enter") run(); };`.

### 3. Guard `fixed_hours_check()` Settings and Use UTF-8 in `load()`
- **File:** `src/sleepcycle/core.py` (lines 18, 50–54)
- **Changes:**
  - In `load()` (line 18): use `DATA.read_text(encoding="utf-8")`.
  - In `fixed_hours_check()` (line 52): add `if latency < 0 or cycle < 30: raise SleepError("bad settings")`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 39–52)
- **Changes:** Add `fixed_hours_check("22:45", "06:45", 8.0, cycle=0)` -> `SleepError`, `/sample` endpoint check, and `test_index_contrast_dark_mode_and_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 16. `text-diff-viewer`
- **Path:** `D:\github local repo\wt\work-planner\projects\text-diff-viewer`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode Contrast Failures (`--mut`, `--deld`, `--addd`) and Add Dark Mode
- **File:** `static/index.html` (lines 4–15)
- **Changes:**
  - Extract hardcoded surface/highlight colors into `:root` (`--card:#fffdf8;--row-line:#f0eadc;--empty:#f7f3ea;--delm:#f3a99c;--addm:#9fd397`) and darken light-mode text accents: `--mut:#635c51`, `--deld:#b23a27`, `--addd:#2d6a28`.
  - Add `@media (prefers-color-scheme: dark){:root{--bg:#161513;--ink:#ede8df;--mut:#afa79b;--card:#1f1d1a;--line:#3a352d;--row-line:#2c2822;--empty:#191714;--del:#4a231e;--deld:#ff8f7e;--delm:#75332b;--add:#1e3a21;--addd:#7fd479;--addm:#2f5e34}}`.

### 2. Add `try/catch`, `r.ok` Checks, Request-Order Guard, and Accessibility Attributes
- **File:** `static/index.html` (lines 9, 18–19, 23–31)
- **Changes:**
  - Add `for="a"` / `for="b"` on the editor `<label>`s, `role="status" aria-live="polite"` on `<p class="sum" id="sum">`, and `textarea:focus-visible{outline:2px solid var(--deld);outline-offset:2px}`.
  - Add `let reqId = 0;`. Wrap `go()` in `try/catch` with `const id = ++reqId;`, check `if (id !== reqId) return;`, and on error (`id === reqId`) set `#sum` to `'Could not compute the diff. Try again.'` and clear `#t`.
  - Check `if (!r.ok) throw new Error(String(r.status));` on `fetch('/sample')` and append `.catch(() => { $('sum').textContent = 'Sample texts are unavailable right now.'; })`.

### 3. Specify UTF-8 in `samples()` and Expand Test Coverage
- **File:** `src/textdiff/core.py` (line 130) & `tests/test_all.py` (lines 64–69)
- **Changes:**
  - In `core.py` line 130: use `read_text(encoding="utf-8")` for `a.txt` and `b.txt`.
  - In `tests/test_all.py`: add `test_identical_diff_api_and_unequal_block_pairing()` and `test_index_contrast_dark_mode_and_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 17. `tictactoe-minimax`
- **Path:** `D:\github local repo\wt\work-planner\projects\tictactoe-minimax`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix In-Flight Double-Click Bug, Reset Race Condition, and Missing Error Handling
- **File:** `static/index.html` (lines 17–25)
- **Changes:**
  - Add `let busy = false, reqId = 0;`.
  - In `reset()`: increment `reqId`, set `busy = false`, and reset `board`, `over`, `#msg`, `draw()`.
  - In `$('b').onclick`: guard `if (i === undefined || over || busy) return;`, save `const prev = board;`, set `busy = true; const id = ++reqId;`, wrap `fetch('/move?board=' + board)` in `try/catch`, check `if (!r.ok) throw new Error(String(r.status))`, check `if (id !== reqId) return;`, restore `board = prev; draw(); $('msg').textContent = 'Could not reach the server. Try again.';` on error (`id === reqId`), and clear `busy = false` in `finally` (`id === reqId`).
  - In `fetch('/stats')` (line 24): check `if (!r.ok) throw new Error(String(r.status))` and add `.catch(() => { $('f').textContent = 'Search stats are unavailable right now.'; })`.

### 2. Add Screen-Reader Labels, Live Status Region, `type="button"`, and `:focus-visible` Outlines
- **File:** `static/index.html` (lines 8–10, 14, 18)
- **Changes:**
  - Add `button:focus-visible{outline:3px solid var(--o);outline-offset:2px}` in `<style>`.
  - Add `role="status" aria-live="polite"` on `<div id="msg">` and `type="button"` on `<button class="reset" id="r">`.
  - In `draw()` (line 18): add `type="button"` and `aria-label="Row ${Math.floor(i/3)+1} column ${i%3+1}: ${c==='.'?'empty':c}"` to each cell `<button>`.

### 3. Make `/stats` Caching Thread-Safe and Expand Test Coverage
- **File:** `src/tttmini/api.py` (lines 35–42) & `tests/test_all.py` (lines 83–89)
- **Changes:**
  - Replace `_STATS` with `@lru_cache(maxsize=1) def _cached_stats() -> dict[str, int]: return count_nodes()` and return `_cached_stats()` from `stats()`.
  - Add `test_index_a11y_and_error_guards()` in `tests/test_all.py`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 18. `word-ladder-solver`
- **Path:** `D:\github local repo\wt\work-planner\projects\word-ladder-solver`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Add Error Handling, `r.ok` Checks, and Request-Order Guard
- **File:** `static/index.html` (lines 23–33)
- **Changes:**
  - Add `let reqId = 0;` in `<script>`.
  - Wrap `go()` in `try/catch` with `const id = ++reqId;`, check `if (id !== reqId) return;`, and on error (`id === reqId`) set `#msg` to `'Could not solve the word ladder. Try again.'` and clear `#lad` / `#st`.
  - In `fetch('/examples')`: check `if (!r.ok) throw new Error(String(r.status));`, add `.catch(() => { $('ch').textContent = ''; })`, and call `go()` unconditionally so the default `"cold -> warm"` ladder still loads if `/examples` fails.

### 2. Add Input Labels, `type="button"`, Live Status Region, and `:focus-visible` Ring
- **File:** `static/index.html` (lines 9–11, 19–20, 32)
- **Changes:**
  - Add `button:focus-visible,input:focus-visible{outline:3px solid var(--acc);outline-offset:2px}` in `<style>`.
  - Add `aria-label="Start word"` to `#a`, `aria-label="Target word"` to `#z`, `type="button"` to `#go` and chip buttons, and `role="status" aria-live="polite"` to `#msg`.

### 3. Reuse Precomputed `buckets(WORDS)` in `api.py` and Specify UTF-8 in `load_words()`
- **File:** `src/wordladder/core.py` (lines 22, 62–65, 81–86) & `src/wordladder/api.py` (lines 11, 28–29)
- **Changes:**
  - In `load_words()` (`core.py`, line 22): use `path.read_text(encoding="utf-8")`.
  - Add optional `index: dict[str, list[str]] | None = None` to `bfs()` and `bidirectional()` (`b = index if index is not None else buckets(words)`).
  - In `api.py`: precompute `BUCKETS = buckets(WORDS)` once at module load and pass `index=BUCKETS` in `ladder()`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 68)
- **Changes:** Add `test_api_same_word_and_case_insensitive()` and `test_index_a11y_and_error_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 19. `word-hive-solver`
- **Path:** `D:\github local repo\wt\work-planner\projects\word-hive-solver`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode `--mute` / Pangram Point Contrast and Add Dark Mode
- **File:** `static/index.html` (lines 5, 11, 13)
- **Changes:**
  - Darken light-mode `--mute` (line 5) to `#63552d` (~6.3:1 on `#fff8e1`) and add `--honey-ink:#3b2a00`.
  - Add `.words li.pg small{color:var(--honey-ink)}` and `color:var(--honey-ink)` on `.hx.mid` and `.words li.pg`.
  - Add `@media (prefers-color-scheme: dark){:root{--bg:#19160d;--ink:#f5ecd2;--honey:#f0bc14;--honey-ink:#19160d;--cell:#2b2619;--mute:#b9ac84}}`.

### 2. Add `try/catch`, `r.ok` Checks, HTML Escaping, and Remove Dead `pos` Variable
- **File:** `static/index.html` (lines 18, 21–31)
- **Changes:**
  - Add `role="status" aria-live="polite"` on `<div class="stat" id="stat">`.
  - Add `esc(s)` HTML-escaping helper and `getJson(u, o)` checking `if (!r.ok) throw new Error(String(r.status));`.
  - Remove the unused `pos` array on line 25, wrap the IIFE in `try/catch` setting `document.getElementById("sub").textContent = "Could not load the word hive. Refresh to try again."`, and escape `others[i]`, `s.center`, and `w.word` with `esc(...)`.

### 3. Specify UTF-8 in `load()` and Expand Test Coverage
- **File:** `src/wordhive/core.py` (line 18) & `tests/test_all.py` (lines 63–68)
- **Changes:**
  - In `core.py` line 18: use `DATA.read_text(encoding="utf-8")`.
  - In `tests/test_all.py`: add `test_api_sample_and_custom_words()` and `test_index_contrast_dark_mode_and_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 20. `transit-pass-chooser`
- **Path:** `D:\github local repo\wt\work-planner\projects\transit-pass-chooser`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode `--accent` Contrast, Add Dark Mode, and Add Focus Ring
- **File:** `static/index.html` (lines 5, 9, 13)
- **Changes:**
  - Darken light-mode `--accent` (line 5) from `#d1495b` to `#b53244` (~5.6:1 on `#fffaf0`) and add `--bar-bg:#c9c2b0` (used on `.bar`).
  - Add `button:focus-visible{outline:3px solid var(--accent);outline-offset:2px}`.
  - Add `@media (prefers-color-scheme: dark){:root{--bg:#131922;--ink:#eef1f6;--accent:#ff7b8a;--card:#1b2432;--line:#3b4b63;--bar-bg:#2d3b50}}`.

### 2. Add `try/catch`, `r.ok` Checks, Request-Order Guard, HTML Escaping, and Accessibility Attributes
- **File:** `static/index.html` (lines 17, 20–31)
- **Changes:**
  - Add `type="button"` on `#go` and `aria-live="polite"` on `<div id="out">`.
  - Add `esc(s)` HTML-escaping helper and `let reqId = 0;`.
  - In `onclick`: capture `const id = ++reqId;`, check `r.ok` on both `/sample` and `/choose`, check `if (id !== reqId) return;`, escape `x.name` with `esc(x.name)`, and in `catch (e)` (`id === reqId`) set `out.innerHTML = "<p>Could not evaluate the fare options. Try again.</p>"`.

### 3. Guard Against Non-Finite Fares (`NaN`/`inf`), Blank Rider Names, and Missing UTF-8 Encoding
- **File:** `src/farepass/core.py` (lines 43–64) & `src/farepass/api.py` (line 39)
- **Changes:**
  - Import `math` in `core.py` and replace line 48 with `if any(not math.isfinite(v) or v <= 0 for v in (f.single, f.day_pass, f.week_pass, f.month_pass, f.weekly_cap)): raise FareError("fares must be positive finite numbers")`.
  - In `build()` (line 57): validate `isinstance(r["name"], str) and r["name"].strip()` else `raise FareError("rider name must not be empty")`.
  - Use `read_text(encoding="utf-8")` in `core.py` line 64 and `api.py` line 39.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 60–67, 78–79)
- **Changes:** Add `test_validation_non_finite_fares_and_blank_name()` and `test_index_contrast_dark_mode_and_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 21. `typing-speed-coach`
- **Path:** `D:\github local repo\wt\work-planner\projects\typing-speed-coach`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode Contrast (`--mut`, `--bad`) and Add Dark Mode
- **File:** `static/index.html` (lines 4–15, 35)
- **Changes:**
  - Darken light-mode `--mut` to `#5f547a` and `--bad` to `#b51d33`, and extract surface/highlight colors into `:root` (`--sub-bg:#ffd9de;--miss-bg:#ffeaa7;--miss-bd:#e1a100;--key-bg:#f0eaff;--vio-ink:#ffffff`).
  - Add `@media (prefers-color-scheme: dark){:root{--bg:#13111c;--ink:#efeafd;--vio:#a688ff;--vio-ink:#13111c;--ok:#5ad19b;--bad:#ff8091;--card:#1c1929;--mut:#b0a5cb;--sub-bg:#4a1d27;--miss-bg:#4a3910;--miss-bd:#e6b84c;--key-bg:#272238}}`, update `.drill span` to `color:var(--vio-ink)`, and update line 35 SVG `stroke`/`fill` to `var(--vio)` and `var(--ink)`.

### 2. Add `try/catch`, `r.ok` Checks, `flex-wrap`, and Accessibility Attributes
- **File:** `static/index.html` (lines 12, 21, 25–38)
- **Changes:**
  - Add `flex-wrap:wrap` on `.stats` and `role="img" aria-label="Net WPM over 5 sessions"` on `<svg id="sv">`.
  - Escape `e` in `title="expected ${esc(e)}"` (escaping `"` in `esc()`) and `w` in `esc(w)` on line 33.
  - Add `getJson(u, o)` checking `r.ok`, and wrap `main()` in `try/catch` setting `$('cf').textContent = 'Could not load typing analysis. Refresh to try again.'`.

### 3. Guard `align()`/`analyse()` Against Huge Inputs & Non-Finite `seconds`, and Use UTF-8 in `load_*`
- **File:** `src/typecoach/core.py` (lines 17–22, 56–60) & `src/typecoach/api.py` (lines 17–20)
- **Changes:**
  - Import `math` in `core.py`. In `analyse()`: add `if len(target) > 2000 or len(typed) > 2000: raise TypingError("text is limited to 2000 characters")` and `if not math.isfinite(seconds) or seconds <= 0: raise TypingError("seconds must be a positive finite number")`.
  - In `api.py` `Attempt`: add `Field(max_length=2000)` on `target` and `typed` and `Field(gt=0, le=86400)` on `seconds`.
  - Use `read_text(encoding="utf-8")` in `core.py` lines 18 and 22.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 72–87)
- **Changes:** Add `test_validation_non_finite_and_length()` and `test_index_contrast_dark_mode_and_guards()`, then verify with `PYTHONPATH=src pytest && ruff check .`.

---
## 22. `waiting-room-simulator`
- **Path:** `D:\github local repo\wt\work-planner\projects\waiting-room-simulator`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Add `try/catch`, `r.ok` Checks, Request-Order Guard, Timer Cleanup, and Canvas `NaN` Guard
- **File:** `static/index.html` (lines 102–124, 141–145)
- **Changes:**
  - Add `let reqId = 0, ac = null;`.
  - Update `post(p, b, signal)` to check `if (!r.ok) throw new Error(String(r.status)); return r.json();`.
  - In `refresh()`: abort previous `ac`, create a new `AbortController`, capture `const id = ++reqId;`, wrap `Promise.all([...])` in `try/catch` (ignoring `AbortError`), check `if (id !== reqId) return;`, and on error (`id === reqId`) set `$("verdict").textContent = "Could not run the simulation. Try again.";`, clearing `#kpis`, `#rec`, and `#hours`.
  - Call `clearTimeout(timer)` in `#play` and `#scrub` handlers and at the start of `tick()`.
  - In `draw()` (lines 105 & 117): guard `if (!w || !h || !trace) return;` and compute `const denom = Math.max(0.01, cur.end - cur.start), frac = Math.min(1, Math.max(0, (t - cur.start) / denom));`.

### 2. Validate `target_min`, `servers` Upper Bound, and Non-Finite Inputs in `GET /erlang`
- **File:** `src/waitsim/api.py` (lines 143–156)
- **Changes:** Import `math` and validate `math.isfinite(...)`, positive `arrivals_per_hour`/`mean_service_min`/`target_min`, and `1 <= servers <= 100`, raising `HTTPException(422, ...)` otherwise.

### 3. Expand Test Coverage
- **File:** `tests/test_api.py` (lines 21–28, after line 42)
- **Changes:** Add `/erlang` validation assertions (`target_min=0`, `servers=101`, `arrivals_per_hour="nan"`) and `test_index_error_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 23. `sms-spam-shield`
- **Path:** `D:\github local repo\wt\work-planner\projects\sms-spam-shield`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Dark-Mode `.msg.spam .bub` Contrast and Light-Mode `--green` Contrast
- **File:** `static/index.html` (lines 4–5, 10, 13)
- **Changes:**
  - In `:root` (line 4): set `--green:#197a3a;--green-ink:#ffffff;--red-ink:#ffffff`.
  - In `@media(prefers-color-scheme:dark)` (line 5): add `--green-ink:#10201a;--red-ink:#180707`.
  - Update `.msg.spam .bub` (line 10) to `color:var(--red-ink)` and `button` (line 13) to `color:var(--green-ink)`.

### 2. Add `try/catch`, `r.ok` Checks, Empty `ex` Guard, Request-Order Guard, and Button `type="button"`
- **File:** `static/index.html` (lines 21, 25, 27–37)
- **Changes:**
  - Add `type="button"` to `#go` and `#ex`, and `aria-live="polite"` to `#p`.
  - Add `let reqId = 0;` and `getJson(u, o)` checking `if (!r.ok) throw new Error(String(r.status));`.
  - In `check(text)`: capture `const id = ++reqId;`, wrap `getJson("/predict", ...)` in `try/catch`, check `if (id !== reqId) return;`, and on error (`id === reqId`) set `$("why").textContent = "Could not check the message. Try again.";`.
  - In `$("ex").onclick`: guard `if (!ex.length) return;`.
  - Remove dead `ex.sort(() => 0);` and wrap `/examples` + `/metrics` fetches in `try/catch` showing `"Metrics unavailable right now."` in `#m` on failure.

### 3. Specify UTF-8 and `newline=""` in `load_csv()` and Expand Test Coverage
- **File:** `src/spamshield/core.py` (line 92) & `tests/test_all.py` (lines 69–76)
- **Changes:**
  - In `core.py` line 92: use `with path.open(encoding="utf-8", newline="") as f:`.
  - Add `test_index_contrast_and_error_guards()` in `tests/test_all.py`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 24. `sorting-race`
- **Path:** `D:\github local repo\wt\work-planner\projects\sorting-race`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode `--co` Contrast Failures, Add Dark Mode, and Fix Mobile Table/Lane Overflow
- **File:** `static/index.html` (lines 4–11, 16)
- **Changes:**
  - Darken light-mode `--co` to `#b93822` (~5.4:1 on `--bg:#f1fbf7`, ~5.8:1 on `--card:#fff`) and add `--best-bg:#d8f4ea;--ink-inv:#ffffff` (used on `button`, `th`, and `td.best`).
  - Add `@media (prefers-color-scheme: dark){:root{--bg:#0d1915;--ink:#e5f4ee;--ink-inv:#0d1915;--co:#ff8873;--mint:#44d1af;--card:#142620;--ln:#27453a;--best-bg:#1c4738}}`.
  - Add `#tb{overflow-x:auto}` and `@media(max-width:600px){.lane{grid-template-columns:1fr auto}.lane canvas{grid-column:1/-1;order:3}}`.

### 2. Fix `few-unique` Canvas Bar Scaling, Add Error Handling, Race Guard, and Accessibility
- **File:** `static/index.html` (lines 14–15, 20–29)
- **Changes:**
  - In `draw()` (line 22): scale by `const maxV = Math.max(...arr, 1);` so `bh = (v + 1) / (maxV + 1) * (h - 4)`.
  - Add `aria-label="Comparison step"` on `#sl`, `type="button"` on `#go`, `aria-live="polite"` on `#t`, and `:focus-visible{outline:3px solid var(--co);outline-offset:2px}`.
  - Add `let reqId = 0;` and wrap `load()` and `fetch('/options')` in `try/catch` with `r.ok` checks and `if (id !== reqId) return;`, showing `"Could not load the sorting race. Try again."` in `#t` on failure.

### 3. Expand Test Coverage
- **File:** `tests/test_all.py` (after line 88)
- **Changes:** Add `test_api_race_all_kinds()` and `test_index_contrast_responsive_and_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 25. `weather-outfit-picker`
- **Path:** `D:\github local repo\wt\work-planner\projects\weather-outfit-picker`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix `NaN`/`inf` Crash in `validate()`, Cache `/evaluation`, and Specify UTF-8 in `load()`
- **File:** `src/outfitpick/core.py` (lines 22, 87–92) & `src/outfitpick/api.py` (lines 24–26, 34–36)
- **Changes:**
  - In `load()` (`core.py`, line 22): use `with path.open(encoding="utf-8", newline="") as fh:`.
  - In `validate()` (`core.py`, lines 88–92): add `if not (math.isfinite(temp_c) and math.isfinite(wind_kph) and math.isfinite(rain_mm)): raise OutfitError("weather values must be finite numbers")`.
  - In `api.py`: cache `_eval = lru_cache(maxsize=1)(core.evaluate)` and return `_eval()` from `evaluation()`.

### 2. Add Mobile Responsive Slider Layout, Error Handling, Race Guard, and Accessibility
- **File:** `static/index.html` (lines 5, 8, 16–20, 25–33)
- **Changes:**
  - Add `@media(max-width:520px){body{padding:16px}.row{grid-template-columns:1fr auto}.row input[type=range]{grid-column:1/-1;order:3}}` and `input[type=range]:focus-visible{outline:2px solid var(--sky);outline-offset:3px}`.
  - Add `for="t"`, `for="w"`, `for="r"` on the 3 labels and `aria-live="polite"` on `.card.res`.
  - Add `let reqId = 0, ac = null;`. In `go()`: abort previous `ac`, create new `AbortController`, capture `const id = ++reqId;`, wrap `fetch('/recommend', ...)` in `try/catch` (ignoring `AbortError`), check `if (!r.ok) throw new Error(String(r.status))`, check `if (id !== reqId) return;`, and on error (`id === reqId`) set `$('cf').textContent = 'Could not get recommendation. Try again.'`.
  - In `fetch('/evaluation')`: check `if (!r.ok) throw new Error(String(r.status))` and append `.catch(() => { $('ev').textContent = 'Evaluation metrics unavailable right now.'; })`.

### 3. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 60–66, after line 75)
- **Changes:** Add non-finite `nan`/`inf` checks in `test_validation()` and `test_index_a11y_responsive_and_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 26. `weekly-menu-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\weekly-menu-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix Light-Mode `--mute` Contrast Failure, Add Dark Mode, and Prevent Mobile Grid Blowout
- **File:** `static/index.html` (lines 5–12)
- **Changes:**
  - Darken light-mode `--mute` (line 5) to `#4a5d50` (~5.4:1 on `--leaf:#dcebd9`, ~6.4:1 on `--bg:#fbfaf5`), and add `--card:#ffffff;--green-ink:#ffffff` (used on `.bad` and `.day h3`).
  - Add `@media(prefers-color-scheme:dark){:root{--bg:#101914;--ink:#e5f2ea;--green:#459663;--green-ink:#0b140f;--leaf:#1a2b21;--red:#f06a4d;--mute:#9eb5a6;--card:#17241c}}`.
  - Update `.week` to `repeat(7,minmax(0,1fr))` / `repeat(2,minmax(0,1fr))`, and add `min-width:0;overflow-wrap:anywhere` on `.day`.

### 2. Add `try/catch`, `r.ok` Checks, HTML Escaping, and Live Region
- **File:** `static/index.html` (lines 15–23)
- **Changes:**
  - Add `aria-live="polite"` on `<div class="week" id="week">` and `role="status" aria-live="polite"` on `<div class="bad" id="bad">`.
  - Add `esc(s)` HTML-escaping helper and `getJson(u, o)` checking `if (!r.ok) throw new Error(String(r.status));`.
  - Wrap the IIFE in `try/catch` setting `document.getElementById("bad").textContent = "Could not plan the weekly menu. Refresh to try again."` and escape `x.day`, `x.name`, `x.protein`, and `v` with `esc(...)`.

### 3. Enforce Unique Dish Names, Bound `PlanIn.dishes`, and Specify UTF-8 in `load()`
- **File:** `src/menuplan/core.py` (lines 18, 29–38) & `src/menuplan/api.py` (line 19)
- **Changes:**
  - In `load()` (`core.py`, line 18): use `DATA.read_text(encoding="utf-8")`.
  - In `plan()` (`core.py`, line 38): validate `if len({d["name"] for d in dishes}) != len(dishes): raise MenuError("dish names must be unique")`.
  - In `api.py` `PlanIn` (line 19): add `Field(min_length=1, max_length=100)` on `dishes`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 59–63, after line 71)
- **Changes:** Add duplicate-dish-name `MenuError`/`422` checks and `test_index_contrast_dark_mode_and_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---
## 27. `unit-price-checker`
- **Path:** `D:\github local repo\wt\work-planner\projects\unit-price-checker`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Fix `.tag.best small` Contrast Failure and Add Dark Mode
- **File:** `static/index.html` (lines 5, 10)
- **Changes:**
  - Darken `--mute` in `:root` (line 5) to `#3f3f3f`, and extract `--best:#9be564` into `:root` (used on `.tag.best`).
  - Add `@media(prefers-color-scheme:dark){:root{--bg:#121316;--ink:#f0f1f4;--red:#c9241b;--tag:#332f14;--best:#1d3b18;--mute:#b9bcc4}}`.

### 2. Add `try/catch`, `r.ok` Checks, HTML Escaping, and Live Region
- **File:** `static/index.html` (lines 15–23)
- **Changes:**
  - Add `aria-live="polite"` on `<div class="shelf" id="out">` and `role="status" aria-live="polite"` on `<div class="note" id="note">`.
  - Add `esc(s)` HTML-escaping helper and `getJson(u, o)` checking `if (!r.ok) throw new Error(String(r.status));`.
  - Wrap the IIFE in `try/catch` setting `document.getElementById("note").textContent = "Could not compare unit prices. Refresh to try again."` and escape `x.name` with `esc(x.name)`.

### 3. Fix Non-Finite `price`/`qty` Crash, `ZeroDivisionError` on Tiny Unit Prices, and UTF-8
- **File:** `src/unitprice/core.py` (lines 27, 30–39, 54–56)
- **Changes:**
  - Import `math` and use `DATA.read_text(encoding="utf-8")` in `load()`.
  - In `per_100()` (line 36): check `if not (math.isfinite(price) and math.isfinite(qty)) or price <= 0 or qty <= 0: raise PriceError(...)`.
  - In `rank()` (line 56): guard `r["extra_pct"] = round((r["per_100"] / best - 1) * 100, 1) if best > 0 else 0.0`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py` (lines 47–63)
- **Changes:** Add `test_non_finite_and_tiny_unit_price()` and `test_index_contrast_dark_mode_and_guards()`, then verify with `PYTHONPATH=src pytest -q && ruff check .`.

---

## 28. `town-bridge-finder`
- **Path:** `D:\github local repo\wt\work-planner\projects\town-bridge-finder`
- **Approved By:** Agent 2 (`plan-critic`) after 1 revision cycle

### 1. Core Graph, Validation & Exact Typing
- **File:** `src/townbridge/core.py` (lines 16–38, 97, 103, 112–126)
- **Changes:**
  - Add `Town.__post_init__` (lines 16–20) to raise `TownError` on non-finite coordinates (`not math.isfinite(x) or not math.isfinite(y)`), missing road endpoints, self-loops (`a == b`), or duplicate undirected roads (`frozenset((a, b))`).
  - Update `load_town()` (lines 31–38) to read with `encoding="utf-8"` and wrap `OSError`, `json.JSONDecodeError`, `KeyError`, `TypeError`, and `ValueError` into `TownError`.
  - In `best_new_roads()` (lines 112–126): return `[]` if `top <= 0`, track `components_left = len(components(adj2))` alongside `bridges_left`, and sort by `(r["components_left"], r["bridges_left"], r["road"])`.
  - Replace `tuple(sorted(e))` with `(min(a, b), max(a, b))` at lines 97 and 103 to remove `# type: ignore[misc]`, and add `class RoadSuggestion(TypedDict)` for `best_new_roads()` so line 125 sorts cleanly without `# type: ignore[arg-type, return-value]`.

### 2. Backend Startup Caching & `/close` Endpoint Validation
- **File:** `src/townbridge/api.py` (lines 11, 20–33)
- **Changes:**
  - Compute `(BRIDGES, CUTS) = tarjan(TOWN.adjacency())`, `SUGGESTIONS = best_new_roads(TOWN)`, and `COMPONENTS = len(components(TOWN.adjacency()))` once at startup/lifespan instead of recomputing per request, and include `bridge_count`, `junction_count`, and `component_count` in `GET /town`.
  - In `close(a: str, b: str)` (lines 27–33): strip `a` and `b`, raise `HTTPException(400, "invalid road endpoints")` if `not a or not b or a == b`, and keep unknown-road `TownError` as `HTTPException(404, str(e))`.

### 3. Frontend Contrast, Dark Mode, Race-Condition Guard & Accessibility
- **File:** `static/index.html` (lines 4, 7, 13, 15, 18, 22, 24–30)
- **Changes:**
  - Darken `--red` in `:root` (line 4) to `#a83222` (~5.5:1 on `--card:#f4f0dc`), update `cols` (line 22) to `['#49622b', '#a83222', '#2c6384', '#7d5712']` (>= 5.2:1 with `#fff`), and replace `<b style="color:#c4402f">` (line 28) with `<b class="split-alert">` using `color: var(--red)`.
  - Add `@media (prefers-color-scheme: dark)` overriding `--paper:#171612`, `--card:#22201a`, `--ink:#ece6d3`, `--riv:#6cb0d6`, `--red:#f27463`, `--grn:#8fb85c`, `--junc:#f3c34c` (with `#171612` stroke on `.pl.j circle`), and `--closed:#7a766a`.
  - In `pick(a, b)` (lines 27–28): add an `AbortController` (`activeCtrl`) + monotonic `reqId` guard to abort prior `/close` fetches and ignore stale responses/`AbortError`; use `encodeURIComponent`, check `response.ok` on `/town` and `/close`, show loading/error states in `#res` and `#sug`, and escape HTML in `innerHTML` interpolations.
  - Add `role="img"` and `aria-label`/`<title>` on `<svg id="m">` (line 18); add `tabindex="0"`, `role="button"`, `aria-label`, focus-visible outline, and `Enter`/`Space` handling on `.hit` elements (lines 25, 29), plus click-again-to-reopen and a "Clear closure" button in `#res`.
  - Use `font-size: clamp(24px, 5vw, 36px)` on `h1` (line 7), `overflow-wrap: anywhere` on `.side`, and widen `viewBox` to `-4 -4 118 104` to prevent edge-label clipping.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_load_town_errors`, `test_town_validation_and_edge_cases`, `test_best_new_roads_edge_cases`, and `test_api_edge_cases`, then verify with `pytest -q && ruff check .`.

---

## 29. `trail-pack-optimizer`
- **Path:** `D:\github local repo\wt\work-planner\projects\trail-pack-optimizer`
- **Approved By:** Agent 2 (`plan-critic`) after 1 revision cycle

### 1. Core Optimizer & Data Validation
- **File:** `src/packlist/optimizer.py` (lines 28, 33, 73–89, 123–126, 155, 169, 174–187, 195)
- **Changes:**
  - Wire `Trip.people` into `consumables(trip)` (lines 123–126): `food = FOOD_G_PER_PERSON_DAY * trip.days * trip.people` and `water = WATER_G * trip.people * (2 if trip.sun and trip.min_temp_c > 10 else 1)`, and update the `Trip.limit_kg` comment (line 33) to clarify it covers total carried weight for `people`.
  - In `load_gear()` (lines 73–89): wrap `OSError`, `pd.errors.ParserError`, and `ValueError` into `PackError`; reject empty or duplicate `id`s, `weight_g <= 0`, and negative or non-finite `utility`.
  - Guard `_greedy()` (line 155) and `optimise()` (line 195) sort keys with `max(i.weight_g, 1)` against `ZeroDivisionError`.
  - Use `limit_g = round(trip.limit_kg * 1000)` at line 169 instead of `int(...)`, and when `budget < 0` (lines 174–187), set both `utility` and `greedy_utility` to `round(sum(i.utility for i in required), 2)`.

### 2. Backend Redundancy & Explicit Guards
- **File:** `src/packlist/api.py` (lines 35–37, 69–74, 100–102)
- **Changes:**
  - In `pack()` (lines 70–74): reuse `p` when `delta == 0` instead of re-running `optimise(app.state.gear, trip)`.
  - In `lifespan()` (line 36): catch `(OSError, ValueError, PackError)` from `load_gear()` and raise `RuntimeError(f"Failed to load gear catalogue: {exc}") from exc`.
  - In `index()` (line 102): verify `index_path.is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Dark-Mode Contrast, Race-Condition Guard & Accessibility
- **File:** `static/index.html` (lines 17–20, 34, 42, 44, 67, 97, 100, 105–110)
- **Changes:**
  - Give `.limit span` (line 42) `background: var(--surface); color: var(--ink); padding: 1px 4px; border-radius: 4px;` so `"limit"` over pastel `.weigh` bars maintains >= 12:1 contrast in dark mode.
  - Replace hardcoded `#2b9a67` on `input[type=range]` (line 34) and the active curve dot (line 100) with `--accent` (`#2b9a67` light, `#4cd495` dark).
  - In `run()` (lines 105–108): add an `AbortController` + `reqId` guard, wrap `fetch("/pack")` in `try/catch`, check `r.ok`, and display errors in `#notes` (ignoring `AbortError`).
  - Add `aria-live="polite"` on `#notes` (line 67) and `#total`, render a fallback `<text>` inside `#curve` when `pts.length <= 1` (line 97), and add `overflow-wrap: anywhere` on `ul.gear li span` (line 44).

### 4. Expand Test Coverage
- **File:** `tests/test_optimizer.py`, `tests/test_api.py`
- **Changes:** Add `test_load_gear_validation`, `test_optimise_edge_cases`, and `test_people_scales_consumables` in `tests/test_optimizer.py`, plus `test_api_boundary_and_infeasible` in `tests/test_api.py`, then verify with `pytest -q && ruff check .`.

---

## 30. `appliance-power-cost`
- **Path:** `D:\github local repo\wt\work-planner\projects\appliance-power-cost`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Non-Finite Guards, UTF-8 `load()`, and `report()` Optimization
- **File:** `src/powercost/core.py` (lines 16–54)
- **Changes:**
  - In `load()` (lines 16–17): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `PowerError`.
  - In `kwh_per_month()` (lines 20–24) and `cost()` (lines 27–33): add `math.isfinite` checks for `watts`, `hours`, `share`, and all three tariff rates (`peak`, `off_peak`, `flat`), raising `PowerError`.
  - In `report()` (lines 36–54): compute `kwh = kwh_per_month(a, days)` once per appliance row instead of 4 times, and validate `isinstance(a.get("name"), str) and a["name"].strip()`.

### 2. Backend Typed `TariffIn` Schema, `/sample` Caching & `index()` Guard
- **File:** `src/powercost/api.py` (lines 18–21, 32–34, 45–47)
- **Changes:**
  - Replace `tariff: dict[str, float]` on `HomeIn` (line 20) with `TariffIn(BaseModel)` requiring finite non-negative `peak`, `off_peak`, and `flat` (`Field(ge=0, allow_inf_nan=False)`).
  - Cache `load()` (or load in app lifespan) instead of re-reading `data/home.json` on every `GET /sample` (lines 32–34).
  - Check `(ROOT / "static" / "index.html").is_file()` in `index()` (lines 45–47) and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Zero-Max Guard, HTTP `ok` Checks, Race Guard & Accessibility
- **File:** `static/index.html` (lines 9–19, 25, 29, 33–50)
- **Changes:**
  - In `render(r)` (lines 25, 29): guard `mx === 0` with `mx ? x.cost / mx * 100 : 0` to prevent `NaN%` bar widths when all costs are zero.
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` (line 39) and `fetch("/report")` (line 34).
  - Add an `AbortController` + `reqId` guard in `report()` (lines 33–36) to ignore stale responses/`AbortError`, and guard `const item = S.appliances.find(q => q.name === n); if (!item) return;` (line 48).
  - Add `aria-live="polite"` on `#tot` (line 19), `:focus-visible { outline: 2px solid var(--lime); outline-offset: 2px; }`, `min-height: 36px; cursor: pointer;` on `.tog` (line 15), and `overflow-wrap: anywhere` on `.row > div:first-child` (lines 9–10).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_negative_tariff_rejected`, `test_zero_hours_and_zero_rate_report`, `test_api_tariff_validation_and_missing_keys`, and `test_index_guards_zero_max_and_http_errors`, then verify with `pytest -q && ruff check .`.

---

## 31. `autocomplete-trie-search`
- **Path:** `D:\github local repo\wt\work-planner\projects\autocomplete-trie-search`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Trie, Validation & Clean Typing
- **File:** `src/autocomp/core.py` (lines 28–34, 46–96, 99–109, 112–123)
- **Changes:**
  - In `Trie.add()` (lines 28–34): raise `SearchError` if `not word.strip()` or `score < 0`.
  - In `Trie.prefix()` (lines 46–52) and `Trie.fuzzy()` (lines 54–76): return `[]` immediately if `k <= 0`, `max_dist < 0`, or `not q` in `fuzzy()`.
  - In `typo()` (lines 99–109): raise `SearchError("word must have at least 2 characters")` when `len(w) < 2` (avoiding `i = -1` `IndexError` at line 106).
  - In `load()` (lines 91–96): open with `encoding="utf-8"` and wrap `(OSError, KeyError, ValueError)` into `SearchError`.
  - In `evaluate()` (lines 112–123): guard `n == 0` before dividing `base / n` and `hit / n`.
  - Define `SuggestItem(TypedDict)` and `SuggestResponse(TypedDict)` for `Trie.suggest()` (lines 78–88) so `evaluate()` (line 122) no longer needs `# type: ignore[union-attr]`.

### 2. Backend `/evaluation` Caching, Query Bound & `index()` Guard
- **File:** `src/autocomp/api.py` (lines 28, 35–37, 40–42)
- **Changes:**
  - Decorate `evaluation()` (or a helper) with `@lru_cache(maxsize=1)` (lines 35–37) instead of re-reading `data/cities.csv` and running 612 `suggest()` calls per request.
  - Add `max_length=100` to `q: str = Query(..., max_length=100)` (line 28).
  - In `index()` (lines 40–42): check `if not STATIC.is_file(): raise HTTPException(404, "index.html not found")`.

### 3. Frontend Error Handling, `AbortController`, XSS Safety & Accessibility
- **File:** `static/index.html` (lines 4–18, 22–30)
- **Changes:**
  - In `go()` (lines 23–28): add an `AbortController` to cancel in-flight `/suggest` requests (keeping `const my=++seq`), check `if (!resp.ok) throw new Error(...)`, wrap in `try/catch` (ignoring `AbortError`), and display an error message in `#mode`.
  - In `fetch('/evaluation')` (line 30): check `r.ok` and add `.catch()` fallback text in `#ev`.
  - Escape HTML (`esc()`) for `x.name` in `innerHTML` (line 28).
  - Replace hardcoded `border-bottom: 1px solid #214a3c` (line 12) with `var(--line)` (`#214a3c` dark, `#d5e6dd` light), add `aria-label="Search cities"` on `<input id="q">` (line 18), use `font-size: clamp(28px, 6vw, 40px)` on `h1` (line 7), and add `gap: 12px; flex-wrap: wrap;` on `li` (line 12).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_core_validation_and_edge_cases`, `test_api_q_max_length_and_evaluation`, and `test_index_accessibility_and_error_handling`, then verify with `pytest -q && ruff check .`.

---

## 32. `bag-weight-balancer`
- **Path:** `D:\github local repo\wt\work-planner\projects\bag-weight-balancer`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, UTF-8 `load()`, and Backpointer DP
- **File:** `src/bagbalance/core.py` (lines 17–30, 45–50, 64–65)
- **Changes:**
  - In `_items()` (lines 21–30) and `over_limit()` (lines 64–65): reject `bool` or non-`int` weights (`isinstance(r["g"], bool) or not isinstance(r["g"], int)`), empty/non-string `name` (`not isinstance(r.get("name"), str) or not r["name"].strip()`), and `limit_g <= 0` with `BagError`.
  - In `load()` (lines 17–18): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `BagError`.
  - In `balance()` (lines 45–50): replace `reach: dict[int, frozenset[int]]` with a backpointer map `parent: dict[int, tuple[int, int]]` (`sum -> (prev_sum, item_idx)`) and reconstruct `in_a` once for `target`.

### 2. Backend Typed `ItemIn` Schema, `/sample` Caching & `index()` Guard
- **File:** `src/bagbalance/api.py` (lines 18–21, 31–33, 37–47, 50–52)
- **Changes:**
  - Define `ItemIn(BaseModel)` with `name: str = Field(min_length=1)` and `g: int = Field(gt=0, le=100_000)` on `BalanceIn.items: list[ItemIn] = Field(min_length=2, max_length=60)` (passing dumped dicts to `balance()`/`alternate()`).
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `BagError` into `HTTPException(500, ...)`).
  - In `index()` (lines 50–52): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Dark-Mode `.over` Contrast, HTTP `ok` Checks, XSS Escaping & Accessibility
- **File:** `static/index.html` (lines 5–6, 12–13, 17, 22–35)
- **Changes:**
  - Fix dark-mode `.bag h3.over` contrast (lines 6, 12) by darkening `--red` in dark mode to `#c93822` (~5.0:1 with `#fff`) or setting `.bag h3.over` text color to `#0b1d33`.
  - Replace hardcoded `#0d2b4a` (line 12) and `#c7d6e6` (line 13) with CSS variables `--hdr` (`#0d2b4a` light, `#1b3b5f` dark) and `--line` (`#c7d6e6` light, `#284466` dark).
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` (line 25) and `fetch("/balance")` (line 26).
  - Add an `esc()` helper to escape `i.name` and `t` inside `bag()` (line 22) before `innerHTML` insertion.
  - Add `aria-live="polite"` on `#sub` (line 17) — preserving `role="status"` count for `test_results_are_announced` — and add `gap: 8px` + `overflow-wrap: anywhere` on `.bag li` (line 13).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_core_validation_edge_cases`, `test_balance_backpointer_accuracy`, `test_api_item_validation`, and `test_index_contrast_and_safety`, then verify with `pytest -q && ruff check .`.

---

## 33. `bake-sale-pricer`
- **Path:** `D:\github local repo\wt\work-planner\projects\bake-sale-pricer`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Metadata, Core Validation & Finite Float Guards
- **File:** `pyproject.toml` (line 4), `src/bakeprice/core.py` (lines 42–48, 51–55, 76–78, 84–86)
- **Changes:**
  - Fix copy-pasted `description` in `pyproject.toml` (line 4) to `"Fit a constant-elasticity demand curve to bake-sale history and pick the profit-maximising price"`.
  - In `fit()` (lines 51–55), `best_price()` (lines 76–78), and `cost_plus_price()` (lines 84–86): add `math.isfinite` checks for `s.price`, `cost`, and `markup` (requiring `cost > 0`, `markup >= 0`), raising `PricingError`.
  - In `load()` (lines 42–48): open with `encoding="utf-8"` and wrap `(OSError, KeyError, ValueError)` into `PricingError`.

### 2. Backend Input Bounds, `/sample` Caching & `index()` Guard
- **File:** `src/bakeprice/api.py` (lines 19, 24–25, 41–48, 80–82)
- **Changes:**
  - Add `min_length=1` on `ItemIn.name` (line 24) and `allow_inf_nan=False` on `SaleIn.price` (line 19) and `ItemIn.unit_cost` (line 25).
  - Cache `load(DATA)` with `@lru_cache(maxsize=1)` (wrapping `PricingError` into `HTTPException(500, ...)`) for `GET /sample` (lines 41–48), and check `(ROOT / "static" / "index.html").is_file()` in `index()` (lines 80–82), raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast Fixes, Division Guards, HTTP `ok` Checks & XSS Safety
- **File:** `static/index.html` (lines 4–5, 9, 14, 21–22, 25, 27–30)
- **Changes:**
  - Replace hardcoded `.total b` `color:#ffd1de` (line 9) with `--tot-accent` (`#ffd1de` light on `#5b3028`, `#9c1b47` dark on `#fde9ee`).
  - In light `:root` (line 4): darken `--mint` to `#1d7a5c` and `--mute` to `#6e4e48` for WCAG AA contrast.
  - Guard `(x1 - x0 || 1)` and `(y1 || 1)` in `chart()` (line 21), guard `tp > 0` before `(tb / tp - 1) * 100` (line 29), and flip SVG marker `text-anchor` to `"end"` when `X(p) > W - 80` (line 25).
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` and `fetch("/price")` (line 27), and escape `it.name` via `esc()` in `chart()` (line 22) and `<h2>` (line 30).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_cost_plus_validation`, `test_api_empty_name_returns_422`, and `test_index_contrast_and_safety`, then verify with `pytest -q && ruff check .`.

---

## 34. `bill-timing-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\bill-timing-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Simulation & Validation
- **File:** `src/billtime/core.py` (lines 16–23, 41, 53)
- **Changes:**
  - In `_check()` (lines 20–23) and `balances()` (line 41): reject `NaN`/`inf` in `it["amount"]` and `month["opening_balance"]` via `math.isfinite`, and reject empty/non-string `it["name"]` (`BillError`).
  - In `suggest_moves()` (line 53): raise `BillError` if `max_shift < 0`.
  - In `load()` (lines 16–17): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `BillError`.

### 2. Backend `EntryIn` Schema, `/sample` Caching & `index()` Guard
- **File:** `src/billtime/api.py` (lines 18–22, 33–35, 49–51)
- **Changes:**
  - Define `EntryIn(BaseModel)` with `name: str = Field(min_length=1, max_length=60)`, `day: int = Field(ge=1, le=62)`, `amount: float = Field(ge=0, allow_inf_nan=False)`, and set `opening_balance: float = Field(allow_inf_nan=False)` plus `max_length=200` on `income` and `bills`.
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `BillError` into `HTTPException(500, ...)`), and in `index()` (lines 49–51) check `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Empty-Shortfall Guard, Division Guards, Theme Variables & Accessibility
- **File:** `static/index.html` (lines 9, 11, 15–16, 19, 25–30)
- **Changes:**
  - In `draw()` (line 19): guard `(bal.length - 1 || 1)` and `(hi - lo || 1)` to prevent `NaN` SVG coordinates.
  - At line 29: branch cleanly when `r.shortfalls` is empty (`d.length === 0`) to display `"No overdrawn days."` instead of `day undefined` and `lowest Infinity`.
  - Replace hardcoded `#cfc9bd` shadow (line 9), `#bbb` axis stroke (line 11), and `#e8553d`/`#2b7a5b` polyline strokes (line 27) with CSS variables (`--shadow`, `--axis`, `var(--coral)`, `var(--ok)`).
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` (line 25) and `fetch("/check")` (line 26), and escape HTML (`esc()`) on bill keys in `#tb` (line 30).
  - Add `role="img"` + `aria-label` on `<svg id="a">` and `<svg id="b">` (lines 15–16), and `aria-live="polite"` on `#ta` (line 15) and `#tb` (line 16).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_edge_cases`, `test_api_entry_validation`, and `test_index_guards_and_theme_vars`, then verify with `pytest -q && ruff check .`.

---

## 35. `board-game-dice-odds`
- **Path:** `D:\github local repo\wt\work-planner\projects\board-game-dice-odds`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `monte_carlo` Validation & `presets()` Robustness
- **File:** `src/diceodds/core.py` (lines 88–94, 112–113)
- **Changes:**
  - In `monte_carlo()` (lines 88–94): raise `DiceError("trials must be positive")` if `trials < 1`.
  - In `presets()` (lines 112–113): read `PRESETS.read_text(encoding="utf-8")`, wrap `(OSError, json.JSONDecodeError)` into `DiceError`, and use `cast(list[dict[str, object]], ...)` to remove `# type: ignore[no-any-return]`.

### 2. Backend `/presets` Caching, `target` Bounds & `index()` Guard
- **File:** `src/diceodds/api.py` (lines 21–23, 27, 34–36)
- **Changes:**
  - Cache `core.presets()` with `@lru_cache(maxsize=1)` (wrapping `DiceError` into `HTTPException(500, ...)`) for `GET /presets` (lines 21–23).
  - Bound `target` in `odds()` (line 27) with `target: int | None = Query(None, ge=-10_000, le=10_000)`.
  - In `index()` (lines 34–36): verify `STATIC.is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Border Variables, Accessibility & `AbortController`
- **File:** `static/index.html` (lines 4–5, 8–11, 18–19, 22–26, 30, 32)
- **Changes:**
  - In SVG bar rendering (line 30): replace hardcoded `#f2b632` / `#4a3d78` with `var(--gold)` and `var(--bar)` (`#4a3d78` dark, `#c7bce6` light), and darken light-mode `--gold` to `#9a6600` (>= 4.7:1 on `#ffffff`).
  - Replace hardcoded `#4a3d78` borders on `.pre button` (line 8), `input` (line 9), and `.card` (line 11) with `var(--line)` (`#4a3d78` dark, `#d2c9eb` light).
  - Add `for="e"` and `for="t"` on `<label>` elements (line 18), `role="img" aria-label="Probability distribution bar chart"` on `<svg id="sv">`, and `aria-live="polite"` on `#big` (line 19).
  - Escape `j.detail` (or set via `textContent`) at line 26, add an `AbortController` in `go()` (lines 22–26, keeping `const my=++seq`, ignoring `AbortError` in `catch` at line 32), use `encodeURIComponent(t)` at line 24, and add `max-width: 100%` on `input` (line 9).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_monte_carlo_validation`, `test_api_target_bounds`, and `test_index_accessibility_and_bar_colors`, then verify with `pytest -q && ruff check .`.

---

## 36. `book-club-picker`
- **Path:** `D:\github local repo\wt\work-planner\projects\book-club-picker`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Empty-Title Guard & Consistent Plurality Tie-Breaking
- **File:** `src/clubpick/core.py` (lines 10–17, 76–85)
- **Changes:**
  - In `check()` (lines 10–17): reject empty or whitespace-only book titles (`any(not isinstance(b, str) or not b.strip() for b in books)`) with `VoteError`.
  - In `tally()` (lines 76–85): compute `pl = plurality(books, ballots)` once instead of twice, and pick `min(pl.items(), key=lambda kv: (-kv[1], kv[0]))[0]` so plurality ties break alphabetically ascending consistently with `schulze()`.

### 2. Backend `BallotIn.voter` Bound, `/sample` Caching & `index()` Guard
- **File:** `src/clubpick/api.py` (lines 20, 37–39, 50–52)
- **Changes:**
  - Add `min_length=1` on `BallotIn.voter` (line 20).
  - Cache `ballots.json` loading with `@lru_cache(maxsize=1)` using `encoding="utf-8"` (wrapping `(OSError, json.JSONDecodeError)` into `HTTPException(500, ...)`) for `GET /sample` (lines 37–39).
  - In `index()` (lines 50–52): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Responsive Grid, HTTP `ok` Checks, XSS Escaping & Accessibility
- **File:** `static/index.html` (lines 13, 22–30)
- **Changes:**
  - Update `.row` (line 13) to `grid-template-columns: minmax(0, 1.6fr) 3fr minmax(3.5ch, auto)` and add `overflow-wrap: anywhere` on `.row > span:first-child`.
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` (line 23) and `fetch("/tally")` (line 25).
  - Add `esc()` and escape `k`, `d.winner`, `d.plurality_winner`, and `b` before `innerHTML` interpolation in `bars()` (line 22), `#win` (line 27), and `#or` (line 29).
  - Add `aria-hidden="true"` on decorative `.bar` spans (line 22).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_core_empty_book_and_plurality_tie`, `test_api_empty_voter_rejected`, and `test_index_safety_and_responsive_grid`, then verify with `pytest -q && ruff check .`.

---

## 37. `bookshelf-filler`
- **Path:** `D:\github local repo\wt\work-planner\projects\bookshelf-filler`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, Float Accumulation Tolerance & UTF-8 `load()`
- **File:** `src/shelffill/core.py` (lines 16–34, 43–46, 59, 75, 85)
- **Changes:**
  - In `_books()` (lines 21–34): reject `NaN`/`inf` in `width`, `thickness`, and `height` via `math.isfinite`, and reject empty/non-string `title` (`ShelfError`).
  - In `optimal()` (line 59) and `greedy()` (line 75): use `used > width + 1e-9` / `used + t > width + 1e-9` to prevent spurious splits from float accumulation, and round `used`, `total_height`, and `height_saved` to 2 decimal places (lines 43–46, 85).
  - In `load()` (lines 16–18): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `ShelfError`.

### 2. Backend `BookIn` Schema, `/sample` Caching & `index()` Guard
- **File:** `src/shelffill/api.py` (lines 18–20, 31–33, 44–46)
- **Changes:**
  - Define `BookIn(BaseModel)` with `title: str = Field(min_length=1, max_length=120)`, `thickness: float = Field(gt=0, allow_inf_nan=False)`, `height: float = Field(gt=0, allow_inf_nan=False)`, and set `shelf_width: float = Field(gt=0, allow_inf_nan=False)` + `books: list[BookIn] = Field(min_length=1, max_length=500)` on `In`.
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `ShelfError` into `HTTPException(500, ...)`), and in `index()` (lines 44–46) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Spine Contrast, Overflow Guard, Accessibility & `AbortController`
- **File:** `static/index.html` (lines 12, 14, 19, 23, 28–34)
- **Changes:**
  - Change `.bk` (line 14) `color: #fff9` to `color: #fff` and darken the three bright `pal` entries (line 23) to `#964f12`, `#1d756a`, and `#a33353` (>= 5.5:1 contrast).
  - Add `overflow-x: auto` on `.case` (line 12).
  - Add `for="w"` on `<label>Shelf width</label>` (line 19), `aria-live="polite"` on `#sv` and `#err` (line 19), and `:focus-visible { outline: 2px solid var(--gold); outline-offset: 2px; }`.
  - Add an `AbortController` in `run()` (lines 29–32, ignoring `AbortError`), check `if (!r.ok) throw new Error(...)` in `fetch('/sample')` (line 34), and escape `t` via `esc()` in `draw()` (line 28).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_float_tolerance`, `test_api_book_validation`, and `test_index_accessibility_and_overflow`, then verify with `pytest -q && ruff check .`.

---

## 38. `cache-policy-lab`
- **Path:** `D:\github local repo\wt\work-planner\projects\cache-policy-lab`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Policy `size` Guards & Trace/Curve Bounds
- **File:** `src/cachelab/core.py` (lines 12, 27, 41, 57, 78–93, 103–105)
- **Changes:**
  - In `fifo()`, `lru()`, `lfu()`, and `optimal()` (lines 12, 27, 41, 57): raise `CacheError("size must be at least 1")` when `size < 1`.
  - In `make_trace()` (lines 78–93): raise `CacheError` if `n < 1` or `keys < 1`.
  - In `curve()` (lines 103–105): raise `CacheError` if `not sizes` or `any(s < 1 for s in sizes)`.

### 2. Backend `/curve` Caching & `index()` Guard
- **File:** `src/cachelab/api.py` (lines 22–27, 30–32)
- **Changes:**
  - Cache `(kind, seed)` curve computation with `@lru_cache(maxsize=32)` in `hit_curve()` (lines 22–27).
  - In `index()` (lines 30–32): verify `(STATIC / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Dark-Mode Accent Contrast, `AbortController` & Accessibility
- **File:** `static/index.html` (lines 4–5, 7–8, 14, 19–22, 30)
- **Changes:**
  - Override `--a: #b892ff` in `@media (prefers-color-scheme: dark)` (line 5) for >= 6.7:1 contrast on `h1 em`.
  - In `load()` (lines 19–22, 30): add an `AbortController` (keeping `const my=++seq`, ignoring `AbortError` in `catch`), use `encodeURIComponent(kind)`, and check `if (!r.ok) throw new Error(...)` before `r.json()`.
  - Add `role="img" aria-label="Cache hit rate by cache size chart"` on `<svg id="s">` (line 14), `aria-live="polite"` on `#say` (line 14), `flex-wrap: wrap` on `.tabs` (line 8), and `:focus-visible { outline: 3px solid var(--a); outline-offset: 2px; }`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_policy_and_trace_validation`, `test_api_seed_bounds_and_caching`, and `test_index_accessibility_and_dark_accent`, then verify with `pytest -q && ruff check .`.

---

## 39. `cafe-demand-forecaster`
- **Path:** `D:\github local repo\wt\work-planner\projects\cafe-demand-forecaster`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Forecasting Validation & UTF-8 `load()`
- **File:** `src/cafecast/core.py` (lines 22–25, 57–62, 79–81, 88–92)
- **Changes:**
  - In `fit()` (line 61): reject `NaN`/`inf` via `any(not math.isfinite(v) or v < 0 for v in y)` (`ForecastError`).
  - In `evaluate()` (lines 88–92): validate `holdout >= 1` and `len(y) - holdout >= 3 * SEASON` (`ForecastError`).
  - In `seasonal_naive()` (lines 79–81): raise `ForecastError` if `len(y) < SEASON` or `h < 0`.
  - In `load()` (lines 22–25): open with `encoding="utf-8"` and wrap `(OSError, KeyError, ValueError)` into `ForecastError`.

### 2. Backend Input Bounds, Caching & `index()` Guard
- **File:** `src/cafecast/api.py` (lines 21, 33–35, 38–41, 52–54)
- **Changes:**
  - Update `In.sold` (line 21) to `min_length=21` (matching `3 * SEASON`).
  - Cache `evaluate()` and `load()` with `@lru_cache(maxsize=1)` for `GET /evaluation` and `GET /sample` (lines 33–41).
  - In `index()` (lines 52–54): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast Fixes, HTTP `ok` Checks, Division Guards & Accessibility
- **File:** `static/index.html` (lines 4–6, 12–13, 16, 18, 24, 26, 31–32)
- **Changes:**
  - Replace hardcoded `#err` `color: #c23a63` (line 13) with `color: var(--err)` (`#b52b54` light, `#ff8fb0` dark, >= 5.8:1), and darken light-mode `--pink` (line 4) to `#c23a63` (~4.9:1 on `#fffaf4`).
  - Check `if (!resp.ok) throw new Error(...)` on `fetch('/evaluation')` (line 24), `fetch('/sample')` (line 31), and `fetch('/plan')` (line 32).
  - Guard `(n - 1 || 1)` and `(hi - lo || 1)` in `x()`/`y()` (line 26).
  - Add `role="img" aria-label="Sales history and 14-day forecast chart"` on `<svg id="ch">` (line 16), `aria-live="polite"` on `#m` (line 18), and `padding: clamp(14px, 4vw, 28px)` on `body` (line 6).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_holdout_validation`, `test_api_short_sold_and_evaluation_cache`, and `test_index_contrast_and_accessibility`, then verify with `pytest -q && ruff check .`.

---

## 40. `campus-faq-search`
- **Path:** `D:\github local repo\wt\work-planner\projects\campus-faq-search`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `k` Guard, UTF-8 `load()` & `evaluate()` Empty-Query Guard
- **File:** `src/faqsearch/core.py` (lines 24–26, 57–67, 78–91)
- **Changes:**
  - In `Index.search()` (lines 57–67): raise `SearchError("k must be at least 1")` if `k < 1`.
  - In `load()` (lines 24–26): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `SearchError`.
  - In `evaluate()` (lines 90–91): guard `if not qs: raise SearchError("no evaluation queries")` before dividing by `n`.

### 2. Backend `/metrics` Caching, `In.k` Parameter & `index()` Guard
- **File:** `src/faqsearch/api.py` (lines 19–20, 31–46)
- **Changes:**
  - Cache `evaluate()` with `@lru_cache(maxsize=1)` for `GET /metrics` (lines 31–33).
  - Add `k: int = Field(default=3, ge=1, le=20)` on `In` (lines 19–20) and pass `body.k` to `INDEX.search(body.query, body.k)` (line 39).
  - In `index()` (lines 44–46): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast Fixes, Mobile Overflow, Accessibility & XSS Safety
- **File:** `static/index.html` (lines 4–5, 8–14, 17–18, 21, 25–26)
- **Changes:**
  - Replace hardcoded `.bar` `background: #fff` (line 8) with `background: var(--card)` and set `color: var(--ink)` on `input` (line 9).
  - Darken light-mode `--b` to `#088199` (>= 4.5:1 on `button` with `#fff`), and in dark mode set `button { color: #15132e }` on `#8b8cf5`/`#22c3dd`, `#err { color: #ff8a7e; }`, and `.sc` to `#5b5880` (light) / `#b6b2e0` (dark).
  - Add `min-width: 0` on `input` (line 9) and tighten button padding at `@media (max-width: 480px)`.
  - Add `aria-label="Search campus FAQs"` on `<input id="q">` (line 17), `aria-live="polite"` on `#out` and `#err` (line 18), and render `.chips` (line 21) as `<button type="button">` elements (updating `.chips` CSS accordingly).
  - Check `if (!r.ok) throw new Error(...)` in `fetch('/metrics')` (line 26) and HTML-escape (`esc()`) `x.question`/`x.answer` in `#out` (line 25).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_search_k_and_load_validation`, `test_api_search_k_and_metrics_cache`, and `test_index_accessibility_and_dark_contrast`, then verify with `pytest -q && ruff check .`.

---

## 41. `carry-on-capsule`
- **Path:** `D:\github local repo\wt\work-planner\projects\carry-on-capsule`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, UTF-8 `load()`, and `best_capsule` Allocation Optimization
- **File:** `src/capsule/core.py` (lines 33–35, 38–50, 89–93)
- **Changes:**
  - In `validate()` (lines 47–49): reject empty or whitespace-only `i.name` (`if not isinstance(i.name, str) or not i.name.strip(): raise CapsuleError(...)`).
  - In `load()` (lines 33–35): read `path.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError, KeyError, TypeError, ValueError)` into `CapsuleError`.
  - In `best_capsule()` (lines 89–93): compute `w = sum(items[k].g for k in range(n) if mask >> k & 1)` first and `continue` if `w > limit_g`, only building `chosen` for feasible subsets.

### 2. Backend `GarmentIn.name` Bound, `/sample` Caching & `index()` Guard
- **File:** `src/capsule/api.py` (lines 30, 53–55, 71–73)
- **Changes:**
  - Add `min_length=1` on `GarmentIn.name` (line 30).
  - Cache `DATA.read_text(encoding="utf-8")` parsing with `@lru_cache(maxsize=1)` (wrapping `(OSError, json.JSONDecodeError)` into `HTTPException(500, ...)`) for `GET /sample` (lines 53–55).
  - In `index()` (lines 71–73): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Mobile Grid, Stamp Clearance, HTTP `ok` & XSS Safety
- **File:** `static/index.html` (lines 4, 10, 12, 17, 20, 25, 29)
- **Changes:**
  - Darken light-mode `--mute` (line 4) to `#545047` (~6.5:1 on `--bg: #ece7dc`), and replace `<span class="chip" style="opacity:.5">none</span>` (line 29) with `color: var(--mute)` (no `opacity: .5`).
  - Update `.tickets` (line 10) to `grid-template-columns: repeat(auto-fit, minmax(min(270px, 100%), 1fr))` and add `padding-right: 76px` on `.top` (line 12) so `.stamp` never overlaps card titles.
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` and `fetch("/capsule")` (line 25), escape garment names (`esc(n)`) in `.chips` (line 29), and update `.sub` (line 20) from `d.items.length` and `d.limit_g`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_validate_empty_name_and_load_error`, `test_api_empty_garment_name`, and `test_index_contrast_and_safety`, then verify with `pytest -q && ruff check .`.

---

## 42. `cellular-automata-lab`
- **Path:** `D:\github local repo\wt\work-planner\projects\cellular-automata-lab`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `complexity` & `classify` Validation
- **File:** `src/cellauto/core.py` (lines 41–44, 75–91)
- **Changes:**
  - In `complexity()` (lines 41–44): raise `AutomataError("rows must not be empty")` if `not data`.
  - In `classify()` (lines 75–91): raise `AutomataError("max_gens must be non-negative")` if `max_gens < 0`.

### 2. Backend Query Bounds, `/patterns` Caching & `index()` Guard
- **File:** `src/cellauto/api.py` (lines 35–58)
- **Changes:**
  - Add `n: int = Query(8, ge=1, le=256)` on `top()` (line 36) and `gens: int = Query(40, ge=0, le=200)` on `life()` (line 42).
  - Cache `patterns()` (lines 51–53) with `@lru_cache(maxsize=1)`.
  - In `index()` (lines 56–58): verify `(STATIC / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, `AbortController`, HTTP `ok` Checks & Accessibility
- **File:** `static/index.html` (lines 4, 9, 17–18, 20–21, 25–27, 31–38)
- **Changes:**
  - Darken light-mode `--pk` (line 4) to `#b52452` (~6.3:1 on `--card: #fff`).
  - Add `AbortController` + `if (!resp.ok) throw new Error(...)` in `rule()` (lines 25–27) and `life()` (lines 31–33), ignoring `AbortError`, and add `.ok` check + `.catch()` fallback on `fetch('/rules/top')` (lines 36–38).
  - Add `aria-label="Elementary rule number (0 to 255)"` on `#r` (line 17), `aria-label="Game of Life pattern"` on `#p` (line 20), `role="img"` + `aria-label` on `<canvas id="a">` (line 18) and `<canvas id="b">` (line 21), toggle `aria-pressed` and label (`"pause"` / `"resume"`) on `#pl` (lines 20, 34), and add `:focus-visible { outline: 3px solid var(--bl); outline-offset: 2px; }`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_complexity_and_classify_validation`, `test_api_bounds`, and `test_index_accessibility_and_contrast`, then verify with `pytest -q && ruff check .`.

---

## 43. `chase-win-estimator`
- **Path:** `D:\github local repo\wt\work-planner\projects\chase-win-estimator`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Simulation, JSON `inf` Crash Fix & Validation
- **File:** `src/chasewin/core.py` (lines 21–23, 74–79, 108–120)
- **Changes:**
  - In `analyse()` (lines 118): keep `run_rate_baseline()` returning `float("inf")` when `balls_left == 0` (preserving `test_baseline_ignores_wickets`), and sanitize non-finite `required_rate` to `None` before returning JSON-serializable output.
  - In `simulate()` (lines 74–79): validate `_need(target, runs, wickets, balls_left)` and `n >= 1` (`ChaseError` on `n < 1`).
  - In `load()` (lines 21–23): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `ChaseError`.

### 2. Backend `/sample` Caching & `index()` Guard
- **File:** `src/chasewin/api.py` (lines 35–37, 48–50)
- **Changes:**
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `ChaseError` into `HTTPException(500, ...)`).
  - In `index()` (lines 48–50): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Label Associations, `AbortController`, HTTP `ok` & `null` Rate Display
- **File:** `static/index.html` (lines 11–12, 21–25, 30–36)
- **Changes:**
  - Add `for="t"`, `for="r"`, `for="w"`, `for="b"`, `for="p"` on all 5 `<label>` elements (lines 21–23) and `min`/`max` attributes matching `api.py` (`#t` `1..600`, `#r` `0..600`, `#w` `0..10`, `#b` `0..300`).
  - Add an `AbortController` in `run()` (lines 30–35, ignoring `AbortError`), check `if (!r.ok) throw new Error(...)` in `fetch('/sample')` (line 36), and render `b.required_rate ?? '—'` in `#bl` (line 34).
  - Add `:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }` and `aria-hidden="true"` on `.meter` (line 25).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_simulate_validation`, `test_api_zero_balls_left_no_inf_crash`, and `test_index_labels_and_abort_guard` (preserving `role="status"` count of 1), then verify with `pytest -q && ruff check .`.

---

## 44. `check-digit-validator`
- **Path:** `D:\github local repo\wt\work-planner\projects\check-digit-validator`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `luhn_complete` & `corrupt` Edge-Case Guards
- **File:** `src/checkdigit/core.py` (lines 34–35, 90–96)
- **Changes:**
  - In `luhn_complete()` (lines 34–35): validate `clean(body).isdigit()` and raise `CheckError("body must contain only digits")` instead of letting `next(...)` raise `StopIteration`/`RuntimeError`.
  - In `corrupt()` (lines 94–96): in `kind == "substitution"`, return `None` if `not idx` instead of raising `IndexError` on `rng.choice(idx)`.

### 2. Backend `trials` Query Bounds & `index()` Guard
- **File:** `src/checkdigit/api.py` (lines 43–53)
- **Changes:**
  - Add `trials: int = Query(4000, ge=200, le=50000)` on `run()` (line 44).
  - In `index()` (lines 51–53): verify `(STATIC / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Dark-Mode Input, Overflow, `AbortController` & Accessibility
- **File:** `static/index.html` (lines 4, 10–11, 13, 15, 18–19, 23–29)
- **Changes:**
  - Darken `--or` (line 4) to `#c93b0b` (~5.1:1 with `#fff` on `.res.no`), `--g` to `#0e754d` (~5.6:1 with `#fff`), and `--mut` to `#595959` (~7.0:1).
  - Set `background: var(--w); color: var(--k);` and `font-size: clamp(18px, 5vw, 28px)` on `input` (line 10), and `overflow-x: auto` on `#tb` (line 19).
  - Add `if (!r.ok) throw new Error(...)` on `/validate` (line 23), `/examples` (line 26, plus `.catch()` fallback), and `/experiment` (line 28), and add an `AbortController` in `go()` (line 23, keeping `const my=++seq`).
  - Add `aria-label="Number to validate"` on `<input id="v">` (line 18) and `aria-pressed="${s === scheme}"` on `.tabs button` (line 25).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_luhn_complete_and_corrupt_edge_cases` and `test_index_contrast_and_accessibility`, then verify with `pytest -q && ruff check .`.

---

## 45. `checkout-line-chooser`
- **Path:** `D:\github local repo\wt\work-planner\projects\checkout-line-chooser`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Non-Finite & Name Guards and UTF-8 `load()`
- **File:** `src/linepick/core.py` (lines 26–27, 30–45)
- **Changes:**
  - In `build()` (lines 30–45): reject `NaN`/`inf` in `seconds_per_item` and `overhead` via `math.isfinite`, and reject empty/non-string `name` (`LineError`).
  - In `load()` (lines 26–27): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `LineError`.

### 2. Backend `LaneIn` Schema, `/sample` Caching & `index()` Guard
- **File:** `src/linepick/api.py` (lines 18–20, 31–33, 54–56)
- **Changes:**
  - Define `LaneIn(BaseModel)` with `name: str = Field(min_length=1, max_length=60)`, `seconds_per_item: float = Field(gt=0, allow_inf_nan=False)`, `overhead: float = Field(ge=0, allow_inf_nan=False)`, `ahead: list[int] = Field(max_length=200)`, `item_limit: int | None = Field(default=None, ge=1)`, and bound `PickIn.lanes: list[LaneIn] = Field(min_length=1, max_length=50)` (passing dumped dicts to `build()`).
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `LineError` into `HTTPException(500, ...)`), and in `index()` (lines 54–56) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend `fmt(s)` Rounding Fix, Contrast, Accessibility & `AbortController`
- **File:** `static/index.html` (lines 5, 12, 19, 22, 24–34)
- **Changes:**
  - Fix `fmt(s)` (line 22) `"0m 60s"` rounding bug by rounding total seconds first (`const t = Math.round(s); return \`${Math.floor(t/60)}m ${String(t%60).padStart(2,"0")}s\``).
  - Darken light-mode `--mute` (line 5) to `#544672` (~6.3:1 on `--bg: #e9e1f5`), and replace `opacity: .55` on `.lane.no` (line 12) with `color: var(--mute); border-color: var(--mute); border-style: dashed;`.
  - Move `<button id="go">` outside `<label for="n">` (line 19) and add `:focus-visible { outline: 3px solid var(--warn); outline-offset: 2px; }`.
  - Add an `AbortController` in `run()` (lines 24–30, keeping `const my=++seq`, ignoring `AbortError`), check `if (!resp.ok) throw new Error(...)` on `/sample` (line 27), and HTML-escape (`esc()`) `x.name` and `r.fewest_people` in `out.innerHTML` (lines 32–33).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_empty_name_rejected`, `test_api_lane_validation`, and `test_index_fmt_contrast_and_label`, then verify with `pytest -q && ruff check .`.

---

## 46. `chore-rota-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\chore-rota-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, `worst_streak` Guard & UTF-8 `load()`
- **File:** `src/chorerota/core.py` (lines 37–60, 72–75, 117–125)
- **Changes:**
  - In `validate()` (lines 44–60): reject empty/whitespace `Person.name` and `Chore.name` (`RotaError`), and move `any(c.effort <= 0 for c in chores)` (line 59) outside the `for p in people:` loop.
  - In `fair_rota()` (lines 72–75): reject negative or non-finite `balance` / `repeat_penalty` (`RotaError`).
  - In `worst_streak()` (lines 117–125): return `0` when `not rota or not rota[0]` instead of raising `IndexError`.
  - In `load()` (lines 37–41): read `path.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError, KeyError, TypeError)` into `RotaError`.

### 2. Backend Input Bounds, `/sample` Caching & `index()` Guard
- **File:** `src/chorerota/api.py` (lines 32, 37, 45, 66–68, 87–89)
- **Changes:**
  - Add `min_length=1` on `PersonIn.name` (line 32) and `ChoreIn.name` (line 37), and `allow_inf_nan=False` on `RotaIn.balance` (line 45).
  - Cache `DATA.read_text(encoding="utf-8")` parsing via `@lru_cache(maxsize=1)` (wrapping `(OSError, json.JSONDecodeError)` into `HTTPException(500, ...)`) for `GET /sample` (lines 66–68), and in `index()` (lines 87–89) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Zero-Max Guard, HTTP `ok`, XSS & Accessibility
- **File:** `static/index.html` (lines 4, 8, 20, 26–32)
- **Changes:**
  - Darken light-mode `--mute` (line 4) to `#4a5a4e` (~6.3:1 on `--bg: #e9e1f5`).
  - Guard `mx = Math.max(...Object.values(x.effort_by_person), 1)` (line 27), check `if (!resp.ok) throw new Error(...)` on `fetch("/sample")` and `fetch("/rota")` (line 32), and HTML-escape (`esc()`) chore and person names in `#t` (line 26) and `#side` (line 29).
  - Add `aria-label="Rota mode"` on `.switch` (line 20) and `:focus-visible { outline: 3px solid var(--plum); outline-offset: 2px; }`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_core_validation_edge_cases`, `test_api_empty_name_rejected`, and `test_index_contrast_and_safety`, then verify with `pytest -q && ruff check .`.

---

## 47. `cinema-seat-picker`
- **Path:** `D:\github local repo\wt\work-planner\projects\cinema-seat-picker`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `mark()` Bounds & UTF-8 `load()`
- **File:** `src/seatpick/core.py` (lines 16–17, 60–67)
- **Changes:**
  - In `mark(rows, block)` (lines 60–67): validate `rows` via `_check(rows)` and verify `0 <= block["row"] < len(rows)`, `0 <= block["start"]`, and `block["start"] + block["size"] <= len(rows[0])` (`SeatError` on out-of-bounds).
  - In `load()` (lines 16–17): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `SeatError`.

### 2. Backend `PickIn.rows` Bound, `/sample` Caching & `index()` Guard
- **File:** `src/seatpick/api.py` (lines 19, 31–33, 46–48)
- **Changes:**
  - Add `min_length=1` on `PickIn.rows` (line 19).
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `SeatError` into `HTTPException(500, ...)`) for `GET /sample` (lines 31–33), and in `index()` (lines 46–48) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Dark-Mode Gradient, Null-Block Guard, HTTP `ok` & Overflow
- **File:** `static/index.html` (lines 5–7, 10, 19–23)
- **Changes:**
  - Replace hardcoded `#5a1420` in `body` `radial-gradient(...)` (line 7) with `--bg-top` (`#5a1420` default, `#1a1a24` in `@media (prefers-color-scheme: dark)` at line 6).
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` (line 19) and `fetch("/pick")` (line 20).
  - Guard `if (!r.best)` at line 23 to display `"No block of ${s.party} seats together is available."` instead of throwing `TypeError` on `r.best.row`.
  - Add `overflow-x: auto` on `.map` (line 10).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_load_and_mark_validation`, `test_api_empty_rows_and_no_block`, and `test_index_dark_bg_and_null_guard`, then verify with `pytest -q && ruff check .`.

---

## 48. `clinic-noshow-predictor`
- **Path:** `D:\github local repo\wt\work-planner\projects\clinic-noshow-predictor`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Model Unfitted, Empty-Records & Overbook Guards
- **File:** `src/noshow/model.py` (lines 71, 122–124, 131–149)
- **Changes:**
  - In `predict_proba()` (lines 122–124): raise `RuntimeError("model is not fitted")` if `self.pipeline is None`, and return `np.array([], dtype=float)` when `not records`.
  - In `plan_day()` (lines 131–149): validate `0 <= max_overbook_share <= 1` and `math.isfinite(max_overbook_share)` (`ValueError`).
  - In `fairness_audit()` (line 71): pass `observed=True` to `work.groupby(col, observed=True)`.

### 2. Backend Finite `distance_km`, `/sample-day` Caching & `index()` Guard
- **File:** `src/noshow/api.py` (lines 29, 79–83, 89–91)
- **Changes:**
  - Add `allow_inf_nan=False` on `Appointment.distance_km` (line 29).
  - Cache `sample_day()` (lines 79–83) with `@lru_cache(maxsize=1)`.
  - In `index()` (lines 89–91): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, `AbortController`, HTTP `ok` Checks & Mobile Layout
- **File:** `static/index.html` (lines 14, 34, 50, 56, 58, 132–151)
- **Changes:**
  - Darken light-mode `--medium` (line 14) to `#784900` (~5.5:1 on `--surface: #dad6d6`).
  - Check `if (!resp.ok) throw new Error(...)` on `/sample-day` (line 147) and `/plan-day` (line 148).
  - Move `await r.json()` (line 141) inside `try/catch` in `check()`, and add an `AbortController` to cancel stale `/predict` fetches (keeping `const my = ++seq` and ignoring `AbortError`).
  - Add `@media (max-width: 420px) { .g { grid-template-columns: 1fr; } .slot { grid-template-columns: 1fr; gap: 4px; } }`.

### 4. Expand Test Coverage
- **File:** `tests/test_model.py`, `tests/test_api.py`
- **Changes:** Add `test_unfitted_model_and_empty_records` in `tests/test_model.py`, plus `test_api_cached_sample_and_bounds` and `test_index_contrast_and_ok_checks` in `tests/test_api.py`, then verify with `pytest -q && ruff check .`.

---

## 49. `coin-change-maker`
- **Path:** `D:\github local repo\wt\work-planner\projects\coin-change-maker`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Metadata, Core DP Cap & `load()` Typing
- **File:** `pyproject.toml` (line 2), `src/changemaker/core.py` (lines 28–34, 48–49)
- **Changes:**
  - Fix copy-pasted `name = "transit-pass-chooser"` in `pyproject.toml` (line 2) to `name = "coin-change-maker"`.
  - In `fewest_coins()` (line 29): cap `for _ in range(stock):` to `for _ in range(min(stock, amount // coin)):` so large till stocks cannot stall the DP.
  - In `load()` (lines 48–49): return `dict[str, Any]` (removing `# type: ignore[type-arg]`), read with `encoding="utf-8"`, and wrap `(OSError, json.JSONDecodeError)` into `ChangeError`.

### 2. Backend `/sample` Caching & `index()` Guard
- **File:** `src/changemaker/api.py` (lines 31–33, 58–60)
- **Changes:**
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `ChangeError` into `HTTPException(500, ...)`).
  - In `index()` (lines 58–60): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Impossible-Change Display, `AbortController` & Overflow
- **File:** `static/index.html` (lines 5, 9–13, 17, 20–27)
- **Changes:**
  - Darken light-mode `--accent` (line 5) to `#006e62` (~5.9:1 on `button` `#fff` and `.good`), and replace hardcoded `#cfe7e2` (line 11) with `var(--line)` (`#cfe7e2` light, `#244a45` dark).
  - In table rendering (lines 24–25): render `"impossible"` when `!possible`, and mark `.bad` when `(!x.greedy.possible && x.fewest.possible) || x.greedy.coins > x.fewest.coins`.
  - Check `if (!resp.ok) throw new Error(...)` on `/sample` (line 21) and `/change` (line 22), add an `AbortController` in `#go` click handler (ignoring `AbortError`), add `overflow-x: auto` on `#out` (line 17), and add `:focus-visible { outline: 3px solid var(--ink); outline-offset: 2px; }`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_large_stock_capped_and_load_error` and `test_index_contrast_and_impossible_handling`, then verify with `pytest -q && ruff check .`.

---

## 50. `commute-leave-time`
- **Path:** `D:\github local repo\wt\work-planner\projects\commute-leave-time`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `leave_by` Step Guard, Empty-Set Guards & UTF-8 `load()`
- **File:** `src/leavetime/core.py` (lines 30–32, 66–74, 82–91)
- **Changes:**
  - In `leave_by()` (lines 66–74): validate `step > 0` and `math.isfinite(arrive_hour)` (`LeaveError`) to prevent infinite loops on `step <= 0`.
  - In `on_time_rate()` (lines 82–85) and `fixed_buffer_rate()` (lines 88–91): raise `LeaveError("train and test sets must be non-empty")` if `not train or not test`.
  - In `load()` (lines 30–32): open with `encoding="utf-8"` and wrap `(OSError, KeyError, ValueError)` into `LeaveError`.

### 2. Backend Finite Bounds, `/calibration` Caching & `index()` Guard
- **File:** `src/leavetime/api.py` (lines 20–22, 49–62)
- **Changes:**
  - Add `allow_inf_nan=False` on `PlanIn.arrive_hour` (line 21) and `PlanIn.confidence` (line 22).
  - Cache `calibration()` (lines 49–57) with `@lru_cache(maxsize=1)`.
  - In `index()` (lines 60–62): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Debounce, `AbortController`, HTTP `ok` & Dark-Mode Border
- **File:** `static/index.html` (lines 10, 13, 24–31)
- **Changes:**
  - Update `#av`/`#cv` immediately on slider input, debounce `go()` by `60ms`, and use an `AbortController` in `go()` (ignoring `AbortError`).
  - Check `if (!r.ok) throw new Error(...)` in `cal()` (line 28) before `r.json()`, and HTML-escape `d.detail` (`esc()`) in `go()` (line 27).
  - Add `border: 2px solid var(--line)` on `.board` (line 10) and `grid-template-columns: minmax(64px, auto) 1fr minmax(72px, auto)` on `.r` (line 13).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_core_edge_cases_and_load_error`, `test_api_calibration_cache_and_bounds`, and `test_index_abort_and_ok_checks`, then verify with `pytest -q && ruff check .`.

---

## 51. `contact-dedupe`
- **Path:** `D:\github local repo\wt\work-planner\projects\contact-dedupe`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Duplicate-ID, Threshold & `merge()` Validation
- **File:** `src/dedupe/core.py` (lines 87–91, 106–111)
- **Changes:**
  - In `find_duplicates()` (lines 87–91): reject duplicate `Contact.id`s (`if len(by_id) != len(contacts): raise ValueError("contact ids must be unique")`) and invalid thresholds (`if not 0 <= threshold <= 1: raise ValueError(...)`).
  - In `merge()` (lines 106–111): raise `ValueError("cluster must not be empty")` if `not cluster`.

### 2. Backend `ValueError` Handling, Finite `threshold`, `/sample` Caching & `index()` Guard
- **File:** `src/dedupe/api.py` (lines 29, 40–42, 45–66)
- **Changes:**
  - Catch `ValueError` around `find_duplicates`/`merge` in `run()` (lines 46–61) and raise `HTTPException(422, str(err))` so duplicate contact IDs return 422 instead of 500.
  - Add `allow_inf_nan=False` on `DedupeIn.threshold` (line 29).
  - Cache `contacts.json` loading with `@lru_cache(maxsize=1)` using `encoding="utf-8"` (wrapping `(OSError, json.JSONDecodeError)` into `HTTPException(500, ...)`), and in `index()` (lines 64–66) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, `AbortController`, HTTP `ok` & XSS Escaping
- **File:** `static/index.html` (lines 4, 7–8, 11, 22–27)
- **Changes:**
  - Darken light-mode `--rose` (line 4) to `#a63a24` (~5.8:1 on `--card: #fff9f6`) and `--mute` to `#4a5850` (~5.8:1 on `--bg: #f8e3dd`).
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` (line 22) and `fetch("/dedupe")` (line 23).
  - Add `60ms` debounce on `$("t").oninput` (line 27) and an `AbortController` in `go()` (keeping `const my=++seq`, ignoring `AbortError`).
  - Escape HTML (`esc()`) for `m.name`, `m.phone`, `m.email`, and `c.merged.name` (line 26).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_duplicate_ids_and_merge_validation`, `test_api_duplicate_ids_return_422`, and `test_index_contrast_and_safety`, then verify with `pytest -q && ruff check .`.

---

## 52. `countdown-solver`
- **Path:** `D:\github local repo\wt\work-planner\projects\countdown-solver`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `evaluate()` Error Wrapping, `solvable_share` Guard & `Puzzle` TypedDict
- **File:** `src/countdown/core.py` (lines 55–75)
- **Changes:**
  - In `evaluate()` (lines 55–59): wrap `(SyntaxError, ZeroDivisionError, TypeError, ValueError)` from `eval()` in `CountdownError("invalid expression")`.
  - In `solvable_share()` (lines 69–75): validate `trials >= 1` (`CountdownError` on `trials < 1`), and define `Puzzle(TypedDict)` for `random_puzzle()` (lines 62–66) to remove `# type: ignore[arg-type]` at line 74.

### 2. Backend `index()` Guard
- **File:** `src/countdown/api.py` (lines 35–37)
- **Changes:** Verify `(STATIC / "index.html").is_file()` in `index()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Light-Mode `button` Contrast, `pz` Guard, HTTP `ok` & `AbortController`
- **File:** `static/index.html` (lines 9, 11, 18–22)
- **Changes:**
  - Override `button { color: #ffffff }` inside `@media (prefers-color-scheme: light)` (line 11) for ~5.4:1 contrast on `--gold: #8a6400`.
  - Check `if (!r.ok) throw new Error(...)` on both `/puzzle` (line 18) and `/solve` (line 20).
  - Guard `if (!pz) return;` in `$('s').onclick` (line 20), add an `AbortController` + `seq` guard in `fresh()` and `$('s').onclick` (ignoring `AbortError`), and add `:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; }`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_evaluate_syntax_and_solvable_share_validation` and `test_index_light_button_contrast_and_abort`, then verify with `pytest -q && ruff check .`.

---

## 53. `coupon-stack-chooser`
- **Path:** `D:\github local repo\wt\work-planner\projects\coupon-stack-chooser`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Non-Finite & Code Validation and UTF-8 `load()`
- **File:** `src/couponstack/core.py` (lines 19–21, 24–25, 28–40, 80–83)
- **Changes:**
  - In `_coupons()` (lines 28–40) and `best()` (lines 80–83): reject `NaN`/`inf` in `subtotal`, `shipping`, `value`, `min_spend`, and `max_off` via `math.isfinite`, and reject empty/non-string `c["code"]` (`CouponError`).
  - In `load()` (lines 19–21): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `CouponError`.

### 2. Backend `CouponIn` Schema, `/sample` Caching & `index()` Guard
- **File:** `src/couponstack/api.py` (lines 18–21, 32–34, 45–47)
- **Changes:**
  - Define `CouponIn(BaseModel)` with `code: str = Field(min_length=1, max_length=30)`, `kind: Literal["percent", "fixed", "shipping"]`, `value: float = Field(ge=0, allow_inf_nan=False)`, `min_spend: float = Field(ge=0, allow_inf_nan=False)`, `group: str = Field(min_length=1, max_length=30)`, `max_off: float | None = Field(default=None, ge=0, allow_inf_nan=False)`, and set `allow_inf_nan=False` on `subtotal`/`shipping` plus `coupons: list[CouponIn] = Field(max_length=14)`.
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `CouponError` into `HTTPException(500, ...)`), and in `index()` (lines 45–47) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Button Contrast, Overflow, Labels, `AbortController` & XSS
- **File:** `static/index.html` (lines 8, 11, 18–19, 23–29)
- **Changes:**
  - Set `color: #1a1a1a` on `button` (line 11) and `overflow-x: auto` on `.pane` (line 8).
  - Add `for="s"` and `for="h"` on `<label>`s (line 18), `min="0" step="0.01"` on `#s` and `#h`, and `:focus-visible { outline: 3px solid #f2c94c; outline-offset: 2px; }`.
  - Add `if (!D) return;`, `AbortController` in `run()` (ignoring `AbortError`), `if (!r.ok) throw new Error(...)` in `fetch('/sample')` (line 28), and HTML-escape (`esc()`) `c.code`, `c.group`, and `d.code` in `#tb` and `#r` (lines 27–28).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_empty_code_rejected`, `test_api_coupon_validation`, and `test_index_contrast_labels_and_overflow`, then verify with `pytest -q && ruff check .`.

---

## 54. `cron-explainer`
- **Path:** `D:\github local repo\wt\work-planner\projects\cron-explainer`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core `examples()` Robustness & Typing
- **File:** `src/cronexplain/core.py` (lines 175–176)
- **Changes:** Allow optional `path: Path = EXAMPLES` parameter on `examples()`, read with `encoding="utf-8"`, wrap `(OSError, json.JSONDecodeError)` into `CronError`, and use `cast(list[dict[str, str]], ...)` to remove `# type: ignore[no-any-return]`.

### 2. Backend `/explain` Bounds, `/examples` Caching & `index()` Guard
- **File:** `src/cronexplain/api.py` (lines 23–41)
- **Changes:**
  - Add `expr: str = Query(..., max_length=120)`, `start: str = Query(DEFAULT_START, max_length=40)`, and `n: int = Query(5, ge=1, le=20)` on `explain()` (lines 28–36).
  - Cache `core.examples()` via `@lru_cache(maxsize=1)` (wrapping `CronError` into `HTTPException(500, ...)`) for `GET /examples` (lines 23–25), and in `index()` (lines 39–41) verify `(STATIC / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Mobile `.fields`, Labels, `AbortController` & Macros
- **File:** `static/index.html` (lines 4, 8–9, 19, 25–32)
- **Changes:**
  - Darken light-mode `--grey` (line 4) to `#595959` (~6.8:1 on `#fafaf7`, ~7.0:1 on `#fff`).
  - Add `min-width: 0` on `.fields div` (line 8) and `font-size: clamp(18px, 5.5vw, 34px)` on `.fields input` (line 9).
  - Add `for="f0"` through `for="f4"` on the 5 `<label>` elements (line 19).
  - Add an `AbortController` + `seq` guard in `go()` (lines 25–29, ignoring `AbortError`), check `if (!r.ok) throw new Error(...)` in `fetch('/examples')` (line 31), and add `@yearly`, `@annually`, and `@midnight` to `setExpr()` (line 30) with `if (!p) return;`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_examples_missing_file`, `test_api_bounds`, and `test_index_contrast_labels_and_abort`, then verify with `pytest -q && ruff check .`.

---

## 55. `day-timebox-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\day-timebox-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, Finite Bounds & UTF-8 `load()`
- **File:** `src/timebox/core.py` (lines 47–55, 58–64, 73–75, 94–99)
- **Changes:**
  - In `validate()` (lines 94–99): reject empty/whitespace `t.title` and duplicate task titles (`len({t.title for t in tasks}) != len(tasks)`).
  - In `free_gaps()` (lines 58–64): validate `math.isfinite` on `day_start`, `day_end`, `e.start`, and `e.end` (`PlanError`).
  - In `place()` (line 73): raise `PlanError` if `buffer_min < 0`.
  - In `load()` (lines 47–55): read `path.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError, KeyError, TypeError)` into `PlanError`.

### 2. Backend Input Bounds, `/sample` Caching & `index()` Guard
- **File:** `src/timebox/api.py` (lines 29–47, 62–64, 89–91)
- **Changes:**
  - Add `min_length=1` on `EventIn.title` (line 30) and `TaskIn.title` (line 36), and `allow_inf_nan=False` on all float fields (`start`, `end`, `deadline`, `day_start`, `day_end`).
  - Cache `DATA.read_text(encoding="utf-8")` parsing via `@lru_cache(maxsize=1)` (wrapping `(OSError, json.JSONDecodeError)` into `HTTPException(500, ...)`) for `GET /sample` (lines 62–64), and in `index()` (lines 89–91) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Dynamic Day Bounds, HTTP `ok` & XSS Safety
- **File:** `static/index.html` (lines 4–5, 12, 15, 18, 20–26)
- **Changes:**
  - Darken light-mode `--red` (line 4) to `#b52f22` (~5.8:1 on `--paper: #fbfbf6`), and lighten dark-mode `--p4` (line 5) to `#6c92e0` (~5.4:1 with `#16191f`).
  - Replace hardcoded `9..18` (lines 20, 23) with `s.day_start` / `s.day_end`, and clamp the final hour tick `top` (`Math.min(Y(t), 622)`).
  - Check `if (!resp.ok) throw new Error(...)` on both `fetch("/sample")` and `fetch("/plan")` (line 21), escape HTML (`esc()`) for `e.title`, `p.title`, and `r.dropped` (lines 24–26), and add `role="status"` + `color: var(--red)` on `#planerr` (line 18).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_duplicate_titles_and_negative_buffer`, `test_api_empty_title_rejected`, and `test_index_contrast_dynamic_hours_and_safety`, then verify with `pytest -q && ruff check .`.

---

## 56. `debt-payoff-strategist`
- **Path:** `D:\github local repo\wt\work-planner\projects\debt-payoff-strategist`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Metadata, Core Non-Finite & Name Guards, and UTF-8 `load()`
- **File:** `pyproject.toml` (line 4), `src/debtplan/core.py` (lines 18–37, 50–56)
- **Changes:**
  - Fix copy-pasted `description` in `pyproject.toml` (line 4) to `"Compare avalanche, snowball, and minimum-only debt payoff plans in integer cents"`.
  - In `cents()` (lines 22–23), `_debts()` (lines 26–37), and `simulate()` (lines 50–56): reject `NaN`/`inf` in `budget`, `balance`, `apr`, and `minimum` via `math.isfinite`, and reject empty/non-string `d["name"]` (`DebtError`).
  - In `load()` (lines 18–19): read `DATA.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError)` into `DebtError`.

### 2. Backend `DebtItemIn` Schema, `/sample` Caching & `index()` Guard
- **File:** `src/debtplan/api.py` (lines 18–20, 31–33, 44–46)
- **Changes:**
  - Define `DebtItemIn(BaseModel)` with `name: str = Field(min_length=1, max_length=60)`, `balance: float = Field(gt=0, allow_inf_nan=False)`, `apr: float = Field(ge=0, le=200, allow_inf_nan=False)`, `minimum: float = Field(gt=0, allow_inf_nan=False)`, and set `allow_inf_nan=False` on `DebtIn.budget` plus `debts: list[DebtItemIn] = Field(min_length=1, max_length=30)`.
  - Cache `load()` via `@lru_cache(maxsize=1)` (wrapping `DebtError` into `HTTPException(500, ...)`) for `GET /sample` (lines 31–33), and in `index()` (lines 44–46) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Light Mode, Mobile Overflow, Accessibility, `AbortController` & XSS
- **File:** `static/index.html` (lines 4–21, 31–36)
- **Changes:**
  - Add `@media (prefers-color-scheme: light)` with high-contrast tokens (`--bg:#f6f4fc`, `--card:#ffffff`, `--ink:#1a1433`, `--mute:#524b75`, `--a:#5b3cc4`, `--b:#0e7a56`, `--c:#b52468`, `--panel:#efecf9`, `--line:#d4cde8`, `button { color: #ffffff }`), replacing hardcoded `#120d28`/`#2e2557` on `input` and `.kpi div` with `var(--panel)`/`var(--line)`.
  - Add `overflow-x: auto` on `.card` (line 8), `flex-wrap: wrap` on `.kpi` (line 13), and `svg { width: 100%; height: auto; }` (line 15).
  - Add `for="bud"` on `<label>Monthly budget</label>` (line 18), `aria-label` on each table input (line 36), `role="img" aria-label="Debt balance over time chart"` on `<svg id="ch">` (line 21), and `:focus-visible { outline: 3px solid var(--a); outline-offset: 2px; }`.
  - Add an `AbortController` in `run()` (lines 32–34, ignoring `AbortError`), check `if (!r.ok) throw new Error(...)` in `fetch('/sample')` (line 35), and HTML-escape (`esc()`) `x.name` (line 36) and `p.paid_off_order` (line 31).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_non_finite_and_empty_name_rejected`, `test_api_debt_validation`, and `test_index_light_scheme_labels_and_abort`, then verify with `pytest -q && ruff check .`.

---

## 57. `digit-sketchpad`
- **Path:** `D:\github local repo\wt\work-planner\projects\digit-sketchpad`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Non-Finite Pixel Guard
- **File:** `src/digitpad/core.py` (lines 47–55)
- **Changes:** In `validate()` (line 51), add `if not np.all(np.isfinite(a)): raise DigitError("pixel values must be finite")` before range checks so `NaN` and `inf` are rejected.

### 2. Backend `/samples` Caching & `index()` Guard
- **File:** `src/digitpad/api.py` (lines 67–76, 90–92)
- **Changes:**
  - Cache `samples()` (lines 67–76) with `@lru_cache(maxsize=1)`.
  - In `index()` (lines 90–92): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Light Mode, HTTP `ok` Checks, `AbortController` & Grid Accessibility
- **File:** `static/index.html` (lines 4, 23–24, 33–40)
- **Changes:**
  - Add `@media (prefers-color-scheme: light)` with high-contrast tokens (`--bg:#f2f0e6`, `--board:#ffffff`, `--chalk:#1a2e26`, `--mute:#475c52`, `--yellow:#8a5a00`, `--pink:#b52b54`, `--line:#c7cfc9`), and adjust `paint()` (line 24) to use light-mode ink alpha when `prefers-color-scheme: light` matches.
  - In `guess()` (lines 33–35): add an `AbortController` + `seq` guard (ignoring `AbortError`) and check `if (!r.ok) throw new Error(...)` before `r.json()`.
  - In `$("smp").onclick` (line 37): guard `if (!samples.length) return;`, and check `if (!r.ok) throw new Error(...)` on `/samples` and `/metrics` in the startup IIFE (line 38).
  - Add `type="button"` and `role="gridcell"` on each pixel button in `#g` (line 23).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_validate_rejects_nan_and_inf` and `test_index_safety_and_light_scheme`, then verify with `pytest -q && ruff check .`.

---

## 58. `dinner-sync-planner`
- **Path:** `D:\github local repo\wt\work-planner\projects\dinner-sync-planner`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, `horizon`/`span` Guards & UTF-8 `load()`
- **File:** `src/dinnersync/core.py` (lines 39–53, 61, 90, 137–138)
- **Changes:**
  - In `validate()` (lines 45–53): reject empty/whitespace `dish` or `step` names and duplicate dish names (`MealError`).
  - Validate `horizon >= 1` in `sync_schedule()` (line 61) and `sequential_schedule()` (line 90) (`MealError`), and return `max((s.start for s in slots), default=0)` in `span()` (lines 137–138).
  - In `load()` (lines 39–42): read `path.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError, KeyError, TypeError)` into `MealError`.

### 2. Backend String Bounds, `/sample` Caching & `index()` Guard
- **File:** `src/dinnersync/api.py` (lines 30, 32, 36, 57–59, 77–79)
- **Changes:**
  - Add `min_length=1` on `StepIn.step` (line 30), `StepIn.resource` (line 32), and `DishIn.name` (line 36).
  - Cache `DATA.read_text(encoding="utf-8")` parsing via `@lru_cache(maxsize=1)` (wrapping `(OSError, json.JSONDecodeError)` into `HTTPException(500, ...)`) for `GET /sample` (lines 57–59), and in `index()` (lines 77–79) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Zero-Span Guard, HTTP `ok` & XSS Escaping
- **File:** `static/index.html` (lines 4, 15, 21–27)
- **Changes:**
  - Darken light-mode `--mute` (line 4) to `#5f483a` (~5.8:1 on `--bg: #f6e4d2`), and replace `fill="currentColor" opacity=".7"` / `opacity=".6"` on SVG axis labels (lines 22–23) with `fill="var(--mute)"`.
  - Guard `(max || 1)` in `draw()` (line 21), check `if (!resp.ok) throw new Error(...)` on `fetch("/sample")` and `fetch("/plan")` (line 27), escape HTML (`esc()`) for `s.dish` and `s.step` in `<title>` and `<text>` (line 25), and style `#planerr` (line 15) with `color: var(--brick); font-weight: 700;`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_duplicate_dish_and_empty_span`, `test_api_empty_dish_name_rejected`, and `test_index_contrast_and_safety` (preserving `aria-live` + `role="status"` <= 2), then verify with `pytest -q && ruff check .`.

---

## 59. `dither-lab`
- **Path:** `D:\github local repo\wt\work-planner\projects\dither-lab`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Image Shape & Window `k` Validation
- **File:** `src/dithering/core.py` (lines 42–46, 69–92)
- **Changes:**
  - Validate `not img or not img[0] or len({len(r) for r in img}) != 1` and raise `DitherError("image must be non-empty and rectangular")` across `_diffuse()`, `dither()`, `blur_error()`, and `brightness_gap()`.
  - In `blur_error()` (lines 76–87): raise `DitherError("k must be within 1..min(height, width)")` if `k < 1 or k > min(h, w)`.

### 2. Backend `/dither` Caching & `index()` Guard
- **File:** `src/dithering/api.py` (lines 25–41)
- **Changes:**
  - Cache `(image, method)` dither + comparison results with `@lru_cache(maxsize=16)` in `run()` (lines 25–36).
  - In `index()` (lines 39–41): verify `(STATIC / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend `AbortController`, HTTP `ok` Checks, Accessibility & Overflow
- **File:** `static/index.html` (lines 13, 19–21, 28–35)
- **Changes:**
  - Add an `AbortController` + `seq` guard in `go()` (lines 28–33, ignoring `AbortError`) and check `if (!r.ok) throw new Error(...)` on both `/dither` (line 28) and `/images` (line 34).
  - Simplify redundant `Math.min(3, ...) === 3 ? 3 : Math.min(3, ...)` at line 29 to `Math.min(3, Math.floor(j.grey[y][x] * 4))`.
  - Set `aria-pressed` alongside `.on` on `#im` and `#me` buttons (line 33), add `role="img"` + `aria-label` on `<canvas id="a">` (line 19) and `<canvas id="b">` (line 20), wrap `<table>` (line 21) in an `overflow-x: auto` container, and add `:focus-visible { outline: 3px solid var(--g0); outline-offset: 2px; }`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_empty_image_and_invalid_k`, `test_api_dither_caching`, and `test_index_accessibility_and_abort`, then verify with `pytest -q && ruff check .`.

---

## 60. `elevator-dispatch-sim`
- **Path:** `D:\github local repo\wt\work-planner\projects\elevator-dispatch-sim`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Negative-Arrival Guard & UTF-8 `load()`
- **File:** `src/liftsim/core.py` (lines 29–31, 39–46)
- **Changes:**
  - In `simulate()` (lines 44–45): reject negative arrival times (`p.t < 0`) with `LiftError`.
  - In `load()` (lines 29–31): open with `encoding="utf-8"` and wrap `(OSError, KeyError, ValueError)` into `LiftError`.

### 2. Backend `Trip`/`Scenario` Bounds, `/sample` Caching & `index()` Guard
- **File:** `src/liftsim/api.py` (lines 17–26, 34–36, 48–50)
- **Changes:**
  - Add `time_s: int = Field(ge=0, le=86400)` on `Trip`, and `trips: list[Trip] | None = Field(default=None, max_length=2000)`, `floors: int = Field(default=12, ge=2, le=40)`, `capacity: int = Field(default=8, ge=1, le=20)` on `Scenario`.
  - Cache `core.load()` via `@lru_cache(maxsize=1)` (wrapping `LiftError` into `HTTPException(500, ...)`) for `GET /sample` (lines 34–36), and in `index()` (lines 48–50) verify `STATIC.is_file()`, raising `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Dark Mode, Contrast, `AbortController`, Overflow & Accessibility
- **File:** `static/index.html` (lines 4, 9–14, 17–20, 24–31)
- **Changes:**
  - Darken light-mode `--red` (line 4) to `#c42f16` (~5.3:1 with `#fff` on `button`).
  - Replace hardcoded `#fff`, `#ccc`, and `#ffe2dc` with CSS variables (`--card`, `--border`, `--best`) and add `@media (prefers-color-scheme: dark)` (`--bg:#141618`, `--ink:#eceae2`, `--card:#1d2024`, `--line:#e2dfd5`, `--steel:#9ba8b0`, `--red:#ff6b52`, `button{color:#141618}`, `--best:#3c221e`, `--border:#33383e`).
  - Wrap `run()` (lines 24–30) in `try/catch`, add an `AbortController` (ignoring `AbortError`), check `if (!resp.ok) throw new Error(...)`, show `"Could not run the simulation. Try again."` in `#bars` on failure, add `role="status"` on `#bars` (line 20), and guard `mx || 1` in `grp()` (line 29).
  - Wrap `<table>` (line 19) in `<div style="overflow-x:auto">`, add `for="f"` and `for="c"` on `<label>`s (lines 17–18), and add `:focus-visible { outline: 3px solid var(--red); outline-offset: 2px; }`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_negative_arrival_and_load_error`, `test_api_scenario_bounds`, and `test_index_error_dark_and_accessibility`, then verify with `pytest -q && ruff check .`.

---

## 61. `elo-rating-league`
- **Path:** `D:\github local repo\wt\work-planner\projects\elo-rating-league`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, UTF-8 Loading & Clean Typing
- **File:** `src/eloleague/core.py` (lines 19–25, 33–41, 74–88, 106–116)
- **Changes:**
  - In `rate()` (lines 33–41): validate `k > 0` and `math.isfinite(k)`, and reject empty/whitespace player names (`LeagueError`).
  - In `spearman()` (lines 74–81): raise `LeagueError` if `not xs or len(xs) != len(ys)`.
  - In `evaluate()` (lines 84–88): validate `1 <= holdout < len(ms)` (`LeagueError`).
  - In `load_matches()` (lines 19–21) and `load_truth()` (lines 24–25): read with `encoding="utf-8"`, wrap `(OSError, csv.Error, json.JSONDecodeError, KeyError, ValueError)` into `LeagueError`, and use `cast(dict[str, float], ...)` to remove `# type: ignore[no-any-return]`.
  - Define `PlayerRow(TypedDict)` for `leaderboard()` (lines 106–116) to remove `# type: ignore[operator]`.

### 2. Backend Static Data Caching & `index()` Guard
- **File:** `src/eloleague/api.py` (lines 21–41)
- **Changes:**
  - Cache `core.leaderboard()`, `core.evaluate()`, and `core.rate(core.load_matches())` via `@lru_cache(maxsize=1)`.
  - In `index()` (lines 39–41): verify `STATIC.is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Mobile Row, Accessibility, `AbortController` & XSS
- **File:** `static/index.html` (lines 4, 10, 12, 23, 28–36)
- **Changes:**
  - Darken light-mode `--mut` (line 4) to `#565d6e` (~6.0:1 on `--bg: #f4f1e8`, ~6.6:1 on `#fff`).
  - Add `@media (max-width: 520px) { .r { grid-template-columns: 22px 1fr 72px 44px; } .r .bar { display: none; } svg { width: 72px; } }`.
  - Add `aria-label="Player A"` and `aria-label="Player B"` on `<select id="a">` and `<select id="b">` (line 23).
  - Add `AbortController` + `encodeURIComponent` in `pred()` (lines 32–33, ignoring `AbortError`), check `if (!r.ok) throw new Error(...)` on `/leaderboard` (line 28) and `/evaluation` (line 35), guard `(n - 1 || 1)` / `(hi - lo || 1)` (lines 28–30), and HTML-escape (`esc()`) `p.player`, `j.a`, and `j.b`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_core_validation_edge_cases`, `test_api_cached_endpoints`, and `test_index_accessibility_mobile_and_safety`, then verify with `pytest -q && ruff check .`.

---

## 62. `exam-runway`
- **Path:** `D:\github local repo\wt\work-planner\projects\exam-runway`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Planner & Memory Guards
- **File:** `src/runway/planner.py` (lines 66–78), `src/runway/memory.py` (lines 13–37)
- **Changes:**
  - In `build_plan()` (`planner.py`, lines 66–78): reject empty/whitespace or duplicate `t.name` (`if len(by_name) != len(topics): raise ValueError("topic names must be unique")`), and cap `(exam_date - start).days <= 365` (`ValueError("exam date must be within 365 days of start")`).
  - In `memory.py` (lines 13–37): reject `NaN`/`inf` via `math.isfinite` in `retention()`, `initial_stability()`, `review()`, and `next_review_in()`.

### 2. Backend Finite Bounds & `index()` Guard
- **File:** `src/runway/api.py` (lines 24–38, 116–120, 143–145)
- **Changes:**
  - Add `allow_inf_nan=False` on float fields in `TopicIn` and `PlanIn`, and check `math.isfinite(stability)` in `curve()` (line 118).
  - In `index()` (lines 143–145): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend Contrast, Narrow Mobile `.topic`, `AbortController` & Sample Fallback
- **File:** `static/index.html` (lines 14, 77, 169–186)
- **Changes:**
  - Darken light-mode `--warn` (line 14) to `#8f5100` (~5.8:1 on `--card`, ~5.0:1 on `--bg`).
  - Add `@media (max-width: 420px) { .topic, .th { grid-template-columns: minmax(0, 1fr) 46px 46px 46px 34px; gap: 4px; } }`.
  - Add an `AbortController` in `plan()` (lines 169–177, ignoring `AbortError`) and clear `#kpis`, `#passes`, and `#strip` inside `catch` (line 176).
  - Check `if (!r.ok) throw new Error(...)` on `fetch("/sample")` (line 182) and call `addTopic()` in the sample `catch` (line 185).

### 4. Expand Test Coverage
- **File:** `tests/test_planner.py`, `tests/test_predictor_api.py`
- **Changes:** Add `test_duplicate_topics_and_far_exam_date` in `tests/test_planner.py`, plus `test_api_far_exam_date_rejected` and `test_index_abort_ok_and_fallback_topic` in `tests/test_predictor_api.py`, then verify with `pytest -q && ruff check .`.

---

## 63. `fair-meeting-time`
- **Path:** `D:\github local repo\wt\work-planner\projects\fair-meeting-time`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, Finite Hours & `best_slots`/`rotation` Bounds
- **File:** `src/meetfair/core.py` (lines 109–120, 130–131, 145–151)
- **Changes:**
  - In `validate()` (lines 109–120): reject empty/whitespace `p.name`, non-finite `work_start`/`work_end`, and invalid `sleep_start`/`sleep_end` outside `[0, 24]` (`MeetingError`).
  - In `best_slots()` (lines 130–131): raise `MeetingError` if `n < 1`.
  - In `rotation()` (lines 145–151): raise `MeetingError` if `pool_size < 1`, `lam < 0`, or `not math.isfinite(lam)`.

### 2. Backend Finite Bounds, `/sample` Caching & `index()` Guard
- **File:** `src/meetfair/api.py` (lines 24–36, 57–60, 112–114)
- **Changes:**
  - Add `allow_inf_nan=False` on `PersonIn.work_start`, `PersonIn.work_end`, and `MeetingIn.fairness`.
  - Cache `SAMPLE.read_text(encoding="utf-8")` parsing via `@lru_cache(maxsize=1)` (wrapping `(OSError, json.JSONDecodeError)` into `HTTPException(500, ...)`).
  - In `index()` (lines 112–114): verify `(ROOT / "static" / "index.html").is_file()` and raise `HTTPException(404, "index.html not found")` if missing.

### 3. Frontend `AbortController`, HTTP `ok` Checks & Name Wrapping
- **File:** `static/index.html` (lines 50, 78, 95–106)
- **Changes:**
  - Check `if (!r.ok) throw new Error(...)` in `post()` (line 78) and in `fetch("/sample")` (line 106).
  - Add an `AbortController` + `seq` guard in `refresh()` (lines 95–104) to cancel in-flight `/best`, `/bands`, and `/rotation` requests (ignoring `AbortError`).
  - Add `overflow-wrap: anywhere` on `.bars div > span:first-child` (line 50).

### 4. Expand Test Coverage
- **File:** `tests/test_core.py`, `tests/test_api.py`
- **Changes:** Add `test_validation_edge_cases` in `tests/test_core.py`, plus `test_api_cached_sample` and `test_index_abort_and_ok_checks` in `tests/test_api.py`, then verify with `pytest -q && ruff check .`.

---

## 64. `fair-shift-roster`
- **Path:** `D:\github local repo\wt\work-planner\projects\fair-shift-roster`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Backend & Model Validation
- **File:** `src/roster/api.py` (lines 35, 46–50, 92–94), `src/roster/model.py` (lines 17–18, 34, 60–77, 184–200)
- **Changes:**
  - In `sample_problem(weeks=1)` (`api.py`, lines 46–50): read sample JSON with `encoding="utf-8"`, cache with `@lru_cache(maxsize=2)`, and wrap missing/corrupt JSON errors in `HTTPException(status_code=500, ...)`.
  - Add `Field(min_length=1, max_length=24)` on `Cell.staff_id` (`api.py`, line 35).
  - In `index()` (`api.py`, lines 92–94): guard `(STATIC / "index.html").is_file()`, raising `HTTPException(status_code=404, detail="UI not found")` if missing.
  - In `Problem._check()` (`model.py`, lines 60–77): reject whitespace-only `Staff.id` / `Staff.name` and negative counts in `ShiftTemplate.required_skills`.
  - In `assignments_to_grid()` (`model.py`, line 191): check `a.day < 0` alongside `a.day >= inst.D`.

### 2. Frontend `AbortController`, Selector Safety & CSV Export Hardening
- **File:** `static/index.html` (lines 306–310, 326–344, 365, 543, 565–574)
- **Changes:**
  - Pass an `AbortSignal` (`S.loadAbort`) into `api()` (lines 306–310) from `load()` (lines 326–344) to abort stale `/sample` and `/solve` requests (ignoring `AbortError`), and parse FastAPI `detail` JSON in `api()`.
  - Use `Math.ceil(S.problem.days / 7)` in `renderWeeks()` (line 365) and `CSS.escape(had.staff_id)` in `querySelector` (line 543).
  - In CSV export (lines 565–574): neutralize leading formula characters (`=`, `+`, `-`, `@`) in exported cells and defer `URL.revokeObjectURL(url)` with `setTimeout` after `a.click()`.

### 3. Expand Test Coverage
- **File:** `tests/test_api.py`
- **Changes:** Add `test_empty_cell_id_and_negative_skill_rejected` and `test_index_abort_and_csv_safety`, then verify with `pytest -q && ruff check .`.

---

## 65. `fair-teams-picker`
- **Path:** `D:\github local repo\wt\work-planner\projects\fair-teams-picker`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, Rule Arity & UTF-8 `load()`
- **File:** `src/teampick/core.py` (lines 18–31, 48–50)
- **Changes:**
  - In `_validate()` (lines 22–31): reject non-string or blank/whitespace-only `name` values, and reject `bool` or non-integer `skill` values (`TeamError`).
  - In `split()` (lines 48–50): validate that every rule in `apart + together` has `len(pair) == 2` and distinct players (`pair[0] != pair[1]`), raising `TeamError`.
  - In `load()` (lines 18–19): read `DATA` with `encoding="utf-8"` and wrap missing/corrupt JSON in `TeamError`.

### 2. Backend `PlayerIn` Schema, `/sample` Error Handling & `index()` Guard
- **File:** `src/teampick/api.py` (lines 18–21, 32–34, 51–53)
- **Changes:**
  - Define `PlayerIn(BaseModel)` (`name: str = Field(min_length=1, max_length=60)`, `skill: StrictInt = Field(ge=1, le=10)`) and validate `keep_apart`/`keep_together` as 2-element pairs on `SplitIn` (lines 18–21).
  - Catch `TeamError`/`OSError` in `sample()` (lines 32–34) as `HTTPException(500, ...)`, and in `index()` (lines 51–53) verify `(ROOT / "static" / "index.html").is_file()`, raising `HTTPException(404, detail="UI not found")` if missing.

### 3. Frontend Safe DOM, Contrast, Dark Mode & Interactive Controls
- **File:** `static/index.html` (lines 5–14, 20–29)
- **Changes:**
  - Replace `innerHTML` string interpolation of player names (`${n}`) with `document.createElement` + `textContent` (lines 24–25).
  - Darken `--grass` / `--grass2` to `#1b5e20` / `#226b27` (>6.5:1 against `#f8f8f2`), remove `opacity: .7`/`.8`/`.85` on `p`, `.lbl`, and `.team span`, add `@media (prefers-color-scheme: dark)`, and add `overflow-wrap: anywhere` on `.team div`.
  - Check `res.ok` on `/sample` and `/split` inside `try/catch`, surface failures in a `role="alert"` / `aria-live="polite"` banner, and add interactive player/rule controls + `"Pick teams"` button using `AbortController`.

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_invalid_rule_arity_and_self_pair`, `test_rejects_bool_float_and_blank_names`, and `test_index_safety_and_error_handling`, then verify with `pytest -q && ruff check .`.

---

## 66. `final-grade-needed`
- **Path:** `D:\github local repo\wt\work-planner\projects\final-grade-needed`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation & UTF-8 `load()`
- **File:** `src/gradeneed/core.py` (lines 16–18, 30–41)
- **Changes:**
  - In `_validate()` (lines 30–41): reject non-finite (`NaN`/`inf`) `weight`, `scores`, and `bands` values; reject `bool` values in `weight`, `drop_lowest`, `scores`, and `bands`, require integer `drop_lowest`, and reject blank/whitespace-only category or band names (`GradeError`).
  - In `load()` (lines 16–18): read `DATA` with `encoding="utf-8"` and wrap missing/corrupt JSON in `GradeError`.

### 2. Backend `CategoryIn` Schema, `/sample` Error Handling & `index()` Guard
- **File:** `src/gradeneed/api.py` (lines 18–20, 31–33, 46–48)
- **Changes:**
  - Replace untyped `categories` on `In` (lines 18–20) with `CategoryIn(BaseModel)` (`name: str = Field(min_length=1, max_length=80)`, `weight: float = Field(gt=0, le=100)`, `drop_lowest: StrictInt = Field(ge=0, le=100)`, `scores: list[float] = Field(max_length=200)`), and validate finite band cutoffs.
  - Map `GradeError`/`OSError` in `sample()` (lines 31–33) to `HTTPException(500, ...)` and guard `(ROOT / "static" / "index.html").is_file()` in `index()` (lines 46–48) with `HTTPException(404, detail="UI not found")`.

### 3. Frontend Input/Null Guards, Safe DOM, Contrast & Mobile Layout
- **File:** `static/index.html` (lines 4–14, 16–27)
- **Changes:**
  - Validate comma-separated scores in `rows()` (line 21) before `fetch`; guard `if (!D) return;` in `run()`; wrap `/sample` and `/analyse` in `try/catch` with `AbortController`; format array-shaped FastAPI 422 `detail` errors cleanly; and handle `j.standing === null` / `j.naive_mean === null` without `"null%"`.
  - Build table rows and `.res` cards via `document.createElement` + `.value`/`.textContent`, add `aria-label` on table inputs, and add `role="alert"` / `aria-live="polite"` on `#err`.
  - Darken `#6a7aa8` to `#46557a` and `--margin: #e4575f` to `#b4232c` on `--paper: #fffdf0` (>=4.5:1), add `@media (prefers-color-scheme: dark)` variables, and wrap `table` in a horizontally scrollable container with reduced mobile left padding (`@media (max-width: 600px)`).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_rejects_nan_inf_bool_and_blank_names`, `test_all_ungraded_standing_and_naive_mean_none`, and `test_index_safety_and_error_handling`, then verify with `pytest -q && ruff check .`.

---

## 67. `flashcard-review-scheduler`
- **Path:** `D:\github local repo\wt\work-planner\projects\flashcard-review-scheduler`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, `seeds` Guard & UTF-8 `load()`
- **File:** `src/recall/core.py` (lines 37–51, 106–116)
- **Changes:**
  - In `build()` (lines 37–46): reject blank/whitespace-only `Card.name`, reject `bool` for `days` or `hardness`, and require `math.isfinite(c.hardness)` (`DeckError`).
  - In `compare()` (lines 106–116): validate `seeds >= 1` (and not `bool`), raising `DeckError` instead of `ZeroDivisionError`.
  - In `load()` (lines 49–51): read `path.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError, KeyError)` into `DeckError`.

### 2. Backend `CardIn.name` Bound, `/sample` Error Handling & `index()` Guard
- **File:** `src/recall/api.py` (lines 19–20, 38–40, 52–54)
- **Changes:**
  - Add `min_length=1` on `CardIn.name` (line 20).
  - Read `DATA` with `encoding="utf-8"` in `sample()` (lines 38–40) and wrap missing/corrupt JSON in `HTTPException(500, ...)`.
  - In `index()` (lines 52–54): guard `(ROOT / "static" / "index.html").is_file()` with `HTTPException(404, detail="UI not found")`.

### 3. Frontend HTTP `ok`, `AbortController`, Contrast & Dynamic Winner
- **File:** `static/index.html` (lines 4, 10–14, 25–30)
- **Changes:**
  - Check `res.ok` on both `/sample` and `/compare` (lines 25–30), surface specific error messages, and add `days`/`seeds` controls that re-run `/compare` using `AbortController`.
  - Darken light-mode `--margin` (line 4) to `#b4232c` (>=5.5:1 on `--card: #fffdf6` for `.c.win h2`) and add `min-width: 0` on `.c` (line 11).
  - Highlight the strategy with the highest `recall` dynamically rather than hardcoding `k == "sm2"` (line 27).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_rejects_blank_names_bool_and_invalid_seeds` and `test_index_res_ok_and_contrast`, then verify with `pytest -q && ruff check .`.

---

## 68. `flat-pack-packer`
- **Path:** `D:\github local repo\wt\work-planner\projects\flat-pack-packer`
- **Approved By:** Agent 2 (`plan-critic`) on initial submission

### 1. Core Validation, `node_limit` Guard & UTF-8 `load()`
- **File:** `src/boxpack/core.py` (lines 43–57, 107–115)
- **Changes:**
  - In `validate()` (lines 48–57): require `math.isfinite` on `box_kg`, `box_litres`, `i.kg`, and `i.litres`, reject `bool` numeric values, and reject blank/whitespace-only `i.name` (`PackError`).
  - In `load()` (lines 43–45): read `path.read_text(encoding="utf-8")` and wrap `(OSError, json.JSONDecodeError, KeyError)` into `PackError`.
  - In `optimal()` (lines 107–115): validate `node_limit >= 1`, raising `PackError` for non-positive limits.

### 2. Backend `ItemIn`/`PackIn` Bounds, `/sample` Error Handling & `index()` Guard
- **File:** `src/boxpack/api.py` (lines 29–37, 53–55, 76–78)
- **Changes:**
  - Add `min_length=1` on `ItemIn.name` (line 30) and `allow_inf_nan=False` on `kg`/`litres` and `PackIn.box_kg`/`box_litres` (lines 31–37).
  - Read `DATA` with `encoding="utf-8"` in `sample()` (lines 53–55) and wrap missing/corrupt JSON in `HTTPException(500, ...)`.
  - In `index()` (lines 76–78): guard `(ROOT / "static" / "index.html").is_file()` with `HTTPException(404, detail="UI not found")`.

### 3. Frontend HTTP `ok` Checks, XSS Safety, Mobile `.tabs` & Accessibility
- **File:** `static/index.html` (lines 11, 22, 26, 30, 36–37)
- **Changes:**
  - Check `res.ok` on both `/sample` and `/pack` (line 37) before `.json()`.
  - Escape item names (or build `<li>` nodes with `textContent`) instead of interpolating raw `i` into `innerHTML` (line 36).
  - Collapse `.tabs` from `repeat(3, 1fr)` to `1fr` inside `@media(max-width:560px)` (lines 11, 22) and add `min-width: 0; overflow-wrap: anywhere` on `.tab`, `.box`, and `li`.
  - Add `role="tabpanel"` on `#grid` (line 26) and `aria-controls="grid"` on `.tab` buttons (line 30).

### 4. Expand Test Coverage
- **File:** `tests/test_all.py`
- **Changes:** Add `test_rejects_nan_inf_and_blank_names` and `test_index_res_ok_xss_and_mobile_tabs`, then verify with `pytest -q && ruff check .`.

---


## 69. flat-rent-estimator

- **Path:** `D:\github local repo\wt\work-planner\projects\flat-rent-estimator`
- **Stack:** Python 3.11+ (`fastapi`, `uvicorn`), vanilla JS/CSS in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** Non-finite `lam` / `area_m2` / `distance_km` / `Model.predict` inputs or `every < 2` in `split()` are accepted or crash, `load_rows()` lacks explicit UTF-8 encoding and `RentError` wrapping, `GET /metrics` recomputes ridge cross-validation on every request without error wrapping, `GET /` can 500 if `static/index.html` is missing, and `static/index.html` lacks `res.ok`/network error handling, `AbortController`, dark-mode & contrast polish, `<label for>` wiring, `role="status"` live region, and mobile layout refinements.

### 1. Core validation & error handling (`src/rentest/core.py`)
- **`load_rows()` (L19–22):** Open the CSV with `encoding="utf-8"` and wrap `OSError` / `csv.Error` / `ValueError` in `RentError`.
- **`split()` (L28–32):** Validate `every >= 2`, raising `RentError("every must be at least 2")` otherwise.
- **`Model.predict()` (L59–63):** Reject `NaN`, `inf`, or `bool` values in `row` with `RentError`.
- **`fit()` (L70–81):** Validate `lam >= 0` and finite, check that each row has `len(FEATURES)` finite numeric values, and verify finite `y` targets (raising `RentError` on invalid input).

### 2. API hardening (`src/rentest/api.py`)
- **`In` model (L19–23):** Add `allow_inf_nan=False` to `area_m2` and `distance_km` `Field` definitions so `NaN`/`Infinity` payloads are rejected with `422`.
- **`metrics()` (L34–36):** Cache `evaluate()` result (or wrap `RentError` / `OSError` in `HTTPException(status_code=500, detail=...)`) so `GET /metrics` does not refit on every request or leak raw tracebacks.
- **`index()` (L48–50):** Check `(ROOT / "static" / "index.html").is_file()` before returning `FileResponse`, raising `HTTPException(status_code=404, detail="UI not found")` if absent.

### 3. Frontend resilience, accessibility, dark mode & mobile (`static/index.html`)
- **`run()` (L27–32):** Add `AbortController` (ignoring `AbortError`), check `res.ok`, and wrap `fetch('/estimate', ...)` in `try/catch`; on failure, set `$('p').textContent = 'Could not estimate the rent. Try again.'` and clear `$('cf').innerHTML = ''` while preserving `const my=++seq`.
- **`fetch('/metrics')` (L34):** Check `res.ok` and add `.catch()` setting `$('note').textContent = 'Accuracy figures unavailable right now.'`.
- **Accessibility (L18–22):** Add `role="status"` on `<div class="price" id="p">` and wire `for="a"`, `for="b"`, `for="d"`, `for="g"` on the slider `<label>` elements.
- **Visual contrast, dark mode & mobile (L4–15):** Add `@media (prefers-color-scheme: dark)` `:root` tokens and dark `.track` styling; darken light-mode `--teal` (`#0f8b8d` -> `#0b6e70`); replace `opacity: .6` on `.price small` / `th` with an accessible muted ink token; add `min-width: 0` on `.card` and a compact `@media (max-width: 520px)` rule.

### 4. Tests & verification (`tests/test_all.py`)
- Add `test_core_validation_nan_lam_and_split` covering `NaN`/`inf` `lam`, `Model.predict` non-finite/`bool` inputs, and `split(..., every=1)`.
- Add `test_index_res_ok_xss_and_mobile_tabs` verifying `res.ok` error handling, `AbortController`, `role="status"`, `<label for>`, and responsive/dark CSS rules in `static/index.html`, plus `allow_inf_nan=False` on `POST /estimate`.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 70. garden-planting-calendar

- **Path:** `D:\github local repo\wt\work-planner\projects\garden-planting-calendar`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `load_crops()` lacks explicit UTF-8 encoding and `PlanError` wrapping, `sowing_plan()` can infinite-loop if `succession_weeks < 0`, `build()` allows duplicate crop names into `layout()`, `GET /crops` and `GET /` lack error/missing-file guards, and `static/index.html` lacks `try/catch`, `res.ok` on `/crops`, `AbortController`, array-shaped 422 `detail` formatting, XSS escaping, bed-clearing on error, and empty-sowing feedback.

### 1. Core validation & edge cases (`src/gardenplan/core.py`)
- **`load_crops(path=DATA)` (L36–38):** Read `path.read_text(encoding="utf-8")` and wrap `OSError`, `json.JSONDecodeError`, `KeyError`, and `TypeError` in `PlanError`.
- **`sowing_plan(crop, ...)` (L41–63):** Validate `crop.days_to_harvest > 0` and `crop.succession_weeks >= 0` (raising `PlanError` otherwise) so malformed crop definitions cannot trigger an infinite loop in `while True:` (L53–62).
- **`build(names, ...)` (L93–103):** Reject duplicate crop names in `names` with `PlanError` so a crop is never placed twice in `layout()`.

### 2. API robustness (`src/gardenplan/api.py`)
- **`crops()` (L35–37):** Wrap `load_crops()` `PlanError` in `HTTPException(status_code=500, detail=...)`.
- **`index()` (L55–57):** Check `(ROOT / "static" / "index.html").is_file()` before returning `FileResponse`, raising `HTTPException(status_code=404, detail="UI not found")` if missing.

### 3. Frontend error handling, cancellation, XSS & empty state (`static/index.html`)
- **Network/error handling & cancellation (L25–30):** Wrap `go()` in `try/catch`, check `res.ok` on `/crops` as well as `/plan`, and use `AbortController` to cancel in-flight requests on repeated clicks (ignoring `AbortError`). In `catch` and `!r.ok`, clear `$("b").innerHTML = ""`, format array-shaped FastAPI 422 `detail` cleanly, and set `$("g").textContent = "Could not plan the season. Try again."` on network/parse failures.
- **XSS safety (L29–30):** Escape crop names (or render with `textContent`) instead of interpolating raw `n` or `c` into `innerHTML`.
- **Empty season row (L29):** When `s.length === 0` (crop cannot mature before frost), render a muted `"No sowings fit before frost"` label inside `.track` instead of an empty bar.

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_rejects_duplicate_crops_and_bad_succession` verifying `build(["Peas", "Peas"], LF, FF, 2)` and negative `succession_weeks` raise `PlanError`, and `POST /plan` with duplicate crops returns `422`.
- Add `test_index_has_plan_error_and_abort` verifying `GET /` contains `"Could not plan the season"`, `AbortController`, and clears `#b` on error.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 71. gift-budget-splitter

- **Path:** `D:\github local repo\wt\work-planner\projects\gift-budget-splitter`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `build()` accepts `bool` for `budget`/`price`/`joy`, silently truncates float `price`/`joy` via `int()`, and allows blank/whitespace-only person or gift names; `load()` lacks UTF-8 encoding and `GiftError` wrapping; `PlanIn` uses untyped `dict[str, Any]`; `GET /sample` and `GET /` lack error/missing-file guards; `pyproject.toml` has the wrong package name `"transit-pass-chooser"`; and `static/index.html` lacks `res.ok` checks, `AbortController`, XSS-safe DOM rendering, mobile grid overflow protection (`minmax(300px, 1fr)`), and live-region attributes.

### 1. Core validation & edge cases (`src/giftbudget/core.py`)
- **`build(people, budget)` (L28–36):** Reject `bool` values for `budget`, `price`, and `joy`, reject non-integer `price` / `joy` (instead of truncating floats via `int()`), and reject blank/whitespace-only person or gift names with `GiftError`.
- **`load(path=DATA)` (L72–73):** Read `path.read_text(encoding="utf-8")` and wrap `OSError` / `json.JSONDecodeError` in `GiftError`.

### 2. API robustness & metadata (`src/giftbudget/api.py`, `pyproject.toml`)
- **`PlanIn` & `plan()` (`src/giftbudget/api.py:18–20, 48–52`):** Replace untyped `dict[str, Any]` with a strict `GiftIn(BaseModel)` (`name: str = Field(min_length=1, max_length=60)`, `price: StrictInt = Field(ge=1, le=2000)`, `joy: StrictInt = Field(ge=1, le=10)`) and `budget: StrictInt = Field(ge=1, le=2000)`. In `plan()`, convert `body.people` with `{p: [g.model_dump() for g in gs] for p, gs in body.people.items()}` before calling `build()`, and catch `TypeError` alongside `(GiftError, KeyError, ValueError)`.
- **`sample()` & `index()` (`src/giftbudget/api.py:31–33, 56–58`):** Map `GiftError` / `OSError` in `/sample` to `HTTPException(status_code=500, detail=...)` and guard `(ROOT / "static" / "index.html").is_file()` in `index()` with `HTTPException(status_code=404, detail="UI not found")`.
- **`pyproject.toml` (L2):** Fix package `name` from `"transit-pass-chooser"` to `"gift-budget-splitter"`.

### 3. Frontend error handling, XSS, mobile layout & accessibility (`static/index.html`)
- **HTTP status checking & cancellation (L21–33):** Check `res.ok` on both `/sample` and `/plan` before `.json()`, and use `AbortController` on `#go` clicks to cancel stale requests (ignoring `AbortError`).
- **XSS safety (L29–30):** Build `<li>` and `<span>` elements via `document.createElement` + `textContent` instead of interpolating raw `n` and `g.name` into `d.innerHTML`.
- **Mobile grid overflow (L10–11):** Change `.cols` `minmax(300px, 1fr)` to `minmax(min(300px, 100%), 1fr)` and add `min-width: 0` on `.col`.
- **Accessibility (L17–18):** Add `role="status"` on `#sub` and `aria-live="polite"` on `#out`.

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_rejects_bool_float_and_blank_names` verifying `build` rejects `bool` `price`/`joy`/`budget`, float `price`, and whitespace names with `GiftError`, and `POST /plan` returns `422`.
- Add `test_index_res_ok_xss_and_mobile_grid` verifying `GET /` includes `res.ok` checks, `AbortController`, `textContent`, `aria-live="polite"`, and `minmax(min(300px, 100%), 1fr)`.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 72. gradient-descent-lab

- **Path:** `D:\github local repo\wt\work-planner\projects\gradient-descent-lab`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS/SVG in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `descend()` accepts `lr=NaN`/`inf` (since `NaN <= 0` is `False`) and `bool` `steps`, `closed_form()` raises `ZeroDivisionError` on empty inputs or `ValueError` on mismatched lengths instead of `GDError`, `GET /experiment` recomputes on every request, `GET /` lacks a missing-file guard, and `static/index.html` lacks an early `if (!D) return;` guard, `AbortController`, `res.ok` / `try-catch` error handling, `Math.log10(Math.max(v, 1e-12))` safety, dark-mode `.seg button.on` contrast, and `aria-pressed` on scaling buttons.

### 1. Core validation & edge cases (`src/gdlab/core.py`)
- **`descend(xs, ys, lr, steps=400, scale=False)` (L44–46):** Require `math.isfinite(lr)` and `not isinstance(steps, bool)` (raising `GDError` on `NaN`/`inf`/`bool` inputs).
- **`closed_form(xs, ys)` (L24–32):** Guard `not xs or len(xs) != len(ys)` with `GDError` instead of `ZeroDivisionError` or late `zip(..., strict=True)` `ValueError`.

### 2. API robustness (`src/gdlab/api.py`)
- **`table()` (L39–41):** Precompute or `@lru_cache(maxsize=1)` the `/experiment` response since `XS`, `YS`, and `LRS` are module constants.
- **`index()` (L44–46):** Guard `(STATIC / "index.html").is_file()` with `HTTPException(status_code=404, detail="UI not found")`.
- With `math.isfinite(lr)` enforced in `descend()`, `GET /descend?lr=nan` returns `422`.

### 3. Frontend error handling, request cancellation, contrast & accessibility (`static/index.html`)
- **Slider race & error handling (L127–172):** Guard `if (!D) return;` at the start of `go()`, use `AbortController` to cancel stale `/descend` requests during rapid slider dragging (ignoring `AbortError`), check `res.ok` on `/descend`, `/data`, and `/experiment`, and wrap both `go()` and the initial load in `try/catch` to show a clear `.msg.bad` error if requests fail.
- **Log-loss floor (L145):** Guard `Math.log10(Math.max(v, 1e-12))` so zero loss cannot produce `-Infinity`.
- **Dark-mode button contrast & accessibility (L12–17, 35, 84–87, 130–131):** Set dark-mode `.seg button.on { color: #0d1116; }` (>9:1 contrast against `--acc: #4fc3cc`), and set `aria-pressed` on `#s0` and `#s1` so screen readers announce the active scaling toggle.

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_rejects_nan_lr_and_empty_closed_form` verifying `descend(XS, YS, float("nan"))` and `closed_form([], [])` raise `GDError`, and `GET /descend?lr=nan` returns `422`.
- Add `test_index_resilience_abort_and_dark_contrast` verifying `GET /` includes `AbortController`, `if (!D) return`, `aria-pressed`, and the dark-mode `.seg button.on` contrast fix.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 73. grocery-aisle-route

- **Path:** `D:\github local repo\wt\work-planner\projects\grocery-aisle-route`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS/SVG in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `load()` lacks UTF-8 encoding and `RouteError` wrapping, `exact_order(store, [])` crashes with `ValueError: min() arg is an empty sequence`, `RouteIn` allows empty item strings before `check_items()`, `GET /` lacks a missing-file guard, and `static/index.html` lacks `res.ok` / `try-catch` error handling, `AbortController`, a `d.list_order_length > 0` guard, dynamic `store.aisles - 1` SVG X-scaling, and accessible light-mode `--mint` contrast.

### 1. Core validation & edge cases (`src/aislewalk/core.py`)
- **`load(path=DATA)` (L42–50):** Read `path.read_text(encoding="utf-8")` and wrap `OSError`, `json.JSONDecodeError`, `KeyError`, and `TypeError` in `RouteError`.
- **`exact_order(store, items)` (L77–107):** Guard `if not items: raise RouteError("shopping list is empty")` at entry so direct calls with `[]` do not crash at `min(range(n), ...)` (L102).

### 2. API robustness (`src/aislewalk/api.py`)
- **`RouteIn` (L19–20):** Constrain item strings with `Annotated[str, Field(min_length=1, max_length=60)]` so empty strings fail fast with `422`.
- **`index()` (L57–59):** Guard `(ROOT / "static" / "index.html").is_file()` with `HTTPException(status_code=404, detail="UI not found")`.

### 3. Frontend error handling, SVG scaling, contrast & cancellation (`static/index.html`)
- **Error handling & cancellation (L88–101, 138–147):** Check `res.ok` on `/store` and `/route`, wrap both `go()` and the initial load in `try/catch` (showing a visible error message in `#st` / `#none`), and use `AbortController` in `go()` to cancel stale `/route` requests when checkboxes are toggled rapidly (ignoring `AbortError`).
- **Division-by-zero & SVG scaling (L78, 98):** Guard `d.list_order_length > 0` before computing `(1 - d.length / d.list_order_length) * 100` (L98) so `0/0` never renders `NaN%`, and replace hardcoded `7` in `X = a => 50 + a * (540 / 7)` (L78) with `Math.max(1, store.aisles - 1)` so any aisle count scales inside the 640px SVG.
- **WCAG contrast (L10, 133–134):** Darken light-mode `--mint` from `#2fa58c` (~3.05:1 on `--panel: #ffffff`) to `#1c7a66` (>=5.0:1).

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_exact_order_empty_and_missing_load` verifying `exact_order(S, [])` and `load(Path("nonexistent.json"))` raise `RouteError`.
- Add `test_index_resilience_abort_and_contrast` verifying `GET /` includes `res.ok` checks, `AbortController`, `store.aisles - 1`, and `#1c7a66`.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 74. gym-week-planner

- **Path:** `D:\github local repo\wt\work-planner\projects\gym-week-planner`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `load()` lacks UTF-8 encoding and `PlanError` wrapping, `plan()` does not validate `minutes_per_day >= 1` / `gap_slots >= 0` / non-`bool` or reject duplicate exercise names, `PlanIn.exercises` allows empty strings before `plan()`, `GET /exercises` and `GET /` lack error/missing-file guards, and `static/index.html` lacks `try/catch`, `res.ok` on `/exercises`, `AbortController`, `budget` range validation, array-shaped 422 `detail` formatting, `#w` clearing on error, and WCAG-compliant `.row.rest` contrast.

### 1. Core validation & edge cases (`src/liftweek/core.py`)
- **`load(path=DATA)` (L24–28):** Read `path.read_text(encoding="utf-8")` and wrap `OSError`, `json.JSONDecodeError`, `KeyError`, and `TypeError` in `PlanError`.
- **`plan(names, train_days, minutes_per_day, gap_slots=1)` (L38–50):** Validate `minutes_per_day >= 1` and `gap_slots >= 0` (rejecting `bool`), and reject duplicate exercise names in `names` with `PlanError`.

### 2. API robustness (`src/liftweek/api.py`)
- **`PlanIn.exercises` (L18–19):** Constrain items with `Annotated[str, Field(min_length=1, max_length=60)]` so empty strings fail fast with `422`.
- **`exercises()` & `index()` (L32–34, 45–47):** Map `PlanError` / `OSError` in `/exercises` to `HTTPException(status_code=500, detail=...)` and guard `(ROOT / "static" / "index.html").is_file()` in `index()` with `HTTPException(status_code=404, detail="UI not found")`.

### 3. Frontend error handling, cancellation & contrast (`static/index.html`)
- **Error handling & request cancellation (L90–120):** Wrap `init()` (L90–96) and `go()` (L98–120) in `try/catch`, check `res.ok` on `/exercises`, and use `AbortController` in `go()` to cancel stale `/plan` requests when toggles/inputs change rapidly (ignoring `AbortError`).
- **Validation & error clearing (L98–120):** Validate `Number.isFinite(budget) && budget >= 10 && budget <= 180` before fetching, format array-shaped FastAPI 422 `detail` cleanly, and clear `$("w").innerHTML = ""` on error so stale plans are not left visible.
- **WCAG contrast on rest days (L39):** Remove `opacity: .6` on `.row.rest` and style rest rows with `background: var(--paper)` at full opacity.

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_rejects_duplicate_exercises_and_bad_budget` verifying `plan(["Squat", "Squat"], 3, 45)` and `plan(["Squat"], 3, 0)` raise `PlanError`, and `POST /plan` with duplicate exercises returns `422`.
- Add `test_index_resilience_abort_and_rest_contrast` verifying `GET /` includes `AbortController`, `res.ok` checks, and does not apply `opacity:.6` to `.row.rest`.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 75. habit-streak-keeper

- **Path:** `D:\github local repo\wt\work-planner\projects\habit-streak-keeper`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `load()` lacks UTF-8 encoding and `StreakError` wrapping, `runs()` accepts `bool` `grace`, `heatmap()` does not validate `weeks >= 1` or reject future check-in dates, `StreakIn` allows `bool` `grace_days`, `GET /sample` and `GET /` lack error/missing-file guards, and `static/index.html` has low dark-mode `.hero` contrast (`#fff` on `--accent: #ff7fa8`), `opacity: .8` on `.hero .meta`, no `res.ok` / `try-catch` error handling, no live-region role on `#note`, and hardcoded `"one grace day"` wording.

### 1. Core validation & edge cases (`src/streakkeep/core.py`)
- **`load()` (L17–18):** Read `DATA.read_text(encoding="utf-8")` and wrap `OSError` / `json.JSONDecodeError` in `StreakError`.
- **`runs(days, grace)` & `heatmap(raw, today, weeks=9)` (L28–34, 71–82):** Reject `bool` for `grace`, validate `weeks >= 1` (and non-`bool`) in `heatmap()`, and reject future check-in dates (`> today`) in `heatmap()` for consistency with `summary()`.

### 2. API robustness (`src/streakkeep/api.py`)
- **`StreakIn` (L19–22):** Add `min_length=1` on `done` and `StrictInt` on `grace_days`.
- **`sample()` & `index()` (L33–35, 51–53):** Map `StreakError` / `OSError` in `/sample` to `HTTPException(status_code=500, detail=...)` and guard `(ROOT / "static" / "index.html").is_file()` in `index()` with `HTTPException(status_code=404, detail="UI not found")`.

### 3. Frontend dark-mode contrast, error handling & accessibility (`static/index.html`)
- **Dark-mode `.hero` contrast fix (L9–17, 25–28):** Add `--accent-ink: #ffffff` (light) / `#1d0f17` (dark, >9:1) for `.hero` instead of hardcoded `color: #fff`, and remove `opacity: .8` on `.hero .meta` (L28).
- **Error handling, live region & pluralization (L70, 73–87):** Wrap `/sample` and `/streak` fetches in `try/catch`, check `res.ok` on both, show a clear fallback message in `#note` (`role="status"` / `aria-live="polite"`) if loading fails, and pluralize `grace_days` dynamically at L82 and L86 instead of hardcoding `"one grace day"`.

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_heatmap_weeks_validation_and_future_date` verifying `heatmap(RAW["done"], TODAY, weeks=0)` and `runs([], True)` raise `StreakError`.
- Add `test_index_dark_hero_contrast_and_error_handling` verifying `GET /` includes `--accent-ink`, `res.ok` checks, `try`/`catch` error handling, and `role="status"` on `#note`.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 76. hash-table-lab

- **Path:** `D:\github local repo\wt\work-planner\projects\hash-table-lab`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `measure()` raises `ZeroDivisionError` when `trials <= 0`, `curves([])` silently succeeds with empty lists, `GET /curves` uses manual `_CACHE` mutation without `HashError` wrapping, `GET /` lacks a missing-file guard, and `static/index.html` lacks `r.ok` checking, has an unused `max` variable, hardcodes `[5]` instead of `.at(-1)`, has low dark-mode `h1 span` contrast (`#f0605b` on `#ecebe6`), and lacks `aria-live="polite"` on `#n` and `min-width: 0` on `.col`.

### 1. Core validation & edge cases (`src/hashlab/core.py`)
- **`measure(kind, load, m=1009, trials=8, seed=0)` (L106–120):** Validate `trials >= 1` (and `not isinstance(trials, bool)`), raising `HashError` instead of `ZeroDivisionError` at L120 when `trials <= 0`.
- **`curves(loads, m=1009)` (L123–130):** Reject empty `loads` with `HashError`.

### 2. API robustness (`src/hashlab/api.py`)
- **`get_curves()` (L25–29):** Replace manual `_CACHE` mutation with `@lru_cache(maxsize=1)` and wrap `HashError` in `HTTPException(status_code=500, detail=...)`.
- **`index()` (L32–34):** Guard `(STATIC / "index.html").is_file()` with `HTTPException(status_code=404, detail="UI not found")`.

### 3. Frontend error handling, dark-mode contrast & accessibility (`static/index.html`)
- **HTTP status checking & dynamic index (L15–17):** Check `if (!r.ok) throw new Error(r.status)` before `r.json()`, remove unused `const max = Math.log(60)` (L15), and replace hardcoded `[5]` (L17) with `.at(-1)` so the summary matches any `loads` array length.
- **Dark-mode header `h1 span` contrast (L6, 11):** Fix dark-mode `header` / `h1 span` so `h1 span` maintains >=4.5:1 contrast (either keeping `header` dark `#0b0b0b` / `#ecebe6` text or using `#b91c1c` for `header h1 span` in dark mode).
- **Accessibility & overflow (L8, 13):** Add `aria-live="polite"` on `#n` and `min-width: 0` on `.col`.

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_measure_rejects_nonpositive_trials_and_empty_loads` verifying `measure("linear", 0.5, trials=0)` and `curves([])` raise `HashError`.
- Add `test_index_res_ok_live_region_and_contrast` verifying `GET /` includes `r.ok`, `aria-live="polite"`, `.at(-1)`, and the dark-mode header contrast fix.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---


## 77. heating-schedule-optimizer

- **Path:** `D:\github local repo\wt\work-planner\projects\heating-schedule-optimizer`
- **Stack:** Python 3.10+ (`fastapi`, `uvicorn`), vanilla JS/CSS/SVG in `static/index.html`, `pytest` + `ruff` (`tests/test_all.py`)
- **Problem:** `load()` lacks UTF-8 encoding and `HeatError` wrapping, `validate()` accepts `NaN`/`inf` and `loss_per_h > 1`, `simulate()` does not check `len(schedule) == day.hours`, `optimise()`/`thermostat()` skip `validate(day)`, `PlanIn` lacks `allow_inf_nan=False`, `plan()` does not catch `HeatError`, `GET /` lacks a missing-file guard, and `static/index.html` lacks `res.ok` checks, interactive `start_temp`/`comfort_target` controls with `AbortController`, accessible `.s b.g` / SVG text contrast, and dynamic `day.price.length` scaling.

### 1. Core validation & edge cases (`src/heatplan/core.py`)
- **`load(path=DATA)` (L45–47):** Read `path.read_text(encoding="utf-8")` and wrap `OSError`, `json.JSONDecodeError`, `KeyError`, and `TypeError` in `HeatError`.
- **`validate(day)` (L50–56):** Require `math.isfinite` on house parameters, `outdoor`, and `price`, and require `0 < h.loss_per_h <= 1` (values `> 1` flip temperature sign).
- **`simulate()`, `optimise()`, `thermostat()` (L86–136):** Validate `len(schedule) == day.hours` in `simulate()` (raising `HeatError` instead of `IndexError` at L90) and call `validate(day)` in `optimise()` and `thermostat()`.

### 2. API robustness (`src/heatplan/api.py`)
- **`PlanIn` (L19–22):** Set `allow_inf_nan=False` on `start_temp`, `comfort_target`, and `thermostat_setpoint`.
- **`plan()` & `index()` (L38–47, 50–52):** Catch `HeatError` in `plan()` as `HTTPException(status_code=422, detail=...)` and guard `(ROOT / "static" / "index.html").is_file()` in `index()` with `HTTPException(status_code=404, detail="UI not found")`.

### 3. Frontend error handling, contrast, dynamic scaling & controls (`static/index.html`)
- **HTTP status checking & controls (L19–29):** Check `res.ok` on both `/day` and `/plan` before `.json()`, and add `start_temp` / `comfort_target` inputs wired to `go()` with `AbortController` to cancel stale `/plan` requests.
- **WCAG contrast (L8, 23–24, 28):** Darken `.s b.g` from `#2f9e5a` to `#1e7a42` (>=4.5:1 on light `--card`, with dark-mode contrast preserved via token if needed), and replace `fill="currentColor" opacity=".6"` / `".7"` on SVG axis/legend text (L23–24, L28) with `fill="var(--mute)"` at full opacity.
- **Dynamic forecast length (L18, 22, 24, 28):** Derive `X` scale and hour ticks from `day.price.length` rather than hardcoding `48`.

### 4. Expanded tests (`tests/test_all.py`)
- Add `test_validate_nan_loss_and_simulate_length` verifying `validate` rejects `NaN` and `loss_per_h > 1`, and `simulate(D, [False])` raises `HeatError`.
- Add `test_index_res_ok_contrast_and_dynamic_hours` verifying `GET /` includes `res.ok` checks, `day.price.length`, `AbortController`, and `#1e7a42` / `var(--mute)`.
- Run `pytest -q && ruff check .` to verify all tests and lint checks pass.

---