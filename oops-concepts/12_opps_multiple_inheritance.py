"""
In multiple inheritance, a subclass inherits from multiple superclasses.
In the bank account example, we'll create a CheckingAccount class that inherits from both the BankAccount and OverdraftProtection classes.
"""


#1. Define the Base Class (`BankAccount`):
#   - Create a class `BankAccount`.
#   - Initialize attributes `account_number`, `owner_name`, and `balance` in the constructor.
#   - Define a method `display_info` to print the account details.
#
class BankAccount:
    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def display_info(self):
        print(f"account_number: {self.account_number}")
        print(f"owner_name: {self.owner_name}")
        print(f"balance: {self.balance}")


#2. Define the Second Base Class (`OverdraftProtection`):
#   - Create a class `OverdraftProtection`.
#   - Initialize the attribute `overdraft_limit` in the constructor.
#   - Define a method `withdraw` to handle withdrawals, considering the overdraft limit.
#

class OverdraftProtection:
    def __init__(self, overdraft_limit):
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance = self.balance - amount
            print(f"Withdraw amount: {amount} and New Balance : {self.balance}")
        else:
            print("Insufficient Funds")

#3. Define the Subclass (`CheckingAccount`):
#   - Create a subclass `CheckingAccount` that inherits from both `BankAccount` and
#   `OverdraftProtection`.
#   - Initialize attributes `account_number`, `owner_name`, `balance`, and `overdraft_limit`
#   in the constructor.
#   - Call the constructors of both base classes to initialize inherited attributes.
#
class CheckingAccount(BankAccount, OverdraftProtection):
    #4. Create an Instance of `CheckingAccount`:
    #   - Instantiate an object of `CheckingAccount` with specific values for `account_number`,
    #   `owner_name`, `balance`, and `overdraft_limit`.
    def __init__(self, account_number, owner_name, balance=0, overdraft_limit=0):
        BankAccount.__init__(self, account_number, owner_name, balance)
        OverdraftProtection.__init__(self, overdraft_limit)

#5. Perform Withdrawal Operation:
#   - Call the `withdraw` method on the `CheckingAccount` instance to withdraw an amount,
#   considering the balance and overdraft limit.
#

checking_acc1 = CheckingAccount('SA1234556', 'Sreehari', 5000, 1000)

#6. Display Account Information:
#   - Call the `display_info` method on the `CheckingAccount` instance to print all account details.
checking_acc1.withdraw(5000)
checking_acc1.display_info()