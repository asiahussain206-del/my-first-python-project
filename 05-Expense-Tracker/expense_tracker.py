
import json
import os
from datetime import date

FILE_NAME = "expenses.json"

expenses = []


# Load saved expenses
def load_expenses():
    global expenses

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            if isinstance(data, list):
                expenses = data
            else:
                expenses = []

            print("Previous expenses loaded successfully!")

        except (json.JSONDecodeError, OSError):
            expenses = []
            print("Could not load expense file. Starting fresh.")

    else:
        expenses = []


# Save expenses permanently
def save_expenses():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)
    except OSError:
        print("Error: Could not save expenses!")


# Display menu
def show_menu():
    print("\n================================")
    print("       CODESPHERE EXPENSE TRACKER")
    print("================================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Search Expenses")
    print("5. Delete Expense")
    print("6. Exit")
    print("================================")


# Add a new expense
def add_expense():
    description = input("Enter expense description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount (PKR): "))

        if amount <= 0 or amount == float("inf") or amount != amount:
            print("Please enter a valid positive amount!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    expense = {
        "description": description,
        "category": category,
        "amount": round(amount, 2),
        "date": date.today().isoformat()
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n========== ALL EXPENSES ==========")

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense Number: {index}")
        print(f"Description: {expense['description']}")
        print(f"Category: {expense['category']}")
        print(f"Amount: PKR {expense['amount']:.2f}")
        print(f"Date: {expense['date']}")

    print("\n==================================")


# Calculate total expenses
def calculate_total():
    if not expenses:
        print("No expenses available.")
        return

    total = sum(expense["amount"] for expense in expenses)

    print("\n========== EXPENSE SUMMARY ==========")
    print(f"Number of expenses: {len(expenses)}")
    print(f"Total spending: PKR {total:.2f}")
    print("=====================================")


# Search expenses
def search_expenses():
    keyword = input(
        "Enter description or category to search: "
    ).strip().lower()

    if not keyword:
        print("Please enter a search term!")
        return

    results = []

    for expense in expenses:
        if (keyword in expense["description"].lower()
                or keyword in expense["category"].lower()):
            results.append(expense)

    if not results:
        print("No matching expenses found.")
        return

    print("\n========== SEARCH RESULTS ==========")

    for index, expense in enumerate(results, start=1):
        print(f"{index}. {expense['description']}")
        print(f"   Category: {expense['category']}")
        print(f"   Amount: PKR {expense['amount']:.2f}")
        print(f"   Date: {expense['date']}")


# Delete an expense
def delete_expense():
    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses()

    try:
        number = int(input("\nEnter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses()

            print(
                f"Deleted successfully: {removed['description']}"
            )
        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")


# Main program
def main():
    load_expenses()

    while True:
        show_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            search_expenses()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            print("Thank you for using CodeSphere Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
