"""Expense and monthly budget operations."""
from datetime import date
from math import isfinite
from uuid import uuid4
from storage import load_data, save_data


def _positive_amount(amount):
    try:
        amount = float(amount)
    except (TypeError, ValueError):
        raise ValueError("Amount must be a valid number.")
    if not isfinite(amount):
        raise ValueError("Amount must be a valid number.")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return round(amount, 2)


def add_expense(username, amount, category, note=""):
    amount = _positive_amount(amount)
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category cannot be empty.")
    if not isinstance(note, str):
        note = "" if note is None else str(note)
    data = load_data()
    expense = {
        "id": uuid4().hex[:8],
        "date": date.today().isoformat(),
        "amount": amount,
        "category": category.strip(),
        "note": note.strip()
    }
    data["expenses"].setdefault(username, []).append(expense)
    save_data(data)
    return expense

def view_expenses(username):
    return load_data()["expenses"].get(username, [])

def delete_expense(username, expense_id):
    data = load_data()
    items = data["expenses"].get(username, [])
    remaining = [item for item in items if item["id"] != expense_id]
    if len(remaining) == len(items):
        return False
    data["expenses"][username] = remaining
    save_data(data)
    return True

def set_budget(username, amount, month=None):
    try:
        amount = float(amount)
    except (TypeError, ValueError):
        raise ValueError("Budget must be a valid number.")
    if not isfinite(amount):
        raise ValueError("Budget must be a valid number.")
    if amount < 0:
        raise ValueError("Budget cannot be negative.")
    amount = round(amount, 2)
    month = month or date.today().strftime("%Y-%m")
    data = load_data()
    data["budgets"].setdefault(username, {})[month] = amount
    save_data(data)

def monthly_summary(username, month=None):
    month = month or date.today().strftime("%Y-%m")
    data = load_data()
    expenses = data["expenses"].get(username, [])
    total = sum(
        item["amount"] for item in expenses
        if item["date"].startswith(month)
    )
    budget = data["budgets"].get(username, {}).get(month, 0.0)
    return {
        "month": month,
        "total": round(total, 2),
        "budget": round(budget, 2),
        "remaining": round(budget - total, 2)
    }
