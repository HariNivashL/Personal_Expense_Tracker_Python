"""Simple command-line Personal Expense Tracker."""
from auth import register, login
from tracker import (
    add_expense, view_expenses, delete_expense,
    set_budget, monthly_summary
)

def expense_menu(username):
    while True:
        print("\n--- PERSONAL EXPENSE TRACKER ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Delete expense")
        print("4. Set monthly budget")
        print("5. Monthly summary")
        print("6. Logout")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                amount = float(input("Amount: "))
                category = input("Category (food/travel/etc.): ").strip()
                note = input("Note: ").strip()
                add_expense(username, amount, category, note)
                print("Expense added successfully.")
            except ValueError as error:
                print(error)
            except OSError as error:
                print(f"Could not save expense: {error}")
        elif choice == "2":
            expenses = view_expenses(username)
            if not expenses:
                print("No expenses found.")
            for item in expenses:
                print(f'ID: {item["id"]} | {item["date"]} | '
                      f'{item["category"]} | Rs.{item["amount"]:.2f} | {item["note"]}')
        elif choice == "3":
            expense_id = input("Enter expense ID to delete: ").strip()
            if delete_expense(username, expense_id):
                print("Expense deleted.")
            else:
                print("Expense ID not found.")
        elif choice == "4":
            try:
                amount = float(input("Monthly budget: "))
                set_budget(username, amount)
                print("Budget saved.")
            except ValueError as error:
                print(error)
            except OSError as error:
                print(f"Could not save budget: {error}")
        elif choice == "5":
            month = input("Month (YYYY-MM, blank for current month): ").strip() or None
            summary = monthly_summary(username, month)
            print(f'Month: {summary["month"]}')
            print(f'Total expenses: Rs.{summary["total"]:.2f}')
            print(f'Budget: Rs.{summary["budget"]:.2f}')
            print(f'Remaining: Rs.{summary["remaining"]:.2f}')
        elif choice == "6":
            print("Logged out.")
            break
        else:
            print("Invalid choice. Try again.")

def main():
    while True:
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            username = input("Create username: ").strip()
            password = input("Create password (minimum 8 characters): ")
            try:
                register(username, password)
                print("Registration successful. Please login.")
            except ValueError as error:
                print(error)
        elif choice == "2":
            username = input("Username: ").strip()
            password = input("Password: ")
            if login(username, password):
                print("Login successful.")
                expense_menu(username)
            else:
                print("Incorrect username or password.")
        elif choice == "3":
            print("Thank you for using the tracker.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
