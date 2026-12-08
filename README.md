# Personal Expense & Monthly Budget Tracker

A beginner-friendly Python mini project for recording personal expenses, managing monthly category budgets, analyzing spending with Pandas, and generating charts with Matplotlib.

## Course Details
- **Course:** Python Programming
- **Program:** B.Tech – Artificial Intelligence and Data Science
- **Academic Year:** 2026–27
- **Project Type:** Mini Project
- **Interface:** Command-line menu
- **Storage:** CSV files and JSON budget settings

## Features
- Add, view, and delete expenses
- Record date, amount, category, payment mode, and description
- Set monthly budgets for spending categories
- Calculate monthly total and average spending per active day
- View category-wise spending and remaining budget
- Identify overspending
- Generate category, daily trend, and budget-vs-actual charts
- Start with a realistic sample dataset

## Technologies Used
- Python
- Pandas – data storage and analysis
- Matplotlib – data visualization
- CSV – expense data storage
- JSON – budget settings

## Project Structure
```text
personal_expense_budget_tracker/
├── app.py
├── tracker.py
├── analyzer.py
├── charts.py
├── sample_expenses.csv
├── expenses.csv
├── budgets.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution
1. Install Python 3.10 or later.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

5. Install required libraries:
   ```bash
   pip install -r requirements.txt
   ```
6. Copy the sample data into the active expense file if you want to start with sample records:
   ```bash
   copy sample_expenses.csv expenses.csv
   ```
   On macOS/Linux:
   ```bash
   cp sample_expenses.csv expenses.csv
   ```
7. Run the application:
   ```bash
   python app.py
   ```

## Menu Options
1. Add expense
2. View all expenses
3. Delete expense
4. Set category budget
5. Monthly summary and budget status
6. Generate charts
7. Exit

When asked for a month, use `YYYY-MM`, for example `2026-12`.

## Output
Charts are saved as PNG files in the `charts/` folder after choosing the chart option.

## Learning Outcomes
- Understand functions, modules, loops, conditional statements, and exception handling
- Read and write CSV and JSON files
- Use Pandas DataFrames and group-by operations
- Calculate totals, averages, and category summaries
- Create charts using Matplotlib
- Organize a Python project into reusable modules

## Future Scope
- Add a Streamlit web dashboard
- Use SQLite for database storage
- Add login and user profiles
- Add monthly PDF reports and downloadable summaries
- Add recurring expenses and savings goals

## Important Note
The included `sample_expenses.csv` is dummy demonstration data. It is not real financial information. The application writes user-entered records to `expenses.csv`.
