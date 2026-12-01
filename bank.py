class InsufficientFundsError(Exception):
    pass

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} Deposited {amount} -> balance {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"insufficient funds: balance {self.balance}, requested {amount}"
            )
        self.balance -= amount
        print(f"{self.owner} withdrawn {amount} -> balance {self.balance}")

    def show(self):
        print(f"{self.owner} balance: {self.balance}")

acc = Account("Arun", 1000)

try:
    acc.deposit(500)
    acc.withdraw(2000)
except InsufficientFundsError as e:
    print("error :", e)
finally:
    print("transaction finished")
