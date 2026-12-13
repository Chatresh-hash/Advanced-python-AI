"""
In multilevel inheritance, a subclass inherits from another subclass.
In the bank account example, we'll create a CollegeSavingsAccount class that inherits from the SavingsAccount class.
"""

#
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

#2. Define the First Subclass (`SavingsAccount`):
#   - Create a subclass `SavingsAccount` that inherits from `BankAccount`.
#   - Initialize additional attribute `interest_rate` in the constructor.
#   - Call the superclass constructor to initialize inherited attributes.
#   - Override the `display_info` method to include the interest rate information.
#

class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner_name, balance=0, interest_rate: float = 0):
        super().__init__(account_number, owner_name, balance)
        self.interest_rate = interest_rate

    def display_info(self):
        super().display_info()
        print(f"SA Interest rate: {self.interest_rate} %")


#3. Define the Second Subclass (`CollegeSavingsAccount`):
#   - Create a subclass `CollegeSavingsAccount` that inherits from `SavingsAccount`.
#   - Initialize additional attribute `college_savings_rate` in the constructor.
#   - Call the superclass constructor to initialize inherited attributes.
#   - Override the `display_info` method to include the college savings rate information.
#

class CollegeSavingsAccount(SavingsAccount):
    def __init__(self, account_number, owner_name, balance=0, interest_rate: float = 0,
                 college_savings_rate: float = 0):
        super().__init__(account_number, owner_name, balance, interest_rate)
        self.college_savings_rate = college_savings_rate

    def display_info(self):
        super().display_info()
        print(f"College Savings Rate: {self.college_savings_rate}%")

#4. Create an Instance of `CollegeSavingsAccount`:
#   - Instantiate an object of `CollegeSavingsAccount` with specific values for `account_number`, `owner_name`, `balance`, `interest_rate`, and `college_savings_rate`.
#
college_account_1 = CollegeSavingsAccount("AC123455", "Srihari", balance=2000, interest_rate=1.0, college_savings_rate=2.0)

#5. Display Account Information:
#   - Call the `display_info` method on the `CollegeSavingsAccount` instance to print all account details, including the interest rate and college savings rate.
college_account_1.display_info()