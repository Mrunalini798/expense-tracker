import csv
from datetime import date

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    today = date.today()
    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, amount, category, today])
    print("Expense added!\n")

def view_expenses():
    print("\nAll Expenses:")
    with open("expenses.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(f"Name: {row[0]}, Amount: {row[1]}, Category: {row[2]}, Date: {row[3]}")
    print()

def main():
    while True:
        print("1. Add Expense\n2. View Expenses\n3. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()