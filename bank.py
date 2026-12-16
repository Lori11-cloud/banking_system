"""The Bank class: manages customers and saves data to files."""
from customer import Customer
from account import Account
from transaction import Transaction
import os


class Bank:
    def __init__(self, data_folder="data"):
        """Create a bank with an empty customer list and a data folder."""
        self.data_folder = data_folder
        self.customers = []

    def add_customer(self, name):
        """Create a customer with a new ID and add it to the bank."""
        customer_id = str(len(self.customers) + 1) # New ID is the number of customers plus one
        customer = Customer(customer_id, name)
        self.customers.append(customer)
        return customer

    def find_customer(self, customer_id):
        """Return the customer with this ID, or None."""
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def find_account(self, account_number):
        """Search all the customers and return account with this nuber, or None"""
        for customer in self.customers:
            account = customer.find_account(account_number)
            if account is not None:
                return account
        return None

    def open_account(self, customer):
        """Open a new account with a new number for a customer."""
        total = sum(len(c.accounts) for c in self.customers)
        account = Account(f"AC{total + 1:03d}", customer.name)
        customer.add_account(account)
        return account

    def save_data(self):
        """Write customers, accounts and transactions to CSV files."""
        os.makedirs(self.data_folder, exist_ok=True) # Create the data folder if it does not exist
        with open(f"{self.data_folder}/customers.csv", "w") as file:
            for customer in self.customers:
                file.write(f"{customer.customer_id},{customer.name}\n")
        with open(f"{self.data_folder}/accounts.csv","w")as file:
            for customer in self.customers:
                for account in customer.accounts:
                    file.write(f"{customer.customer_id},{account.account_number},{account.balance}\n")
        with open(f"{self.data_folder}/transactions.csv", "w") as file:
            for customer in self.customers:
                for account in customer.accounts:
                    for transaction in account.history:
                        file.write(f"{account.account_number},{transaction.to_line()}\n")

    def load_data(self):
        """Read the CSV files and rebuild the objects."""
        try:
            with open(f"{self.data_folder}/customers.csv") as file:
                for line in file:
                    customer_id, name = line.strip().split(",")  
                    self.customers.append(Customer(customer_id, name))
            with open(f"{self.data_folder}/accounts.csv") as file:
                for line in file:
                    customer_id, number, balance = line.strip().split(",")
                    customer = self.find_customer(customer_id)
                    account = Account(number, customer.name)
                    account.balance = float(balance)
                    customer.add_account(account)
            with open(f"{self.data_folder}/transactions.csv") as file:
                for line in file:
                    number, rest = line.strip().split(",", 1)
                    account = self.find_account(number)
                    account.history.append(Transaction.from_line(rest))
        except FileNotFoundError: # No files yet, so this is the first start
            print("No saved data yet. Starting fresh. ")