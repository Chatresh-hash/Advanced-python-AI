"""
We have a base class BankAccount which provides common functionality for all accounts.
Two classes SavingsAccount and CurrentAccount inherit from BankAccount.
Another class LoanAccount also inherits from BankAccount.
A PremiumAccount class inherits both SavingsAccount and LoanAccount, representing a special type of account that offers savings benefits along with a loan facility.
"""


#1. Define the Base Class (`BankAccount`):
#   - Create a class `BankAccount`.
#   - Initialize attributes `account_number`, `holder_name`, and `balance` in the
#   constructor.
#   - Define a method `deposit` to add an amount to the balance and print the new balance.
#   - Define a method `display` to print the account holder's name, account number,
#   and balance.
#


#2. Define the First Derived Class (`SavingsAccount`):
#   - Create a subclass `SavingsAccount` that inherits from `BankAccount`.
#   - Initialize additional attribute `interest_rate` in the constructor.
#   - Call the superclass constructor to initialize inherited attributes.
#   - Define a method `add_interest` to calculate and add interest to the balance,
#   then print the new balance.
#


#3. Define the Second Derived Class (`CurrentAccount`):
#   - Create a subclass `CurrentAccount` that inherits from `BankAccount`.
#   - Initialize additional attribute `overdraft_limit` in the constructor.
#   - Call the superclass constructor to initialize inherited attributes.
#   - Override the `withdraw` method to allow withdrawals up to the overdraft limit
#   and print the new balance.
#


#4. Define the Third Derived Class (`LoanAccount`):
#   - Create a subclass `LoanAccount` that inherits from `BankAccount`.
#   - Initialize additional attribute `loan_amount` in the constructor.
#   - Call the superclass constructor to initialize inherited attributes.
#   - Define a method `apply_loan` to add an amount to the loan and print the new
#   total loan amount.
#


#5. Define the Hybrid Class (`PremiumAccount`):
#   - Create a subclass `PremiumAccount` that inherits from both `SavingsAccount` and
#   `LoanAccount`.
#   - Initialize attributes in the constructor for `account_number`, `holder_name`,
#   `balance`, `interest_rate`, and `loan_amount`.
#   - Call the constructors of both parent classes to initialize inherited attributes.
#   - Define a method `show_account_details` to print all relevant account details,
#   including loan amount and interest rate.
#


#6. Create an Instance of `PremiumAccount`:
#   - Instantiate an object of `PremiumAccount` with specific values for `account_number`,
#   `holder_name`, `balance`, `interest_rate`, and `loan_amount`.
#


#7. Perform Operations on Premium Account:
#   - Call the `show_account_details` method to print the account information.
#   - Call the `deposit` method to add an amount to the balance.
#   - Call the `add_interest` method to add interest to the balance.
#   - Call the `apply_loan` method to apply for an additional loan amount.
#