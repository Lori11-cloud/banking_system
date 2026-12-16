"""The Customer class: one bank customer with accounts"""


class Customer:
    def __init__(self, customer_id, name):
        """Create a customer with an ID,name and an emty list of accounts."""
        self.customer_id = customer_id
        self.name = name
        self.accounts = []

    def add_account(self, account):
        """Add an account to this customer."""
        self.accounts.append(account)

    def find_account(self, account_number):
        """Return the account with this number,or None."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    def list_accounts(self):
        """Print all accounts with their balances."""
        for account in self.accounts:
            print(f" {account.account_number}: {account.get_balance()}")

    def show_info(self):
        """Print the customer and the accounts."""
        print(f"Customer {self.customer_id}: {self.name}")
        self.list_accounts()