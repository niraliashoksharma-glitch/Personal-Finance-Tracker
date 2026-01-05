from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import save_expenses
from finance_tracker.utils import input_non_empty

class FinanceTracker:
    def __init__(self):
        self.manager = ExpenseManager()

    def run(self):
        while True:
            print("\n1. Add Expense")
            print("2. View Expenses")
            print("0. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "0":
                save_expenses(self.manager.get_all_expenses())
                print("Data saved. Goodbye!")
                break
            else:
                print("Invalid choice")

    def add_expense(self):
        date = input_non_empty("Date (YYYY-MM-DD): ")
        amount = input_non_empty("Amount: ")
        category = input_non_empty("Category: ")
        description = input_non_empty("Description: ")

        expense = Expense(date, amount, category, description)
        self.manager.add_expense(expense)
        print("Expense added!")

    def view_expenses(self):
        for e in self.manager.get_all_expenses():
            print(e.to_dict())
