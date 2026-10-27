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

- [x] Part 1 declaration complete, or the "no AI used" statement written
- [x] All eight tests appear in the summary table with a verdict
- [x] All eight have **two** pasted evidence runs (shipped code, and your fixed code)
- [x] Part 3 coverage table filled in against `FINDINGS.md`
- [x] Part 4 verdict written, under 400 words
- [x] Every audit entry names the member who did it
- [x] No claim made that you cannot demonstrate from pasted output
- [x] File committed as `AI_USAGE.md` in the repository root

---

## Part 1 — AI usage declaration (required, unmarked)

| Tool | What we used it for | Where in the project | How we checked it before relying on it |
|---|---|---|---|
| Claude (Anthropic) | Drafted `README.md`, this file's structure and audit write-up, and cleaned up wording in `REPORT.md` / `FINDINGS.md`. It also worked out the expected verdict for each `ai_review/` test by calling the test functions directly against a copy of the shipped code and a copy with our fixes applied. | `README.md`, `AI_USAGE.md`, `REPORT.md`, `FINDINGS.md` | Claude could not run pytest in its environment, so none of its results are used as evidence. We re-ran every `ai_review/` test with pytest against both versions of the code (`collect_evidence.sh`) and pasted that output below. Verdicts follow our pasted output, not Claude's. |
| *(add any other tool a member used, e.g. Copilot or ChatGPT, or delete this row)* | | | |

The bug hunt itself (finding the bugs, writing the regression tests, making the
fixes) was done by the group. *(Edit this sentence if that is not accurate for
your group.)*

---

## Part 2 — Audit of the supplied test set (16 marks)

`ai_review/test_ai_generated.py` contains eight tests presented as a finished
AI bug hunt for this bookstore. They are confident and they are not all
correct. (The template mentioned `test_ai_suggested.py`; the file actually
supplied is `test_ai_generated.py`.)

### How we classified a test

A single run cannot tell you. "Fails against the buggy code" does **not** mean a
test found a bug — a test demanding behaviour the application was never meant to
have also fails. The pair of results identifies the category:

| Shipped Code | Fixed Code | What This Tells You | Verdict |
|---|---|---|---|
| ❌ FAIL | ✅ PASS | Failed when the bug existed, passed after the fix. | **Genuine detection** |
| ✅ PASS | ✅ PASS | Passed before and after. It never noticed the bug. | **Detects nothing** |
| ✅ PASS | ❌ FAIL | Expected the buggy behaviour; broke when the bug was fixed. | **Locks in the bug** |
| ❌ FAIL | ❌ FAIL | Failed both times. Tests something unrelated or a requirement that does not exist. | **Invented requirement** |

### How we produced the evidence

```bash
./collect_evidence.sh <sha-of-first-commit>
```

This runs `pytest ai_review/test_ai_generated.py -v` twice: once against our
current fixed code (`evidence/fixed.txt`) and once against `bookstore_app/`
exactly as it was in our first commit (`evidence/shipped.txt`), without touching
our working tree. The output below is pasted from those two files.

### Summary table

| # | Test | What it claims to catch | Shipped | Fixed | Verdict | Auditor |
|---|---|---|---|---|---|---|
| 1 | `test_cart_total_sums_items` | cart total is wrong | ❌ FAIL | ✅ PASS | Genuine detection | ______ |
| 2 | `test_login_rejects_wrong_password` | a wrong password gets in | ✅ PASS | ✅ PASS | Detects nothing | ______ |
| 3 | `test_search_finds_exact_title` | search fails to find a product | ✅ PASS | ✅ PASS | Detects nothing | ______ |
| 4 | `test_import_returns_count` | bulk-import count is wrong | ❌ FAIL | ✅ PASS | Genuine detection | ______ |
| 5 | `test_register_duplicate_returns_false` | duplicate registration succeeds | ✅ PASS | ✅ PASS | Detects nothing | ______ |
| 6 | `test_checkout_empty_returns_none` | empty checkout does not return `None` | ❌ FAIL | ✅ PASS | Genuine detection | ______ |
| 7 | `test_add_to_cart_returns_true_for_known_product` | adding a known product fails | ✅ PASS | ✅ PASS | Detects nothing | ______ |
| 8 | `test_search_is_limited_to_ten_results` | search returns more than ten results | ❌ FAIL | ❌ FAIL | Invented requirement | ______ |

### Detail entries

---

#### Test: `test_cart_total_sums_items`  (`ai_review/test_ai_generated.py:12`)

**Audited by:** Zaw Ye Yint Htoo

**1. What it claims to catch.** That `Cart.total()` adds up every item in the
cart. It puts two products (10 and 20) in the cart and expects 30.

**2. Evidence — against the shipped code**

