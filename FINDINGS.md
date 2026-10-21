# Bug-Hunt Findings Log

## Group: Twizz
## Members: 
- **Saw James Htun Hla Baw(6705142031)**
- **Zaw Ye Yint Htoo(6705142041)**
- **Khin Sandar Tun(6705142033)**
- **Hnin Ei Ei Win(6705142036)**
- **Arnt Htoo Lwin(6705142035)**

---

## Bug 1

- **Module / function:** cart.py / Cart.total()
- **What we suspected and why:** We suspected that the total calculation was skipping the last item because the loop used range(len(self.items) - 1).
- **What we did:** Added products B1 priced at 100 and B2 priced at 150 to the cart, then called cart.total().
```python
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
```
- **What we observed (the wrong result):**
```
E       assert 100 == 250
E        +  where 100 = total()
E        +    where total = <bookstore_app.cart.Cart object at 0x766ed71e7380>.total
```
- **What we expected instead:** The total should be 250 because both items must be included in the cart total.
- **The fix we made:** Changed the loop to range(len(self.items)) so it processes every item.
- **Author of this finding:** Arnt Htoo Lwin

---

## Bug 2

- **Module / function:** cart.py / Cart.checkout()
- **What we suspected and why:** We suspected that checkout did not handle an empty cart correctly. The function's docstring states that it should return None if the cart is empty.
- **What we did:** We created a cart without adding any products and called checkout().
```python
@pytest.mark.regression
def test_checkout_empty_cart_returns_none():
    cart = make_cart()
    assert cart.checkout() is None
    assert cart.history() == []
```
- **What we observed (the wrong result):**
```
E       assert [] is None
E        +  where [] = checkout()
E        +    where checkout = <bookstore_app.cart.Cart object at 0x766ed71e7d10>.checkout
```
- **What we expected instead:** The method should return None and should not record an empty order because the cart contains no products.
- **The fix we made:** Added an early check to return None when self.items is empty, before creating or recording an order.
- **Author of this finding:** Arnt Htoo Lwin

---

## Bug 3

- **Module / function:** cart.py / Cart.import_products()
- **What we suspected and why:** We suspected that the function returned an incorrect import count because its final statement was return count + 1.
- **What we did:** We imported two products and checked the returned count. We also put the cart count to return 0, if no product is added.
```python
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

```
- **What we observed (the wrong result):**
```
E       assert 3 == 2
```
- **What we expected instead:** The method should return 2 because exactly two products were imported successfully.
- **The fix we made:** changed return count + 1 to return count.
- **Author of this finding:** Arnt Htoo Lwin

---

## Bug 4

- **Module / function:** catalog.py / Catalog.search()
- **What we suspected and why:** We suspected that searching with an empty keyword might return every product because an empty string is considered a substring of every title. This could be unexpected if the catalog is supposed to reject empty searches.
- **What we did:** We added two products and searched using an empty string.
```python
@pytest.mark.regression
def test_catalog_search_empty_keyword_returns_no_results():
    """Regression: an empty keyword should return no results."""
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    catalog.add_product("B2", "Clean Code", 150)

    assert catalog.search("") == []
```
- **What we observed (the wrong result):**
```
E       AssertionError: assert ['B1', 'B2'] == []
E 
E         Left contains 2 more items, first extra item: 'B1'
E 
E         Full diff:
E         - []
E         + [
E         +     'B1',
E         +     'B2',
E         + ]
```
- **What we expected instead:** the method should return an empty list or otherwise handle the empty keyword according to the specification.
- **The fix we made:** If empty searches should return no results, add a check at the beginning of search(): "if not keyword:  return []"
- **Author of this finding:** Arnt Htoo Lwin

---

## Bug 5

- **Module / function:** catalog.py / Catalog.search()
- **What we suspected and why:** We suspected that search would fail when the keyword's capitalization differed from the product title because the original comparison was case-sensitive.
- **What we did:** Added a product titled "Python Basics" and searched for "python".
```python
@pytest.mark.regression
def test_catalog_search_case_insensitive():
    """Regression: search ignores capitalization, if required."""
    catalog = Catalog()
    catalog.add_product("B1", "Python Basics", 100)
    assert catalog.search("python") == ["B1"]
```
- **What we observed (the wrong result):**
```
E       AssertionError: assert [] == ['B1']
E 
E         Right contains one more item: 'B1'
E 
E         Full diff:
E         + []
E         - [
E         -     'B1',
E         - ]
```
- **What we expected instead:** the method should return ["B1"] because "python" appears in "Python Basics" regardless of capitalization.
- **The fix we made:** Changed the comparison to if keyword.lower() in info["title"].lower():.
- **Author of this finding:** Arnt Htoo Lwin

---

## Bug 6

- **Module / function:** users.py / Users.login()
- **What we suspected and why:** We suspected that login incorrectly modified the entered password because the original code removed all non-alphanumeric characters before comparing it with the stored password.
- **What we did:** Registered user "alice" with password "book@123", then attempted to log in using the same password.
```python
@pytest.mark.regression
def test_login_accepts_password_with_special_characters():
    users = Users()
    users.register("alice", "book@123")

    assert users.login("alice", "book@123") is True
```
- **What we observed (the wrong result):**
```
E       AssertionError: assert False is True
E        +  where False = login('alice', 'book@123')
E        +    where login = <bookstore_app.users.Users object at 0x766ed7220b90>.login
E       assert 3 == 2
```
- **What we expected instead:** Login should return True because the correct username and password were provided.
- **The fix we made:** Removed the password-cleaning step and compared the stored password directly with the entered password: "return stored is not None and stored == password"
- **Author of this finding:** Arnt Htoo Lwin
