"""Banking system: interactive menu."""
from bank import Bank


def show_menu():
    """Print the menu."""
    print("\n--- Banking System ---")
    print("1. Add customer")
    print("2. Open account")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Show balance and history")
    print("6. Show all customers")
    print("0. Save and exit")


def main():  
    """Run the menu loop until the user chooses 0."""  
    bank = Bank()
    bank.load_data()
    running = True
    while running: # Show the menu until the user chooses 0
        show_menu()
        choice = input("Choose: ")
        try:
            if choice == "1":
                customer = bank.add_customer(input("Customer name:"))
                print(f"Customer created. ID : {customer.customer_id}")
            elif choice == "2":
                customer = bank.find_customer(input("Customer ID: "))
                if customer is None:
                    print("Customer not found.")
                else:
                    account = bank.open_account(customer)
                    print(f"Account opened: {account.account_number}")
            elif choice in ("3", "4"):
                account = bank.find_account(input("Account number: "))
                if account is None:
                    print("Account not found.")
                else:
                    amount = float(input("Amount: "))
                    if choice == "3":
                        account.deposit(amount)
                    else:
                        account.withdraw(amount)
                    print("Done.")
                    if account.history[-1].is_large(): # The last transaction is the one just made
                        print("Warning: large transaction!")
            elif choice == "5":
                account = bank.find_account(input("Account number: "))
                if account is None:
                    print("Account not found.")
                else:
                    print(f"Balance: {account.get_balance()}")
                    account.show_history()
            elif choice == "6":
                for customer in bank.customers:
                    customer.show_info()
            elif choice == "0":
                bank.save_data()
                print("Data saved. Goodbye!")
                running = False
            else:
                print("Invalid choice.")
        except ValueError as error:
                print(f"Error: {error}")


if __name__ == '__main__':
    main()                                                                                      