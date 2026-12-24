import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, Study, Other): ")
    amount = float(input("Enter amount (INR): "))
    desc = input("Enter short description: ")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, desc])
    print("Expense saved successfully!")

def view_expenses():
    print("\n--- Expense History ---")
    total = 0
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            print(f"Date: {row[0]} | Category: {row[1]} | Amount: ₹{row[2]} | Note: {row[3]}")
            total += float(row[2])
    print(f"\nTotal Expenses: ₹{total:.2f}")

init_file()
while True:
    print("\n=== Personal Expense Tracker ===")
    print("1. Add Expense\n2. View All Expenses\n3. Exit")
    choice = input("Choose an option (1/2/3): ")
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
