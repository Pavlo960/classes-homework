from task import ShoppingCart


def run_tests():
    cart = ShoppingCart()
    cart.add_item("apple", 2.5)
    cart.add_item("bread", 3.0)
    assert cart.total() == 5.5
    assert len(cart.items) == 2


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
