"""Expense analysis and monthly budget calculations."""
import json
from pathlib import Path
import pandas as pd
from tracker import load_expenses

BUDGET_FILE = Path(__file__).with_name("budgets.json")

def load_budgets():
    if BUDGET_FILE.exists():
        try:
            return json.loads(BUDGET_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {}

def save_budget(category, limit):
    budgets = load_budgets()
    budgets[category] = float(limit)
    BUDGET_FILE.write_text(json.dumps(budgets, indent=4), encoding="utf-8")

def monthly_expenses(month):
    df = load_expenses()
    if df.empty:
        return df
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df[df["date"].dt.strftime("%Y-%m") == month].copy()

def monthly_summary(month):
    df = monthly_expenses(month)
    if df.empty:
        return {"total": 0.0, "average_per_day": 0.0, "categories": pd.Series(dtype=float)}
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    total = float(df["amount"].sum())
    active_days = max(df["date"].dt.date.nunique(), 1)
    categories = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    return {"total": total, "average_per_day": total / active_days, "categories": categories}

def budget_status(month):
    summary = monthly_summary(month)
    budgets = load_budgets()
    spent = summary["categories"]
    results = []
    for category, limit in budgets.items():
        actual = float(spent.get(category, 0))
        remaining = float(limit) - actual
        results.append((category, float(limit), actual, remaining))
    return results
