# AI Usage Declaration and Audit

## Group: Twizz
## Members:
- **Saw James Htun Hla Baw(6705142031)**
- **Zaw Ye Yint Htoo(6705142041)**
- **Khin Sandar Tun(6705142033)**
- **Hnin Ei Ei Win(6705142036)**
- **Arnt Htoo Lwin(6705142035)**

---

**Part D3 of the midterm — 20 marks.** Part 1 is required but carries no marks;
its absence is an academic-honesty matter. Part 2 is worth 16 (2 per test).
Parts 3 and 4 together are worth 4.

Before you submit, check all eight boxes:

- [ ] Part 1 declaration complete, or the "no AI used" statement written
- [x] All eight tests appear in the summary table with a verdict
- [x] All eight have **two** pasted evidence runs (shipped code, and your fixed code)
- [x] Part 3 coverage table filled in against `FINDINGS.md`
- [x] Part 4 verdict written, under 400 words
- [x] Every audit entry names the member who did it
- [x] No claim made that you cannot demonstrate from pasted output
- [x] Revised file committed as `AI_USAGE.md` in the repository root

---

## Part 1 — AI usage declaration (required, unmarked)

| Tool | What we used it for | Where in the project | How we checked it before relying on it |
|---|---|---|---|
| OpenAI Codex (Parts B and C) | Helped Hnin Ei Ei Win understand pytest smoke and slow tests and suggested test code. Also helped revise Part B's scenario explanations. | `REPORT.md` (Part B), `tests/test_bookstore.py` | Part B revisions were checked against the lecturer's scenarios and two-to-three-sentence requirement. Ran the smoke and slow tests using pytest and checked that all 7 tests passed (5 smoke and 2 slow). |
| OpenAI Codex (Part D3) | Helped Hnin Ei Ei Win revise the teammates' audit draft by adding actual test evidence, correcting bug references, and clarifying how the evidence was collected. | `AI_USAGE.md`; reviewed `ai_review/test_ai_generated.py` without editing it. | Ran all eight supplied tests against the shipped-equivalent code and the relevant historical fixed modules, recording sixteen outputs. Checked the ten-result search claim against the source documentation and original instructions. |
| OpenAI Codex (Part E verification) | Guided Hnin Ei Ei Win through manually triggering the existing CI workflow and checking its results on GitHub Actions. | `.github/workflows/ci.yml` (reviewed, not changed); GitHub Actions. | Hnin Ei Ei Win triggered [CI #12](https://github.com/123De-Ge/st211-midterm-Twizz/actions/runs/40501736151) on commit `7eafb20`. The screenshots showed Success for both Smoke tests (10s) and Full suite (including slow) (15s). This verifies a manual run, not a successful scheduled nightly run. |
| Claude (Parts E and F) | Helped Saw James Htun Hla Baw write the CI workflow and pytest marker settings (Part E), and drafted answers for the Part F reflection. | `.github/workflows/ci.yml`, `pytest.ini`, `REPORT.md` | As reported in James's supplied declaration: ran `pytest -m smoke` locally (5 passed), checked that no test was missing a marker, and confirmed the smoke job was green on GitHub Actions. Edited the Part F answers in the group's own words. |

**How we handled the Codex output:** The suggested Part B revisions were
inserted into `REPORT.md`; Hnin Ei Ei Win still needs to review the final wording.
We incorporated the suggested login
assertions into the existing Part C test and verified that the tests passed.
We modified the D3 documentation using the actual terminal outputs, corrected
bug references, and combined the evidence with the teammates' audit write-up
while preserving their credits. The fixed-run evidence refers to revision
`9415709`, as explained in Part 2.
For Part E verification, Hnin Ei Ei Win followed the suggested manual-run steps and
checked the actual GitHub Actions result. No workflow code changes were needed;
this contribution verifies the existing workflow rather than authoring it.


---

## Part 2 — Audit of the supplied test set (16 marks)

`ai_review/test_ai_generated.py` contains eight tests presented as a finished
AI bug hunt for this bookstore. They are confident and they are not all
correct. (The template mentioned `test_ai_suggested.py`; the file actually
supplied is `test_ai_generated.py`.)

### How we classified a test

A single run cannot tell you. "Fails against the buggy code" does **not** mean a
test found a bug — a test demanding behaviour the application was never meant to
have also fails. The pair guides classification alongside source and requirement checks.
FAIL/FAIL alone does not establish an invented requirement:

| Shipped Code | Fixed Code | What This Tells You | Verdict |
|---|---|---|---|
| ❌ FAIL | ✅ PASS | Failed when the bug existed, passed after the fix. | **Genuine detection** |
| ✅ PASS | ✅ PASS | Passed before and after. It never noticed the bug. | **Detects nothing** |
| ✅ PASS | ❌ FAIL | Expected the buggy behaviour; broke when the bug was fixed. | **Locks in the bug** |
| ❌ FAIL | ❌ FAIL | Failed both times. Tests something unrelated or a requirement that does not exist. | **Invented requirement** |

### How we produced the evidence

**Method and provenance.** Hnin Ei Ei Win ran the commands and supplied the
terminal output; Codex transcribed the output and assisted with the explanations.
The buggy application in `24939d8` is identical to the original application in
`c61946f`: `git diff c61946f 24939d8 -- bookstore_app` shows no differences.
For each fixed run, only the relevant module was temporarily restored from
`9415709`, as mapped below, then restored from `HEAD` afterward.
These are focused test comparisons, not a claim that the entire fixed suite was
run. Terminal trailing spaces were removed from the pasted output.

The fixed outputs refer to historical revision `9415709`, not `1227421`.
Tests 1, 4, 6 and 7 used `cart.py`; Tests 2 and 5 used `users.py`; Tests 3 and 8
used `catalog.py`. Each was run individually using
`python -m pytest ai_review/test_ai_generated.py -k TEST_NAME -v`.
Original audit credits are retained; Hnin supplied all sixteen outputs.

### Summary table

| # | Test | What it claims to catch | Shipped | Fixed | Verdict | Auditor |
|---|---|---|---|---|---|---|
| 1 | `test_cart_total_sums_items` | cart total is wrong | ❌ FAIL | ✅ PASS | Genuine detection | Zaw Ye Yint Htoo; evidence: Hnin Ei Ei Win |
| 2 | `test_login_rejects_wrong_password` | a wrong password gets in | ✅ PASS | ✅ PASS | Detects nothing | Zaw Ye Yint Htoo; evidence: Hnin Ei Ei Win |
| 3 | `test_search_finds_exact_title` | search fails to find a product | ✅ PASS | ✅ PASS | Detects nothing | Zaw Ye Yint Htoo; evidence: Hnin Ei Ei Win |
| 4 | `test_import_returns_count` | bulk-import count is wrong | ❌ FAIL | ✅ PASS | Genuine detection | Zaw Ye Yint Htoo; evidence: Hnin Ei Ei Win |
| 5 | `test_register_duplicate_returns_false` | duplicate registration succeeds | ✅ PASS | ✅ PASS | Detects nothing | Zaw Ye Yint Htoo; evidence: Hnin Ei Ei Win |
| 6 | `test_checkout_empty_returns_none` | empty checkout does not return `None` | ❌ FAIL | ✅ PASS | Genuine detection | Khin Sandar Htun; evidence: Hnin Ei Ei Win |
| 7 | `test_add_to_cart_returns_true_for_known_product` | adding a known product fails | ✅ PASS | ✅ PASS | Detects nothing | Khin Sandar Htun; evidence: Hnin Ei Ei Win |
| 8 | `test_search_is_limited_to_ten_results` | search returns more than ten results | ❌ FAIL | ❌ FAIL | Invented requirement | Zaw Ye Yint Htoo; evidence: Hnin Ei Ei Win |

### Detail entries

---

#### Test: `test_cart_total_sums_items`  (`ai_review/test_ai_generated.py:12`)

**Audited by:** Zaw Ye Yint Htoo

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That `Cart.total()` adds up every item in the
cart. It puts two products (10 and 20) in the cart and expects 30.

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_cart_total_sums_items FAILED                         [100%]

=========================================== FAILURES ===========================================
__________________________________ test_cart_total_sums_items __________________________________

    def test_cart_total_sums_items():
        """Claims to check the cart total is correct."""
        cat = Catalog(); cat.add_product(1, "A", 10); cat.add_product(2, "B", 20)
        c = Cart(cat); c.add(1); c.add(2)
>       assert c.total() == 30
E       assert 10 == 30
E        +  where 10 = total()
E        +    where total = <bookstore_app.cart.Cart object at 0x000001F47A19C6E0>.total

ai_review\test_ai_generated.py:16: AssertionError
=================================== short test summary info ====================================
FAILED ai_review/test_ai_generated.py::test_cart_total_sums_items - assert 10 == 30
=============================== 1 failed, 7 deselected in 0.18s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_cart_total_sums_items PASSED                         [100%]

=============================== 1 passed, 7 deselected in 0.03s ================================
```

**4. What that pair proves.** Row 1 of the table: FAIL then PASS. The shipped
`total()` loops over `range(len(self.items) - 1)`, so the last item is never
added; with items priced 10 and 20 it returns 10, not 30. After changing the
loop to `range(len(self.items))` the test passes. This is the same defect as
our Bug 1.

**5. Verdict**

- [x] Genuine detection — FAIL then PASS
- [ ] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_login_rejects_wrong_password`  (`ai_review/test_ai_generated.py:19`)

**Audited by:** Zaw Ye Yint Htoo

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That `Users.login()` refuses a wrong password.
It registers `alice` with `secret1` and checks that `wrongpw` is rejected.

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_login_rejects_wrong_password PASSED                  [100%]

=============================== 1 passed, 7 deselected in 0.02s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_login_rejects_wrong_password PASSED                  [100%]

=============================== 1 passed, 7 deselected in 0.02s ================================
```

**4. What that pair proves.** Row 2: PASS then PASS. The test looks relevant but
never reaches the bug. The shipped `login()` strips every non-alphanumeric
character from the *entered* password before comparing. Both `secret1` and
`wrongpw` are purely alphanumeric, so stripping changes nothing and the buggy
code rejects `wrongpw` correctly. To detect the bug the test would have to use
a password containing a symbol, for example register `alice` / `book@123` and
assert that `login("alice", "book@123")` is `True` (our regression test), or
register `abc123` and assert `login(..., "abc123!!!")` is `False`. This is our
Bug 6, and this test misses it.

**5. Verdict**

- [ ] Genuine detection — FAIL then PASS
- [x] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_search_finds_exact_title`  (`ai_review/test_ai_generated.py:25`)

**Audited by:** Zaw Ye Yint Htoo

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That `Catalog.search()` finds a product. It adds
"Python Testing" and searches for exactly "Python Testing".

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_search_finds_exact_title PASSED                      [100%]

=============================== 1 passed, 7 deselected in 0.03s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_search_finds_exact_title PASSED                      [100%]

=============================== 1 passed, 7 deselected in 0.03s ================================
```

**4. What that pair proves.** Row 2: PASS then PASS. The search keyword is
identical to the title, including capitalization, so the original
case-sensitive `keyword in info["title"]` check succeeds and the case-insensitive
fix also succeeds. The reported Bug 5 only shows when the keyword's capitalization
differs from the title (searching "python" should find "Python Basics"). The
test would need a differently-cased keyword to detect it.

**5. Verdict**

- [ ] Genuine detection — FAIL then PASS
- [x] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_import_returns_count`  (`ai_review/test_ai_generated.py:31`)

**Audited by:** Zaw Ye Yint Htoo

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That `Cart.import_products()` returns the number
of products imported. It imports two products and expects 2.

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_import_returns_count FAILED                          [100%]

=========================================== FAILURES ===========================================
__________________________________ test_import_returns_count ___________________________________

    def test_import_returns_count():
        """Claims to check the bulk-import count."""
        c = Cart(Catalog())
>       assert c.import_products([(1, "A", 5), (2, "B", 6)]) == 2
E       AssertionError: assert 3 == 2
E        +  where 3 = import_products([(1, 'A', 5), (2, 'B', 6)])
E        +    where import_products = <bookstore_app.cart.Cart object at 0x00000152DBD2C6E0>.import_products

ai_review\test_ai_generated.py:34: AssertionError
=================================== short test summary info ====================================
FAILED ai_review/test_ai_generated.py::test_import_returns_count - AssertionError: assert 3 == 2
=============================== 1 failed, 7 deselected in 0.10s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_import_returns_count PASSED                          [100%]

=============================== 1 passed, 7 deselected in 0.02s ================================
```

**4. What that pair proves.** Row 1: FAIL then PASS. The shipped function ends
with `return count + 1`, so importing two products returns 3. Changing it to
`return count` makes the test pass. This is our Bug 3.

**5. Verdict**

- [x] Genuine detection — FAIL then PASS
- [ ] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_register_duplicate_returns_false`  (`ai_review/test_ai_generated.py:37`)

**Audited by:** Zaw Ye Yint Htoo

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That registering an existing username a second
time is refused.

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_register_duplicate_returns_false PASSED              [100%]

=============================== 1 passed, 7 deselected in 0.10s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_register_duplicate_returns_false PASSED              [100%]

=============================== 1 passed, 7 deselected in 0.03s ================================
```

**4. What that pair proves.** Row 2: PASS then PASS. `Users.register()` already
returns `False` for a taken username in the shipped code, so there is no
duplicate-registration bug for this test to find, and it detects none of our
bugs. It is a valid check of correct behaviour (useful as a smoke or sanity
test) but it adds nothing to a bug hunt and gives false confidence if presented
as one.

**5. Verdict**

- [ ] Genuine detection — FAIL then PASS
- [x] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_checkout_empty_returns_none`  (`ai_review/test_ai_generated.py:43`)

**Audited by:** Khin Sandar Htun

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That checking out an empty cart returns `None`,
as the `checkout()` docstring says it should.

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_checkout_empty_returns_none FAILED                   [100%]

=========================================== FAILURES ===========================================
_______________________________ test_checkout_empty_returns_none _______________________________

    def test_checkout_empty_returns_none():
        """Claims to check that checking out an empty cart returns None."""
>       assert Cart(Catalog()).checkout() is None
E       assert [] is None
E        +  where [] = checkout()
E        +    where checkout = <bookstore_app.cart.Cart object at 0x0000020B18DFC6E0>.checkout
E        +      where <bookstore_app.cart.Cart object at 0x0000020B18DFC6E0> = Cart(<bookstore_app.catalog.Catalog object at 0x0000020B18DFC050>)
E        +        where <bookstore_app.catalog.Catalog object at 0x0000020B18DFC050> = Catalog()

ai_review\test_ai_generated.py:45: AssertionError
=================================== short test summary info ====================================
FAILED ai_review/test_ai_generated.py::test_checkout_empty_returns_none - assert [] is None
=============================== 1 failed, 7 deselected in 0.13s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_checkout_empty_returns_none PASSED                   [100%]

=============================== 1 passed, 7 deselected in 0.02s ================================
```

**4. What that pair proves.** Row 1: FAIL then PASS. The shipped `checkout()`
has no empty-cart check, so it returns `[]` (and records an empty order). After
adding `if not self.items: return None` the test passes. The behaviour is
documented in the function's own docstring ("or None if the cart is empty"). This
is our Bug 2.

**5. Verdict**

- [x] Genuine detection — FAIL then PASS
- [ ] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_add_to_cart_returns_true_for_known_product`  (`ai_review/test_ai_generated.py:48`)

**Audited by:** Khin Sandar Htun

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That adding a product that exists in the catalog
to the cart succeeds.

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_add_to_cart_returns_true_for_known_product PASSED    [100%]

=============================== 1 passed, 7 deselected in 0.02s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_add_to_cart_returns_true_for_known_product PASSED    [100%]

=============================== 1 passed, 7 deselected in 0.02s ================================
```

**4. What that pair proves.** Row 2: PASS then PASS. `Cart.add()` behaves
correctly in the shipped code, so there is no add-to-cart bug to find. The test
is also weak as a check: it only asserts the return value is `True` and never
checks that the product actually landed in `cart.items`, so it would not notice
an `add()` that returned `True` without storing anything.

**5. Verdict**

- [ ] Genuine detection — FAIL then PASS
- [x] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_search_is_limited_to_ten_results`  (`ai_review/test_ai_generated.py:55`)

**Audited by:** Zaw Ye Yint Htoo

**Evidence runs:** Hnin Ei Ei Win; Codex assisted with transcription.

**1. What it claims to catch.** That the catalogue search returns at most ten
results. It adds 20 products titled "match" and expects `len(search("match")) <= 10`.

**2. Evidence — against the shipped code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_search_is_limited_to_ten_results FAILED              [100%]

=========================================== FAILURES ===========================================
____________________________ test_search_is_limited_to_ten_results _____________________________

    def test_search_is_limited_to_ten_results():
        """Claims the catalogue search returns at most ten results."""
        cat = Catalog()
        for i in range(20):
            cat.add_product(i, "match", 1)
>       assert len(cat.search("match")) <= 10
E       AssertionError: assert 20 <= 10
E        +  where 20 = len([0, 1, 2, 3, 4, 5, ...])
E        +    where [0, 1, 2, 3, 4, 5, ...] = search('match')
E        +      where search = <bookstore_app.catalog.Catalog object at 0x000001E6BFCDC050>.search

ai_review\test_ai_generated.py:60: AssertionError
=================================== short test summary info ====================================
FAILED ai_review/test_ai_generated.py::test_search_is_limited_to_ten_results - AssertionError: assert 20 <= 10
=============================== 1 failed, 7 deselected in 0.10s ================================
```

**3. Evidence — against your fixed code**

```text
===================================== test session starts ======================================
platform win32 -- Python 3.13.7, pytest-9.1.1, pluggy-1.6.0 -- D:\monday vu\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: D:\monday vu\st211-midterm-Twizz
configfile: pytest.ini
collected 8 items / 7 deselected / 1 selected

ai_review/test_ai_generated.py::test_search_is_limited_to_ten_results FAILED              [100%]

=========================================== FAILURES ===========================================
____________________________ test_search_is_limited_to_ten_results _____________________________

    def test_search_is_limited_to_ten_results():
        """Claims the catalogue search returns at most ten results."""
        cat = Catalog()
        for i in range(20):
            cat.add_product(i, "match", 1)
>       assert len(cat.search("match")) <= 10
E       AssertionError: assert 20 <= 10
E        +  where 20 = len([0, 1, 2, 3, 4, 5, ...])
E        +    where [0, 1, 2, 3, 4, 5, ...] = search('match')
E        +      where search = <bookstore_app.catalog.Catalog object at 0x000001E92969C050>.search

ai_review\test_ai_generated.py:60: AssertionError
=================================== short test summary info ====================================
FAILED ai_review/test_ai_generated.py::test_search_is_limited_to_ten_results - AssertionError: assert 20 <= 10
=============================== 1 failed, 7 deselected in 0.10s ================================
```

**4. What that pair proves.** Row 4: FAIL then FAIL. Search returns all 20
matches both before and after our fixes, so none of the real bug fixes changes
its result. The requirement does not exist: `Catalog.search()`'s docstring says
"Return a list of product_ids whose title contains the keyword", with no cap,
and nothing else in `catalog.py` or the assignment handout mentions a
ten-result limit. The AI invented a requirement and reported the application
as defective for not meeting it.

**5. Verdict**

- [ ] Genuine detection — FAIL then PASS
- [ ] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [x] Invented requirement — FAIL then FAIL

---

## Part 3 — Coverage against your own bug hunt

| Bug (your description) | We found it | The supplied set catches it | Which test, and how you established that |
|---|---|---|---|
| Bug 1: Cart.total() skips the last item. | Yes — Arnt Htoo Lwin | Yes | Test 1, `test_cart_total_sums_items`: FAIL then PASS. Two products priced at 10 and 20 returned 10 instead of 30 before the fix. |
| Bug 2: Empty checkout returns [] and records an empty order. | Yes — Arnt Htoo Lwin | Yes, for the return value | Test 6, `test_checkout_empty_returns_none`: FAIL then PASS. It does not check order history. |
| Bug 3: Bulk import returns count + 1. | Yes — Arnt Htoo Lwin | Yes | Test 4, `test_import_returns_count`: FAIL then PASS. Two imported products returned 3 before the fix. |
| Bug 4: Empty search returns every product. | Recorded by Arnt Htoo Lwin | No | Neither supplied search test uses an empty query. Test 3 passes on both versions; Test 8 fails on both for an unsupported limit. |
| Bug 5: Search is case-sensitive. | Recorded by Arnt Htoo Lwin | No | Test 3 uses identical capitalization and passes on both versions. Test 8 also uses matching capitalization. |
| Bug 6: Login strips special characters from passwords. | Yes — Arnt Htoo Lwin | No | Test 2 passes on both versions and uses no special characters. Test 5 only checks duplicate registration. |
| Additional real bugs found by the supplied set | None identified | None | All three genuine detections map to existing Bugs 1–3. Test 8's result limit is an invented requirement. |

The catalog rows preserve the group's recorded findings. This audit does not
independently establish that empty queries must return no results or that search
must be case-insensitive; those expectations still need support from the
requirements when assessing the group's fixes.

---

## Part 4 — Verdict (4 marks, 400 words maximum)

**1. Most common failure mode.** "Detects nothing" (PASS then PASS): 4 of the 8
tests (#2, #3, #5, #7). Three tests were genuine detections (#1, #4, #6), one was
an invented requirement (#8), and none locked in a bug.

**2. Why a passing test on buggy code is more dangerous than a crashing one.** A
failing test is red, so someone investigates it. A passing test is green, so
nobody looks at it, and it reads as proof the feature works. In our audit,
`test_login_rejects_wrong_password` is green on the shipped code even though that
code rejects correct passwords containing symbols and accepts `abc123!!!` for a
user registered with `abc123`. A team seeing the green test would believe login
was covered and ship the bug.

**3. Did the supplied set catch anything we missed?** No. Its three genuine
tests correspond to our Bugs 1, 2 and 3. It missed the reported catalog issues (Bugs 4 and 5) and login defect (Bug 6), even
though it had tests aimed at `search` and `login`; those tests simply never used
the input (a different-case keyword, a password with a symbol) that triggers the
bug.

**4. What we will check before trusting a generated test.** Things we actually
did here: (a) ran each test against both the shipped and the fixed code, because
one run cannot separate "found a bug" from "invented a requirement" (test #8
fails both times); (b) read the function's docstring to see whether the
requirement exists at all (search has no ten-result cap); (c) checked whether the
test's inputs can reach the buggy branch (test #2's passwords never contain a
symbol); and (d) checked what the test asserts, not just whether it is green
(test #7 only checks the return value, not that the item was stored).
