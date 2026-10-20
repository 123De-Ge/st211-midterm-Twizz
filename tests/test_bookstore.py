
import pytest
from bookstore_app import Users, Catalog, Cart


# ---- SMOKE TESTS ----

@pytest.mark.smoke
def test_register_new_user():
    """Author: Hnin Ei Ei Win. Smoke test for user registration."""
    users = Users()

    result = users.register("newstudent", "password123")

    assert result is True


@pytest.mark.smoke
def test_login_user():
    """Author: Hnin Ei Ei Win. Smoke test for user login."""
    users = Users()

    users.register("student01", "Book12345")

    assert users.login("student01", "Book12345") is True
    assert users.login("student01", "Wrong12345") is False


@pytest.mark.smoke
def test_add_product():
    """Author: Hnin Ei Ei Win. Smoke test for adding a product."""
    catalog = Catalog()

    catalog.add_product("B001", "Python for Beginners", 299.00)

    assert "B001" in catalog.products
    assert catalog.products["B001"]["title"] == "Python for Beginners"
    assert catalog.products["B001"]["price"] == 299.00


@pytest.mark.smoke
def test_add_to_cart():
    """Author: Hnin Ei Ei Win. Smoke test for adding a product to the cart."""
    catalog = Catalog()
    catalog.add_product("B002", "Learning Python", 350.00)

    cart = Cart(catalog)

    result = cart.add("B002")

    assert result is True
    assert "B002" in cart.items
    assert len(cart.items) == 1


@pytest.mark.smoke
def test_checkout_non_empty_cart():
    """Author: Hnin Ei Ei Win. Smoke test for checkout."""
    catalog = Catalog()
    catalog.add_product("B003", "Software Testing", 450.00)

    cart = Cart(catalog)
    cart.add("B003")

    result = cart.checkout()

    assert result == ["B003"]
    assert cart.items == []
    assert cart.history() == [["B003"]]


# ---- SLOW TESTS ----

@pytest.mark.slow
def test_bulk_import_products():
    """Author: Hnin Ei Ei Win. Slow test for large product import and search."""
    catalog = Catalog()
    cart = Cart(catalog)

    # Slow because it imports 20,000 products and performs
    # 1,500 searches across the large catalogue.
    products = [
        (f"B{i:05d}", f"Book {i}", float(i + 1))
        for i in range(20000)
    ]

    cart.import_products(products)

    assert len(catalog.products) == 20000
    assert "B00000" in catalog.products
    assert "B19999" in catalog.products
    assert catalog.products["B19999"]["title"] == "Book 19999"

    for _ in range(1500):
        results = catalog.search("Book 19999")
        assert results == ["B19999"]


@pytest.mark.slow
def test_many_cart_operations():
    """Author: Hnin Ei Ei Win. Slow test for many cart operations."""
    catalog = Catalog()
    cart = Cart(catalog)

    # Slow because it adds 25,000 products and removes
    # 12,500 products using repeated cart operations.
    for i in range(25000):
        product_id = f"C{i:05d}"
        catalog.add_product(product_id, f"Book {i}", 100.00)
        assert cart.add(product_id) is True

    assert len(cart.items) == 25000

    for i in range(0, 25000, 2):
        product_id = f"C{i:05d}"
        assert cart.remove(product_id) is True

    assert len(cart.items) == 12500

    assert "C00000" not in cart.items
    assert "C00002" not in cart.items
    assert "C00001" in cart.items
    assert "C24999" in cart.items


# ---- BONUS: ONE TEST, TWO MARKERS ----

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
