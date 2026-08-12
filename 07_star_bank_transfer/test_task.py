from task import BankAccount


def run_tests():
    acc1 = BankAccount("Alice", 100)
    acc2 = BankAccount("Bob", 50)

    message = acc1.transfer(acc2, 30)
    assert acc1.balance == 70
    assert acc2.balance == 80
    assert message == "Transferred $30 from Alice to Bob"


if __name__ == "__main__":
    run_tests()
    print("All tests passed! ✅")
