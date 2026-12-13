"""
In multiple inheritance, a subclass inherits from multiple superclasses.
In the bank account example, we'll create a CheckingAccount class that inherits from both the BankAccount and OverdraftProtection classes.
"""


#1. Define the Base Class (`BankAccount`):
#   - Create a class `BankAccount`.
#   - Initialize attributes `account_number`, `owner_name`, and `balance` in the constructor.
#   - Define a method `display_info` to print the account details.
#


#2. Define the Second Base Class (`OverdraftProtection`):
#   - Create a class `OverdraftProtection`.
#   - Initialize the attribute `overdraft_limit` in the constructor.
#   - Define a method `withdraw` to handle withdrawals, considering the overdraft limit.
#


#3. Define the Subclass (`CheckingAccount`):
#   - Create a subclass `CheckingAccount` that inherits from both `BankAccount` and `OverdraftProtection`.
#   - Initialize attributes `account_number`, `owner_name`, `balance`, and `overdraft_limit` in the constructor.
#   - Call the constructors of both base classes to initialize inherited attributes.
#


#4. Create an Instance of `CheckingAccount`:
#   - Instantiate an object of `CheckingAccount` with specific values for `account_number`, `owner_name`, `balance`, and `overdraft_limit`.
#


#5. Perform Withdrawal Operation:
#   - Call the `withdraw` method on the `CheckingAccount` instance to withdraw an amount, considering the balance and overdraft limit.
#


#6. Display Account Information:
#   - Call the `display_info` method on the `CheckingAccount` instance to print all account details.    20