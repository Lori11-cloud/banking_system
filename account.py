"""The Account class: one bank account."""
from transaction import Transaction



class Account:
    def __init__(self, account_number, owner_name):
        """Create an account with a number, an owner and a balance of 0."""
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        """Add money to balance. Raise ValueError if the amount is not """
        if amount <= 0: # Reject zero or negative amounts
            raise ValueError("Amount must be greater than zero.")
        self.balance += amount
        self.history.append(Transaction("deposit", amount))

    def withdraw(self, amount):
        """Take money from the balance. Raise ValueError if the amount is wrong."""
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if amount > self.balance: # Do not allow the balance to go below zero
            raise ValueError("Not enough money in the account.")
        self.balance -= amount
        self.history.append(Transaction("withdraw", amount)) # Remember this withdrawal in the history

    def get_balance(self):
        """Return the current balance."""
        return self.balance

    def show_history(self):
        """Print all transactions of this account."""
        for entry in self.history:
            print(entry.show_details())