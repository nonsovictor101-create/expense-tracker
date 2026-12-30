
import csv
import os
from datetime import datetime

FILE = "expenses.csv"

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Expense category: ")
    description = input("Description: ")
    amount = float(input("Amount: "))

    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Date", "Category", "Description", "Amount"])
        writer.writerow([date, category, description, amount])

    print("Expense saved successfully!")

def view_expenses():
    if not os.path.exists(FILE):
        print("No expenses recorded yet.")
        return

    with open(FILE, "r") as f:
        for row in csv.reader(f):
            print(" | ".join(row))

def total_expenses():
    total = 0

    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                total += float(row["Amount"])

    print(f"Total expenses: {total:,.2f}")

def main():
    while True:
        print("\nPERSONAL EXPENSE TRACKER")
        print("1. Add expense")
        print("2. View expenses")
        print("3. View total expenses")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
