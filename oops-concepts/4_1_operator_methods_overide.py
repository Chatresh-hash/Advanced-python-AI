# 1. Define a Class:
#    Create a class for the bank account (e.g., BankAccount).
class BankAccount:
    # 2. Create Constructor:
    #    Define a constructor to initialize the bank account with a balance.
    def __init__(self, balance):
        self.balance = balance

    # 3. Define overloaded method:
    #    In Python, we simulate method overloading using default arguments.
    def calculate_interest(self, rate=7.5, duration=10):
        return (self.balance * rate * duration) / 100

    # 4. Define magic method to overload the + operator.
    #    This should return a new BankAccount object with the combined balance.
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return BankAccount(self.balance + other.balance)

    # 5. Define String Representation:
    def __str__(self):
        return f"Bank account Balance: {self.balance}"


# 6. Usage:
account1 = BankAccount(100000)
account2 = BankAccount(200000)

print("Default Rate of Interest:", account1.calculate_interest())
print("Custom duration:", account1.calculate_interest(duration=8))
print("Custom rate and duration:", account1.calculate_interest(rate=8, duration=5))

combined_account = account1 + account2
print("combined_account:", combined_account)
print("combined_account balance:", combined_account.balance)