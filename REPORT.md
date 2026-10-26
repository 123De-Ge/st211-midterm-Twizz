# ST211 Midterm Project Report

**Project:** Testing an Online Bookstore with Pytest

**Group Name:** Twizz

**Group Members:**
1. Arnt Htoo Lwin_6705142035
2. Zaw Ye Yint Htoo_6705142041
3. Khin Sandar Htun_6705142033
4. Hnin Ei Ei Win_6705142036
5. Saw James Htun Hla Baw_6705142031

---

## Part A -- Test types

### Smoke testing
- **What it is:** It is a super quick check to see if the most important stuff works at all. If this fails, the app is so broken that there is no point checking the small stuff.
- **When it runs:** Every time someone pushes code or the app is put online. It is first, and it is really fast, only a couple of seconds.
- **Bookstore examples:**
  1. Can a new person sign up (register)?
  2. Can someone put a book in their cart and check out?

### Regression testing
- **What it is:** When we find a bug, we write a test just for that bug. The test fails while the bug is there and passes when we fix it. We keep it forever so the bug can't sneak back in.
- **When it runs:** Every time we change the code, and before we mix our code with everyone else's.
- **Bookstore examples:**
  1. The cart total used to forget the last book. The test checks the total counts every book.
  2. Login used to throw away symbols in the password, so "abc123!!!" got in as "abc123". The test checks that the wrong password is rejected.

### Slow testing
- **What it is:** A test that takes a long time because it uses lots and lots of data or does something again and again. It is too slow to run every single time.
- **When it runs:** Not very often. For example at night while everybody is asleep, or before a big release.
- **Bookstore examples:**
  1. Adding 50,000 books to the store at once.
  2. Adding things to a cart and checking out thousands of times in a loop.

## Part B -- Scenario classification

| # | Scenario | Category | Why |
|---|---|---|---|
| 1 | Password-reset email arrives within one minute | **Slow** | We have to wait for an email service, and it can take up to a whole minute. That is too long to wait on every push, so we run it sometimes, like at night. |
| 2 | A fixed shipping-cost bug has not come back | **Regression** | The bug was already found and fixed. This test is just a guard that yells if the same bug comes back again. |
| 3 | Nightly job makes a sales report from ten years of orders | **Slow** | Ten years of orders is a gigantic pile of data, so it takes a long time. It already runs at night, so it fits slow tests. |
| 4 | Payment page loads after every deployment | **Smoke** | It is a quick check that something super important works. If people can't even open the payment page, nothing else matters. |
| 5 | A refund done twice does not pay the customer twice | **Regression** | A real customer found this problem last quarter, so it is a known bug. The test makes sure it stays fixed. |
| 6 | Recommendation engine still answers with one million books | **Slow** (maybe also regression) | One million books is a huge amount, so it takes a long time. If it had broken before, it would also be a regression test, because one test can be in two groups. |

## Bonus -- One test with two markers

The test is `test_large_order_processing` in `tests/test_bookstore.py`. It has both `@pytest.mark.regression` and `@pytest.mark.slow`.

- **Why it is a regression test:** It checks things that were broken before and got fixed. The cart total used to forget the last book, and the import count used to be one too big. It fails on the original buggy app and passes after the fixes. So if those bugs ever come back, this test catches them.
- **Why it is slow:** This test imports 20,000 products, performs 1,500 catalogue searches, and adds 20,000 products to the shopping cart before checking out. These operations take more time than normal smoke tests. In our testing, the bonus test took approximately 5.20 seconds.
- **Where it goes in CI/CD:** Not on every push, because it is too slow. It goes in the nightly run (or before a release), where the full suite runs. The quick smoke tests run on every push instead.
- **The big idea:** Markers describe different things about a test. Regression says WHY the test exists (to guard a fixed bug) and slow says HOW it behaves (it takes a long time). One test can be both, so the markers are not separate boxes.

## Part F: Team reflection

**1. Why is running only regression tests before every commit inefficient?**
Regression suites grow with every fixed bug, so they get slower over time.
Running them before every commit makes developers wait, and they start
skipping them. They also only check bugs we already know about and say nothing
about whether basic features like login or checkout still work. A small, fast
smoke suite before each commit gives quicker feedback, and the larger
regression suite can run on merge or nightly.

**2. Why do smoke tests usually run first in a CI/CD pipeline?**
They are fast and cover the most critical paths. If registration, login or
checkout is completely broken, nothing else is worth running, so a failed smoke
stage stops the pipeline early. That saves compute time and gives the developer
the quickest possible signal.

**3. What risks arise if slow tests are never run?**
Problems that only appear with large data or many operations go unnoticed, for
example slow bulk imports, performance degradation, memory growth or timeouts.
These reach production, where they are expensive to fix. Slow tests also rot if
nobody runs them: they stop matching the code and fail for the wrong reasons
once someone finally does.

**4. Can one test belong to two categories?**
Yes. Markers describe characteristics of a test, not exclusive boxes. In this
project, test_large_order_processing is both regression (it guards the import
count bug) and slow (it imports 20,000 products and runs 1,500 searches). In the
pipeline it belongs in the nightly full run, not on every push.

**5. How does separating bug-finders from bug-fixers change bug reports?**
The fixer cannot rely on shared memory or context, so the report must be
self-contained and reproducible. It needs the exact function, the exact input,
the actual output pasted verbatim, the expected output and why that is correct,
and steps to reproduce. Vague reports like "cart is wrong" cost the fixer time
guessing. A good report includes a failing test the fixer can run, which also
proves the fix worked.