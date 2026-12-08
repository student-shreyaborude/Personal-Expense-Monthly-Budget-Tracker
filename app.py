"""Main menu for Personal Expense & Monthly Budget Tracker."""
from datetime import date
import pandas as pd
from tracker import load_expenses, add_expense, delete_expense
from analyzer import monthly_summary, save_budget, budget_status
from charts import create_charts

CATEGORIES = ["Food", "Travel", "Hostel/Rent", "Books", "Misc"]
PAYMENT_MODES = ["Cash", "UPI", "Card", "Net Banking"]

def ask_month():
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        pd.Period(month, freq="M")
        return month
    except Exception:
        print("Invalid month. Example: 2026-12")
        return None

def show_expenses():
    df = load_expenses()
    if df.empty:
        print("No expenses recorded yet.")
    else:
        print(df.to_string(index=False))

def main():
    while True:
        print("\\n===== PERSONAL EXPENSE & MONTHLY BUDGET TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Delete expense")
        print("4. Set category budget")
        print("5. Monthly summary and budget status")
        print("6. Generate charts")
        print("7. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                date_text = input(f"Date (YYYY-MM-DD, default {date.today()}): ").strip() or str(date.today())
                parsed = pd.to_datetime(date_text, errors="raise")
                amount = float(input("Amount: "))
                if amount <= 0:
                    raise ValueError("Amount must be greater than zero.")
                print("Categories:", ", ".join(CATEGORIES))
                category = input("Category: ").strip().title()
                if category not in CATEGORIES:
                    raise ValueError("Choose a category from the list.")
                print("Payment modes:", ", ".join(PAYMENT_MODES))
                payment = input("Payment mode: ").strip().title()
                if payment not in PAYMENT_MODES:
                    raise ValueError("Choose a payment mode from the list.")
                description = input("Description (optional): ").strip()
                expense_id = add_expense(parsed.strftime("%Y-%m-%d"), amount, category, payment, description)
                print(f"Expense added successfully. ID: {expense_id}")
            except (ValueError, TypeError) as error:
                print("Invalid input:", error)

        elif choice == "2":
            show_expenses()

        elif choice == "3":
            try:
                expense_id = int(input("Enter expense ID to delete: "))
                print("Expense deleted." if delete_expense(expense_id) else "Expense ID not found.")
            except ValueError:
                print("Please enter a valid numeric ID.")

        elif choice == "4":
            print("Categories:", ", ".join(CATEGORIES))
            category = input("Category: ").strip().title()
            try:
                limit = float(input("Monthly budget amount: "))
                if category not in CATEGORIES or limit <= 0:
                    raise ValueError("Enter a valid category and positive budget.")
                save_budget(category, limit)
                print("Budget saved.")
            except ValueError as error:
                print("Invalid input:", error)

        elif choice == "5":
            month = ask_month()
            if month:
                summary = monthly_summary(month)
                print(f"\\nTotal spending: {summary['total']:.2f}")
                print(f"Average per active day: {summary['average_per_day']:.2f}")
                print("\\nCategory-wise spending:")
                print(summary["categories"].to_string() if not summary["categories"].empty else "No data")
                print("\\nBudget status (Category | Limit | Spent | Remaining):")
                statuses = budget_status(month)
                if statuses:
                    for category, limit, spent, remaining in statuses:
                        status = "OVER BUDGET" if remaining < 0 else "Within budget"
                        print(f"{category}: {limit:.2f} | {spent:.2f} | {remaining:.2f} | {status}")
                else:
                    print("No budgets set yet.")

        elif choice == "6":
            month = ask_month()
            if month:
                create_charts(month)

        elif choice == "7":
            print("Thank you for using the Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select 1 to 7.")

if __name__ == "__main__":
    main()
