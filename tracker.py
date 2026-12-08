"""CSV storage and expense-management functions."""
from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).with_name("expenses.csv")
COLUMNS = ["id", "date", "amount", "category", "payment_mode", "description"]

def load_expenses():
    if not DATA_FILE.exists():
        return pd.DataFrame(columns=COLUMNS)
    try:
        df = pd.read_csv(DATA_FILE)
        for col in COLUMNS:
            if col not in df.columns:
                df[col] = ""
        return df[COLUMNS]
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=COLUMNS)

def save_expenses(df):
    df.to_csv(DATA_FILE, index=False)

def add_expense(date, amount, category, payment_mode, description=""):
    df = load_expenses()
    new_id = int(pd.to_numeric(df["id"], errors="coerce").max()) + 1 if not df.empty else 1
    row = {"id": new_id, "date": date, "amount": float(amount),
           "category": category, "payment_mode": payment_mode,
           "description": description}
    df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    save_expenses(df)
    return new_id

def delete_expense(expense_id):
    df = load_expenses()
    updated = df[pd.to_numeric(df["id"], errors="coerce") != int(expense_id)]
    if len(updated) == len(df):
        return False
    save_expenses(updated)
    return True
