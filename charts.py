"""Create and export expense charts."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from analyzer import monthly_expenses, load_budgets

OUTPUT_DIR = Path(__file__).with_name("charts")
OUTPUT_DIR.mkdir(exist_ok=True)

def create_charts(month):
    df = monthly_expenses(month)
    if df.empty:
        print("No expenses found for this month.")
        return
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)

    category_totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    category_totals.plot(kind="bar", title=f"Category-wise Spending - {month}")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / f"{month}_category_spending.png")
    plt.close()

    daily = df.groupby("date")["amount"].sum()
    plt.figure(figsize=(9, 5))
    daily.plot(kind="line", marker="o", title=f"Daily Spending Trend - {month}")
    plt.ylabel("Amount")
    plt.xlabel("Date")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / f"{month}_daily_trend.png")
    plt.close()

    budgets = load_budgets()
    if budgets:
        actual = category_totals
        categories = sorted(set(budgets) | set(actual.index))
        comparison = pd.DataFrame({
            "Budget": [budgets.get(c, 0) for c in categories],
            "Actual": [actual.get(c, 0) for c in categories]
        }, index=categories)
        comparison.plot(kind="bar", figsize=(9, 5), title=f"Budget vs Actual - {month}")
        plt.ylabel("Amount")
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / f"{month}_budget_vs_actual.png")
        plt.close()

    print(f"Charts saved in: {OUTPUT_DIR}")
