class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return f"{self.date} | {self.category} | {self.description} | Rs.{self.amount}"


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def show_expenses(self):
        for expense in self.expenses:
            print(expense)

    
    def search_expenses(self, keyword):
        results = []

        for expense in self.expenses:
            if keyword.lower() in expense.description.lower(): 
                 results.append(expense)

        return results
    
    def category_totals(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category

            if category in totals:
                totals[category] += expense.amount
            else:
                totals[category] = expense.amount

        return totals

