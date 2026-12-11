
import csv

def load_expenses(path):
    with open(path, 'r', newline='', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)

        expenses = []

        for row in reader:
            row['amount'] = float(row['amount'])
            expenses.append(row)

        return expenses


def total_spent(expenses):
    total = 0

    for expense in expenses:
        total = total + expense['amount']

    return total


data = load_expenses('data/expenses.csv')



def totals_by_category(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense['category']
        amount = expense['amount']

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals




def biggest_expense(expenses):
    biggest = expenses[0]

    for expense in expenses:
        if expense['amount'] > biggest['amount']:
            biggest = expense

    return biggest


def show_all_expenses(expenses):
    print("\n{:<12} {:<12} {:<18} {:>10}".format(
        "DATE", "CATEGORY", "DESCRIPTION", "AMOUNT"
    ))

    print("-" * 56)

    for expense in expenses:
        print("{:<12} {:<12} {:<18} {:>10.2f}".format(
            expense['date'],
            expense['category'],
            expense['description'],
            expense['amount']
        ))




def main():
    expenses = load_expenses('data/expenses.csv')

    while True:
        print("\n===== PyAnalytics Expense Tracker =====")
        print("1. Show All Expenses")
        print("2. Show Category-wise Expenses")
        print("3. Show Biggest Expense")
        print("4. Show Total Expenses")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            show_all_expenses(expenses)
                

        elif choice == '2':
            category_totals = totals_by_category(expenses)

            print("\nCATEGORY-WISE EXPENSES")
            print("-" * 35)
            print("{:<18} {:>12}".format("CATEGORY", "AMOUNT"))
            print("-" * 35)

            for category, amount in category_totals.items():
                print("{:<18} ₹{:>11.2f}".format(category, amount))

            print("-" * 35)


        elif choice == '3':
            biggest = biggest_expense(expenses)


            print("\nBIGGEST EXPENSE")
            print("-" * 35)
            print("Date       :", biggest['date'])
            print("Category   :", biggest['category'])
            print("Description:", biggest['description'])
            print("Amount     : ₹{:.2f}".format(biggest['amount']))
            print("-" * 35)

        elif choice == '4':
             total = total_spent(expenses)

             print("\nTOTAL EXPENSES")
             print("-" * 35)
             print("Number of Records:", len(expenses))
             print("Total Amount     : ₹{:.2f}".format(total))
             print("-" * 35)

        elif choice == '5':
            print("Thank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice! Please try again.")


main()
