"""Your test suite. Write smoke, regression, and slow tests here.

Every test MUST carry exactly one marker (@pytest.mark.smoke / regression /
slow) and name its author in the docstring, e.g.:

    @pytest.mark.smoke
    def test_login_works():
        '''Author: <name>. Smoke test for login.'''

Run:  pytest            (all)     pytest -m smoke     pytest -m regression
"""
import pytest
from bookstore_app import Users, Catalog, Cart


@pytest.mark.smoke
def test_example_register():
    """Author: <example>. Smoke: a new user can register."""
    assert Users().register("newuser", "password123") is True


# ---- YOUR SMOKE TESTS (at least 5) ----

# ---- YOUR REGRESSION TESTS (the bug hunt) ----

# ---- BONUS: one test, two markers ----

@pytest.mark.regression
@pytest.mark.slow
def test_large_order_processing():
    """Author: <name>. Regression + slow. Slow: imports 100,000 products, adds
    every one to the cart and checks out, so it does a lot of work in loops.
    Regression: it re-checks bugs that were fixed. Cart.total() used to skip the
    last item, import_products() used to return count + 1, and checkout used to
    mishandle the order. Correct: import returns 100000, total is the sum of all
    prices, and the order holds all 100000 items."""
    n = 100_000
    cart = Cart(Catalog())
    assert cart.import_products([(i, f"Book {i}", 2) for i in range(n)]) == n
    for i in range(n):
        cart.add(i)
    assert cart.total() == 2 * n
    order = cart.checkout()
    assert len(order) == n
    assert cart.items == []

# ---- YOUR SLOW TESTS (at least 2) ----

