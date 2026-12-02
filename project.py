import json
from datetime import date

def main():
    expenses = load_expenses()

    while True:
        print("\nExpense Tracker")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Total spending")
        print("4. Spending by category")
        print("5. Delete expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            print(f"Total spending: ${calculate_total(expenses):.2f}")

        elif choice == "4":
            category = input("Category: ")
            print(f"Spending on {category}: ${category_total(expenses, category):.2f}")



        elif choice == "5":

            delete_expense(expenses)


        elif choice == "6":

            save_expenses(expenses)

            print("Expenses saved.")

            break


def add_expense(expenses):
    while True:
        try:
            amount = float(input("Amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    category = input("Category: ")
    description = input("Description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": str(date.today())
    }

    expenses.append(expense)

    print("Expense added.")

def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    for i, expense in enumerate(expenses, start=1):
        if "date" in expense:
            print(
                f"{i}. ${expense['amount']:.2f} - "
                f"{expense['category']} - "
                f"{expense['description']} - "
                f"{expense['date']}"
            )
        else:
            print(
                f"{i}. ${expense['amount']:.2f} - "
                f"{expense['category']} - "
                f"{expense['description']}"
            )


def delete_expense(expenses):
    if len(expenses) == 0:
        print("No expenses to delete.")
        return

    view_expenses(expenses)

    try:
        number = int(input("Enter expense number to delete: "))

        if number < 1 or number > len(expenses):
            print("Invalid expense number.")
            return

        expenses.pop(number - 1)
        print("Expense deleted.")

    except ValueError:
        print("Please enter a valid number.")


def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total = total + expense["amount"]

    return total


def category_total(expenses, category):
    total = 0

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            total = total + expense["amount"]

    return total


def save_expenses(expenses, filename="expenses.json"):
    with open(filename, "w") as file:
        json.dump(expenses, file)


def load_expenses(filename="expenses.json"):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

if __name__ == "__main__":
    main()
