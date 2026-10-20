# REPORT.md

Group: <name>   Members: <names>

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

## Part F -- Team reflection

1. **Why is running only regression tests before every commit inefficient?**
   Regression tests only look for old bugs we already know about. They do not check if the new stuff we just wrote works, or if the basic features still work. The pile of regression tests also keeps getting bigger, so running all of them every time wastes time. A quick smoke test gives an answer much faster.

2. **Why do smoke tests usually run first in a CI/CD pipeline?**
   They are really fast and check the most important things. If the basics are broken, there is no point running the long tests, so the pipeline stops right away. This saves time and tells the team about the problem quickly.

3. **What risks arise if slow tests are never run?**
   Problems with big amounts of data stay hidden. Our app might work fine with 5 books and then crash or get super slow with 100,000 books. We would only find out when real customers have the problem, which is much worse.

4. **Can one test belong to two categories? Give an example.**
   Yes. Our `test_large_order_processing` is both regression and slow. It guards bugs we fixed (regression) and it takes several seconds because it works with 100,000 books (slow). The markers describe different things about a test, so they are not separate boxes.

5. **Bug-finders and bug-fixers are often different people. What does that change about a bug report?**
   The fixer was not there when the bug was found, so the report must explain everything by itself. It needs the exact steps, the exact input, what really happened (with the real number) and what should have happened. For example: "total() gave 10 for items costing 10 and 20, it should give 30." Then the fixer does not need to ask any questions.

## Bonus -- One test with two markers

The test is `test_large_order_processing` in `tests/test_bookstore.py`. It has both `@pytest.mark.regression` and `@pytest.mark.slow`.

- **Why it is a regression test:** It checks things that were broken before and got fixed. The cart total used to forget the last book, and the import count used to be one too big. It fails on the original buggy app and passes after the fixes. So if those bugs ever come back, this test catches them.
- **Why it is slow:** It adds 100,000 books to the store, puts every one in the cart, adds them up and checks out. That is a LOT of work in loops, so it takes several seconds, way longer than a smoke test.
- **Where it goes in CI/CD:** Not on every push, because it is too slow. It goes in the nightly run (or before a release), where the full suite runs. The quick smoke tests run on every push instead.
- **The big idea:** Markers describe different things about a test. Regression says WHY the test exists (to guard a fixed bug) and slow says HOW it behaves (it takes a long time). One test can be both, so the markers are not separate boxes.
