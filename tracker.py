
import db


class ExpenseTracker:

    def __init__(self):
        db.create_table()

    def add_expense(self, date, category, description, amount):
        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")

            db.add_expense(date, category, description, amount)
            print("Expense added successfully!")

        except ValueError as e:
            print(f"Error: {e}")

    def get_expenses(self):
        return db.get_all()

    def show_summary(self, month=None):
        totals = db.totals_by_category(month)

        if not totals:
            print("No expenses found.")
            return

        print("\nExpense Summary")
        print("----------------------")

        grand_total = 0

        for category, total in totals:
            print(f"{category}: Rs. {total:.2f}")
            grand_total += total

        print("----------------------")
        print(f"Total: Rs. {grand_total:.2f}")

    def import_csv(self, path):
        try:
            count = db.import_csv(path)
            print(f"Successfully imported {count} expenses.")

        except (FileNotFoundError, ValueError, OSError) as e:
            print(f"Import error: {e}")
