from task import Rectangle


def run_tests():
    r = Rectangle(4, 5)
    assert r.area() == 20
    assert r.perimeter() == 18


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
