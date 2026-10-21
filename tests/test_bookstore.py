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
    """Author: Hnin Ei Ei Win. Smoke test for correct and incorrect passwords."""


    users = Users()
    assert users.register("reader", "bookpass123") is True
    assert users.login("reader", "bookpass123") is True
    assert users.login("reader", "wrongpass123") is False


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

# ---- YOUR REGRESSION TESTS (the bug hunt) ----
def make_cart():
    """Author: Arnt Htoo Lwin, this is a helper function, call make_cart(), it creates a new catalog, adds two books, and returns a cart connected to that catalog. Make less repeated code and easy to maintenance"""
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    catalog.add_product("B2", "Learn Testing", 150)
    return Cart(catalog)

@pytest.mark.regression
def test_cart_total_includes_last_item():
    """Author: Arnt Htoo Lwin, Add products B1 priced at 100 and B2 priced at 150 to the cart, then called cart.total()."""
    cart = make_cart()
    cart.add("B1")
    cart.add("B2")
    assert cart.total() == 250

@pytest.mark.regression
def test_checkout_empty_cart_returns_none():
    """Author: Arnt Htoo Lwin, Created a cart without adding any products and called checkout()."""
    cart = make_cart()
    assert cart.checkout() is None
    assert cart.history() == []


@pytest.mark.regression
def test_import_products_returns_correct_count():
    """Author: Arnt Htoo Lwin, imported two products and checked the returned count"""
    cart = make_cart()
    products = [
        ("B3", "Clean Code", 200),
        ("B4", "Testing 101", 120),
    ]

    count = cart.import_products(products)

    assert count == 2
    assert "B3" in cart.catalog.products
    assert "B4" in cart.catalog.products

@pytest.mark.regression
def test_import_empty_list_returns_zero():
    """Author: Arnt Htoo Lwin, put the cart count to return 0, if no product is added."""
    cart = make_cart()
    assert cart.import_products([]) == 0

@pytest.mark.regression
def test_catalog_search_empty_keyword_returns_no_results():
    """Author: Arnt Htoo Lwin, Regression: an empty keyword should return no results."""
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    catalog.add_product("B2", "Clean Code", 150)

    assert catalog.search("") == []
    
@pytest.mark.regression
def test_catalog_search_case_insensitive():
    """Author: Arnt Htoo Lwin, Regression: search ignores capitalization, if required."""
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    assert catalog.search("python") == ["B1"]


@pytest.mark.regression
def test_login_accepts_password_with_special_characters():
    """Author: Arnt Htoo Lwin, Registered user "alice" with password "book@123", then attempted to log in using the same password."""
    users = Users()
    users.register("alice", "book@123")

    assert users.login("alice", "book@123") is True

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
    """Author: Zaw Ye Yint Htoo. Revised by: Hnin Ei Ei Win.
    Regression: check that import count and cart total are correct.
    Slow: process 20,000 products and run 1,500 searches.
    """
    catalog = Catalog()
    cart = Cart(catalog)
    n = 20000

    # Slow because the test imports 20,000 products
    # and searches through the large catalogue 1,500 times.
    products = [
        (f"P{i:05d}", f"Book {i}", 2.00)
        for i in range(n)
    ]

    imported_count = cart.import_products(products)

    assert len(catalog.products) == n

    for _ in range(1500):
        results = catalog.search("Book 19999")
        assert results == ["P19999"]

    # Add all products to the cart.
    for product_id, title, price in products:
        assert cart.add(product_id) is True

    assert len(cart.items) == n

    # Regression: previously identified cart bugs.
    assert imported_count == n
    assert cart.total() == n * 2.00

    # Check that checkout completes the large order.
    order = cart.checkout()

    assert order == [pid for pid, _, _ in products]
    assert cart.items == []
    assert cart.history() == [order]
