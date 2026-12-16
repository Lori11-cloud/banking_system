"""The Transaction class: one deposit or withdrawal."""


class Transaction:
    def __init__(self, kind, amount):
        """Create a transaction with a kind (deposit or withdraw) and an amount."""
        self.kind = kind
        self.amount = amount

    def show_details(self):
        """Return the transaction as readable text."""
        return f"{self.kind.capitalize()}: {self.amount}"

    def to_line(self):
        """Return the transaction as one line for the CSV file."""
        return f"{self.kind},{self.amount}"

    @staticmethod
    def from_line(line):
        """Create a Transaction as one line for the CSV file."""
        kind, amount = line.strip().split(",")
        return Transaction(kind, float(amount))

    def is_large(self):
        """Return True if the amount is 1000 or more."""
        return self.amount >= 1000