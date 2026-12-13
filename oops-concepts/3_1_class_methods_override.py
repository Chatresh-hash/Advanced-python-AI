#
#1. **Define the Base Class (`BankAccount`):**
#   - Create a class `BankAccount`.
#   - Initialize attributes `account_number`, `owner_name`, and `balance` in the constructor.
#   - Define methods `deposit`, `withdraw`, and `display_balance` to perform common bank
#   account operations.
#

class BankAccount:
    def __init__(self, account_number, owner_name, balance):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance


    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"Deposited amount:{amount} and New Balance: {self.balance}")


    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Funds")
        else:
            self.balance = self.balance - amount
            print(f"Withdrawn amount:{amount} and New Balance: {self.balance}")

    def display_balance(self):
        print(f"Account Balance:{self.balance}")


#2. **Define the Subclass (`SavingsAccount`):**
#   - Create a subclass `SavingsAccount` that inherits from `BankAccount`.
#   - Override the `withdraw` method to apply a withdrawal fee specific to savings accounts.
#   - Inside the `withdraw` method, check if the withdrawal amount exceeds the balance.
#   - If the amount is within the balance, calculate the withdrawal fee and add it to
#   the withdrawal amount.
#   - Call the parent class's `withdraw` method using `super().withdraw(amount)` to handle
#   the actual withdrawal.
#   - Print the withdrawal fee.

class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        withdrawal_fee = 10
        total_amount = amount + withdrawal_fee
        if total_amount > self.balance:
            print("Insufficient Funds")
        else:
            super().withdraw(total_amount)
            print(f"Withdrawal fee: {withdrawal_fee}")

#3. **Create Instances:**
#   - Create an instance of `BankAccount` with specific values for `account_number`,
#   `owner_name`, and `balance`.

account_1 = BankAccount("AC12345","Srihari",10000)
#   - Create an instance of `SavingsAccount` with specific values for `account_number`,
#   `owner_name`, and `balance`.
savings_account_1 = SavingsAccount("SA12335",'Anil',20000)


#4. **Perform Operations on `BankAccount`: **
#   - Call the `deposit` method to add an amount to the balance.
#   - Call the `withdraw` method to subtract an amount from the balance.
#   - Call the `display_balance` method to print the account balance.
#
account_1.deposit(5000)
account_1.withdraw(3000)
account_1.display_balance()

#5. **Perform Operations on `SavingsAccount`:**
#   - Call the `deposit` method to add an amount to the balance.
#   - Call the overridden `withdraw` method to subtract an amount from the balance,
#   including the withdrawal fee.
#   - Call the `display_balance` method to print the account balance.

savings_account_1.deposit(5000)
savings_account_1.withdraw(3000)
savings_account_1.display_balance()