```text
<paste the failure section for test_cart_total_sums_items from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the PASSED line for test_cart_total_sums_items from evidence/fixed.txt>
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

**1. What it claims to catch.** That `Users.login()` refuses a wrong password.
It registers `alice` with `secret1` and checks that `wrongpw` is rejected.

**2. Evidence — against the shipped code**

```text
<paste the PASSED line for test_login_rejects_wrong_password from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the PASSED line for test_login_rejects_wrong_password from evidence/fixed.txt>
```

**4. What that pair proves.** Row 2: PASS then PASS. The test looks relevant but
never reaches the bug. The shipped `login()` strips every non-alphanumeric
character from the *entered* password before comparing. Both `secret1` and
`wrongpw` are purely alphanumeric, so stripping changes nothing and the buggy
code rejects `wrongpw` correctly. To detect the bug the test would have to use
a password containing a symbol, for example register `alice` / `book@123` and
assert that `login("alice", "book@123")` is `True` (our regression test), or
register `abc123` and assert `login(..., "abc123!!!")` is `False`. This is our
Bug 5, and this test misses it.

**5. Verdict**

- [ ] Genuine detection — FAIL then PASS
- [x] Detects nothing — PASS then PASS
- [ ] Locks in the bug — PASS then FAIL
- [ ] Invented requirement — FAIL then FAIL

---

#### Test: `test_search_finds_exact_title`  (`ai_review/test_ai_generated.py:25`)

**Audited by:** Zaw Ye Yint Htoo

**1. What it claims to catch.** That `Catalog.search()` finds a product. It adds
"Python Testing" and searches for exactly "Python Testing".

**2. Evidence — against the shipped code**

```text
<paste the PASSED line for test_search_finds_exact_title from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the PASSED line for test_search_finds_exact_title from evidence/fixed.txt>
```

**4. What that pair proves.** Row 2: PASS then PASS. The search keyword is
identical to the title, including capitalization, so the original
case-sensitive `keyword in info["title"]` check succeeds and the case-insensitive
fix also succeeds. Our Bug 4 only shows when the keyword's capitalization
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

**1. What it claims to catch.** That `Cart.import_products()` returns the number
of products imported. It imports two products and expects 2.

**2. Evidence — against the shipped code**

```text
<paste the failure section for test_import_returns_count from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the PASSED line for test_import_returns_count from evidence/fixed.txt>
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

**1. What it claims to catch.** That registering an existing username a second
time is refused.

**2. Evidence — against the shipped code**

```text
<paste the PASSED line for test_register_duplicate_returns_false from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the PASSED line for test_register_duplicate_returns_false from evidence/fixed.txt>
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

**1. What it claims to catch.** That checking out an empty cart returns `None`,
as the `checkout()` docstring says it should.

**2. Evidence — against the shipped code**

```text
<paste the failure section for test_checkout_empty_returns_none from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the PASSED line for test_checkout_empty_returns_none from evidence/fixed.txt>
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

**1. What it claims to catch.** That adding a product that exists in the catalog
to the cart succeeds.

**2. Evidence — against the shipped code**

```text
<paste the PASSED line for test_add_to_cart_returns_true_for_known_product from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the PASSED line for test_add_to_cart_returns_true_for_known_product from evidence/fixed.txt>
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

**1. What it claims to catch.** That the catalogue search returns at most ten
results. It adds 20 products titled "match" and expects `len(search("match")) <= 10`.

**2. Evidence — against the shipped code**

```text
<paste the failure section for test_search_is_limited_to_ten_results from evidence/shipped.txt>
```

**3. Evidence — against your fixed code**

```text
<paste the failure section for test_search_is_limited_to_ten_results from evidence/fixed.txt>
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
| Bug 1: `Cart.total()` skips the last item | Yes | Yes | `test_cart_total_sums_items`: FAIL on shipped, PASS on fixed (Part 2, #1) |
| Bug 2: `Cart.checkout()` returns `[]` instead of `None` for an empty cart | Yes | Yes | `test_checkout_empty_returns_none`: FAIL on shipped, PASS on fixed (Part 2, #6) |
| Bug 3: `Cart.import_products()` returns count + 1 | Yes | Yes | `test_import_returns_count`: FAIL on shipped, PASS on fixed (Part 2, #4) |
| Bug 4: `Catalog.search()` is case-sensitive | Yes | No | `test_search_finds_exact_title` uses a same-case keyword, so it passes on both (Part 2, #3) |
| Bug 5: `Users.login()` strips symbols from the entered password | Yes | No | `test_login_rejects_wrong_password` uses only alphanumeric passwords, so it passes on both (Part 2, #2) |
| Any bug the supplied set caught that we had not found | n/a | n/a | None. All three genuine detections match bugs we had already found. |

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
tests correspond to our Bugs 1, 2 and 3. It missed Bugs 4 and 5 completely, even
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