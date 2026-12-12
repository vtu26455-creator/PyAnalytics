from tracker import Expense, ExpenseTracker
from storage import load_expenses, save_expense, export_report

tracker = ExpenseTracker()

expenses = load_expenses("expenses.csv")

for expense in expenses:
    tracker.add_expense(expense)


def add_new_expense():
    print("\n===== Add New Expense =====")

    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category: ").strip().title()
    description = input("Enter description: ").strip()

    try:
        amount = float(input("Enter amount: ").strip())

        if not date or not category or not description or amount <= 0:
            print("Invalid expense details!")
            return

        expense = Expense(date, category, description, amount)

        tracker.add_expense(expense)
        save_expense("expenses.csv", expense)

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


def show_expenses():
    print("\n===== All Expenses =====")
    tracker.show_expenses()



def search_expenses():
    keyword = input("Enter description keyword: ").strip()

    if not keyword:
        print("Please enter a keyword!")
        return

    results = tracker.search_expenses(keyword)

    if results:
        print("\n===== Search Results =====")

        for expense in results:
            print(expense)

    else:
        print("No matching expenses found!")


def export_expense_report():
    totals = tracker.category_totals()

    export_report("report.json", totals)


while True:
    print("1. Show Expenses")
    print("2. Add Expense")
    print("3. Search Expenses")
    print("4. Export Report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_expenses()

    elif choice == "2":
        add_new_expense()

    elif choice == "3":
        search_expenses()

    elif choice == "4":
        export_expense_report()


    elif choice == "5":
        print("Thank you for using PyAnalytics!")
        break