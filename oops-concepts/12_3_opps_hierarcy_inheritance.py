"""
We have a base class BankAccount that contains common properties and methods for any type
 of bank account. Then, there are
two derived classes SavingsAccount and CurrentAccount that inherit from BankAccount and
add their specific features.
"""

#1. Define the Base Class (`BankAccount`):
#   - Create a class `BankAccount`.
#   - Initialize attributes `account_number`, `holder_name`, and `balance` in the
#   constructor.
#   - Define a method `deposit` to add an amount to the balance and print the new balance.
#   - Define a method `withdraw` to subtract an amount from the balance if sufficient
#   funds are available, and print the new balance.
#   - Define a method `display` to print the account holder's name, account number,
#   and balance.
#
class BankAccount:
    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance  + amount
        print(f"Deposited amount {amount}, New Balance : {self.balance}")


    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print(f"Withdraw amount: {amount} and New Balance : {self.balance}")
        else:
            print(f"Insufficient Funds")

    def display_info(self):
        print(f"account_number: {self.account_number}")
        print(f"owner_name: {self.owner_name}")
        print(f"balance: {self.balance}")


#2. Define the First Derived Class (`SavingsAccount`):
#   - Create a class `SavingsAccount` that inherits from `BankAccount`.
#   - Initialize additional attribute `interest_rate` in the constructor.
#   - Call the superclass constructor to initialize inherited attributes.
#   - Define a method `add_interest` to calculate and add interest to the balance,
#   then print the new balance.
#   - Override the `withdraw` method if needed for specific behavior related to the
#   savings account (optional).
#   - Override the `display` method if needed to include interest rate information
#   (optional).
#

class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner_name, balance, interest_rate):
        super().__init__(account_number, owner_name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest added: {interest}, New balance: {self.balance}")

    def display_info(self):
        super().display_info()
        print(f"interest_rate: {self.interest_rate}")


class CurrentAccount(BankAccount):
    def __init__(self, account_number, owner_name, balance, overdraft_limit):
        super().__init__(account_number, owner_name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print(f"Withdraw amount: {amount} and New Balance: {self.balance}")
        else:
            print("Insufficient Funds")

    def display_info(self):
        super().display_info()
        print(f"overdraft_limit: {self.overdraft_limit}")


savings_account = SavingsAccount("SA123456", "Sreehari", 5000, 0.2)
current_account = CurrentAccount("CA123456", "Anil", 10000, 2000)

savings_account.display_info()
savings_account.deposit(20000)
savings_account.display_info()
savings_account.withdraw(5000)
current_account.display_info()
current_account.withdraw(15000)