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

@pytest.mark.regression
def test_cart_total_includes_last_item():
    """Author: <name>. Regression: Cart.total() skips the last item in the cart
    (loop runs to len-1). Cart with items priced 10 and 20 returns 10; correct
    total is 30."""
    cat = Catalog(); cat.add_product(1, "A", 10); cat.add_product(2, "B", 20)
    cart = Cart(cat); cart.add(1); cart.add(2)
    assert cart.total() == 30


@pytest.mark.regression
def test_import_products_returns_exact_count():
    """Author: <name>. Regression: Cart.import_products() returns count + 1.
    Importing 2 products returns 3; correct return value is 2."""
    cart = Cart(Catalog())
    assert cart.import_products([(1, "A", 5), (2, "B", 6)]) == 2


@pytest.mark.regression
def test_checkout_empty_cart_returns_none_and_records_no_order():
    """Author: <name>. Regression: Cart.checkout() on an empty cart returns []
    and appends an empty order. Docstring says it must return None; no order
    should be recorded."""
    cart = Cart(Catalog())
    assert cart.checkout() is None
    assert cart.history() == []


@pytest.mark.regression
def test_login_does_not_strip_characters_from_password():
    """Author: <name>. Regression: Users.login() strips non-alphanumeric
    characters from the typed password. 'abc123!!!' logs in as 'abc123', and a
    user whose real password contains symbols can never log in. Password must
    be compared exactly."""
    u = Users(); u.register("alice", "abc123")
    assert u.login("alice", "abc123!!!") is False
    u.register("bob", "p@ss w0rd!")
    assert u.login("bob", "p@ss w0rd!") is True


# ---- PROVISIONAL (judgement calls: confirm with group before committing) ----

@pytest.mark.regression
def test_search_is_case_insensitive():
    """Author: <name>. Regression (suspected): Catalog.search() is
    case-sensitive; 'python' returns [] for title 'Python Testing'. A
    bookstore search should match regardless of case."""
    cat = Catalog(); cat.add_product(1, "Python Testing", 30)
    assert cat.search("python") == [1]


@pytest.mark.regression
def test_history_returns_a_copy():
    """Author: <name>. Regression (suspected): Cart.history() returns the
    internal list, so callers can erase real order history by mutating it."""
    cat = Catalog(); cat.add_product(1, "A", 10)
    cart = Cart(cat); cart.add(1); cart.checkout()
    cart.history().clear()
    assert len(cart.history()) == 1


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
