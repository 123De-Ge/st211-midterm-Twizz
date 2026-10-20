import pytest
from bookstore_app import Users, Catalog, Cart

@pytest.mark.smoke
def test_example_register():
    """Author: <example>. Smoke: a new user can register."""
    assert Users().register("newuser", "password123") is True


# ---- YOUR SMOKE TESTS (at least 5) ----

# ---- YOUR REGRESSION TESTS (the bug hunt) ----
def make_cart():
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    catalog.add_product("B2", "Learn Testing", 150)
    return Cart(catalog)

@pytest.mark.regression
def test_cart_total_includes_last_item():
    cart = make_cart()
    cart.add("B1")
    cart.add("B2")
    assert cart.total() == 250

@pytest.mark.regression
def test_catalog_search_empty_keyword_returns_no_results():
    """Regression: an empty keyword should return no results."""
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    catalog.add_product("B2", "Clean Code", 150)

    assert catalog.search("") == []

@pytest.mark.regression
def test_checkout_empty_cart_returns_none():
    cart = make_cart()
    assert cart.checkout() is None
    assert cart.history() == []


@pytest.mark.regression
def test_import_products_returns_correct_count():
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
    cart = make_cart()
    assert cart.import_products([]) == 0


@pytest.mark.regression
def test_catalog_search_case_insensitive():
    """Regression: search ignores capitalization, if required."""
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    assert catalog.search("python") == ["B1"]


@pytest.mark.regression
def test_login_accepts_password_with_special_characters():
    users = Users()
    users.register("alice", "book@123")

    assert users.login("alice", "book@123") is True

# ---- YOUR SLOW TESTS (at least 2) ----
