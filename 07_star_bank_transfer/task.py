class BankAccount:
    """
    Represents a bank account. In addition to deposit/withdraw, this
    version has a transfer(other_account, amount) method that moves
    money from THIS account to ANOTHER BankAccount object - modifying
    the state of BOTH objects in one method call.

    Example:
    acc1 = BankAccount("Alice", 100)
    acc2 = BankAccount("Bob", 50)
    acc1.transfer(acc2, 30)
    acc1.balance  -> 70
    acc2.balance  -> 80
    The transfer method returns:
    "Transferred $30 from Alice to Bob"
    """

    def __init__(self, owner, balance=0):
        pass  # delete this line and write your code

    def deposit(self, amount):
        pass  # delete this line and write your code

    def withdraw(self, amount):
        pass  # delete this line and write your code

    def transfer(self, other_account, amount):
        pass  # delete this line and write your code
