# Banking System

This project is a simple banking system for the terminal. It manages customer accounts and transactions.

## Features
- Add new customers and open accounts for them
- Deposit and withdraw money
- Show a warning about large transactions (1000 or more)
- Show the balance and the history of an account
- Save all the data to files and load it again when the program starts

## Files
- main.py: shows the menu and handles the choices of the user
- bank.py: keeps the list of customers and reads and writes the CSV files
- customer.py: stores one customer and the customer's accounts
- account.py: stores one account with its balance and its history (deposit, withdraw)
- transaction.py: stores one deposit or withdrawal and checks if it is large
- data/: contains the aved CSV files (customers, accounts, transactions)

## How to run
1. Install Python 3.10 or newer
2. Open a terminal in the project folder
3. Run: python3 main.py

## Example usage
1. Run python3 main.py
2. Type 1, then a name, for example Anna. The program shows "Customer created. ID : 1"
3. Type 2, then 1. The program shows "Account opened:AC001".
4. Type 3, then AC001, then 1500. The program shows "Done" and "Warning:large transaction!"
5. Choose 0 to save the data and exit. When you start the program again the data is still there.