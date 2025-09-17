# Exercise 4: inheritance, method overriding, encapsulation
# class BankAccount
# constructor: owner, balance
# methods: deposit, withdraw, display_balance
# class SavingAccount (inherits from BankAccount)
# constructor: owner, balance, interest_rate
# method: deposit + interest
# method: withdraw - amount + fee
# method: get_balance (overrides display_balance)
# class CurrentAccount (inherits from BankAccount)
# constructor: owner, balance, overdraft_limit


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance  

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited amount is ${amount} and {self.owner}'s New balance is ${self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Amount withdrawn is ${amount} and {self.owner}'s New balance is ${self.balance}")
        else:
            print("Insufficient funds or invalid amount.")

    def display_balance(self):
        print(f"{self.owner}'s balance: ${self.balance}")

    def _get_balance(self):
        return self.balance

    def _set_balance(self, new_balance):
        self.balance = new_balance


class SavingAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        if amount > 0:
            interest = amount * self.interest_rate
            total = amount + interest
            self.set_balance(self.get_balance() + total)
            print(f"Deposited ${amount} with interest ${interest}. New balance: ${self.get_balance()}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount, fee=2.0):
        total_amount = amount + fee
        if total_amount <= self.get_balance():
            self.set_balance(self.get_balance() - total_amount)
            print(f"Withdrew ${amount} with fee ${fee}. New balance: ${self.get_balance()}")
        else:
            print("Insufficient funds.")

    def get_balance(self):  
        print(f"{self.owner} savings balance: ${self.get_balance()}")


class CurrentAccount(BankAccount):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= self.get_balance() + self.overdraft_limit:
            self.set_balance(self.get_balance() - amount)
            print(f"Withdrew ${amount}. New balance: ${self.get_balance()}")
        else:
            print("Overdraft limit exceeded.")