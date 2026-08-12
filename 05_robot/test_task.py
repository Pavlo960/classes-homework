from task import Robot


def run_tests():
    r1 = Robot("R2D2")
    r2 = Robot("C3PO")
    r3 = Robot("Bender")
    assert Robot.population == 3
    # accessible through any instance too, since it's a shared class attribute
    assert r1.population == 3


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
