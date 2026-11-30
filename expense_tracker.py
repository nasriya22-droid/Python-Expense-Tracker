
import json
import csv
from datetime import datetime
from pathlib import Path

FILE = Path("expenses.json")


#  DATA MANAGEMENT 

def load_data():
    if FILE.exists():
        with open(FILE, "r") as file:
            return json.load(file)

    return {"expenses": [], "budget": 0}


def save_data(data):
    with open(FILE, "w") as file:
        json.dump(data, file, indent=4)


#  ADD EXPENSE

def add_expense(data):
    print("\n--- Add New Expense ---")

    try:
        amount = float(input("Enter amount: ₹"))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    expense = {
        "id": max([e["id"] for e in data["expenses"]], default=0) + 1,
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    data["expenses"].append(expense)
    save_data(data)

    print("\nExpense added successfully!")
    print(f"Amount      : ₹{amount:.2f}")
    print(f"Category    : {category}")
    print(f"Description : {description}")
    print(f"Date       : {expense['date']}")


#  VIEW EXPENSES 

def view_expenses(data):
    print("\n--- All Expenses ---")

    if not data["expenses"]:
        print("No expenses found.")
        return

    print("-" * 75)
    print(f"{'ID':<5}{'Date':<15}{'Category':<18}{'Amount':<15}{'Description'}")
    print("-" * 75)

    for expense in data["expenses"]:
        print(
            f"{expense['id']:<5}"
            f"{expense['date']:<15}"
            f"{expense['category']:<18}"
            f"₹{expense['amount']:<14.2f}"
            f"{expense['description']}"
        )

    print("-" * 75)

    total = sum(e["amount"] for e in data["expenses"])
    print(f"Total expenses: ₹{total:.2f}")


#  CATEGORY FILTER

def category_filter(data):
    category = input("Enter category to search: ").strip().title()

    filtered = [
        e for e in data["expenses"]
        if e["category"].lower() == category.lower()
    ]

    print(f"\n--- {category} Expenses ---")

    if not filtered:
        print("No expenses found in this category.")
        return

    for e in filtered:
        print(
            f"ID: {e['id']} | "
            f"Date: {e['date']} | "
            f"₹{e['amount']:.2f} | "
            f"{e['description']}"
        )

    total = sum(e["amount"] for e in filtered)
    print(f"\nTotal {category} spending: ₹{total:.2f}")


#  MONTHLY SUMMARY 

def monthly_summary(data):
    month = datetime.now().strftime("%Y-%m")

    expenses = [
        e for e in data["expenses"]
        if e["date"].startswith(month)
    ]

    total = sum(e["amount"] for e in expenses)

    print("\n--- Monthly Expense Summary ---")
    print(f"Month             : {datetime.now().strftime('%B %Y')}")
    print(f"Total transactions : {len(expenses)}")
    print(f"Total spent       : ₹{total:.2f}")

    if not expenses:
        print("No expenses recorded this month.")
        return

    print("\nCategory-wise spending:")

    category_totals = {}

    for e in expenses:
        category = e["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + e["amount"]
        )

    for category, amount in sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        percentage = (amount / total) * 100 if total else 0
        print(f"{category:<15} ₹{amount:>10.2f}  ({percentage:.1f}%)")

    print("\nBudget information:")

    budget = data.get("budget", 0)

    if budget > 0:
        remaining = budget - total
        print(f"Monthly budget : ₹{budget:.2f}")
        print(f"Spent         : ₹{total:.2f}")
        print(f"Remaining     : ₹{remaining:.2f}")

        if remaining < 0:
            print("Warning: You exceeded your monthly budget!")
        else:
            print("You are within your budget.")
    else:
        print("No monthly budget set.")


#  DELETE EXPENSE

def delete_expense(data):
    view_expenses(data)

    if not data["expenses"]:
        return

    try:
        expense_id = int(input("\nEnter expense ID to delete: "))
    except ValueError:
        print("Enter a valid ID.")
        return

    for expense in data["expenses"]:
        if expense["id"] == expense_id:
            data["expenses"].remove(expense)
            save_data(data)
            print("Expense deleted successfully!")
            return

    print("Expense ID not found.")


#   SET BUDGET 

def set_budget(data):
    try:
        budget = float(input("Enter your monthly budget: ₹"))

        if budget <= 0:
            print("Budget must be greater than zero.")
            return

        data["budget"] = budget
        save_data(data)

        print(f"Monthly budget set to ₹{budget:.2f}")

    except ValueError:
        print("Please enter a valid budget amount.")


#  EXPORT CSV 

def export_csv(data):
    if not data["expenses"]:
        print("No expenses to export.")
        return

    with open("expenses.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "date", "category", "amount", "description"]
        )

        writer.writeheader()
        writer.writerows(data["expenses"])

    print("Expenses exported successfully to expenses.csv")


#  MAIN MENU

def main():
    data = load_data()

    while True:
        print("\n" + "=" * 35)
        print("       PERSONAL EXPENSE TRACKER")
        print("=" * 35)

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Monthly Summary")
        print("5. Delete Expense")
        print("6. Set Monthly Budget")
        print("7. Export to CSV")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":
            add_expense(data)

        elif choice == "2":
            view_expenses(data)

        elif choice == "3":
            category_filter(data)

        elif choice == "4":
            monthly_summary(data)

        elif choice == "5":
            delete_expense(data)

        elif choice == "6":
            set_budget(data)

        elif choice == "7":
            export_csv(data)

        elif choice == "8":
            print("\nThank you for using Expense Tracker!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-8.")


if __name__ == "__main__":
    main()


