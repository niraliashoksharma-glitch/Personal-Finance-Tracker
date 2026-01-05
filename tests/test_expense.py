from finance_tracker.expense import Expense

def test_expense_creation():
    e = Expense("2025-01-01", 100, "Food", "Lunch")
    assert e.amount == 100
