import csv
import json
from tracker import Expense


def load_expenses(filename):
    expenses = []
    skipped_rows = 0

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                date = row["date"].strip()
                category = row["category"].strip().title()
                description = row["description"].strip()
                amount = float(row["amount"].strip())

                if not date or not category or not description or amount <= 0:
                    raise ValueError("Invalid expense data")

                expense = Expense(
                    date, category, description, amount
                )

                expenses.append(expense)

            except (ValueError, AttributeError, KeyError):
                skipped_rows += 1

    print("Skipped rows:", skipped_rows)

    return expenses


def save_expense(filename, expense):
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])


def export_report(filename, totals):
    with open(filename, "w") as file:
        json.dump(totals, file, indent=4)

    print("Report exported successfully!")
