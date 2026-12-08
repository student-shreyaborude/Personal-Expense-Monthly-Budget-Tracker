# Mini Project Report
## Personal Expense & Monthly Budget Tracker

### 1. Introduction
The Personal Expense & Monthly Budget Tracker is a Python-based application designed to help users record daily expenses and monitor their monthly budgets. It organizes spending into categories and presents useful summaries and charts.

### 2. Problem Statement
Students and individuals often find it difficult to track small daily expenses. Without organized records, it becomes difficult to understand spending habits or identify overspending. This project provides a simple digital solution.

### 3. Objectives
- Record and maintain daily expense details.
- Classify expenses by category and payment mode.
- Set monthly budgets for categories.
- Calculate total and average spending.
- Compare actual spending with budget limits.
- Visualize spending patterns through charts.

### 4. Software and Libraries
- Python 3
- Pandas
- Matplotlib
- CSV and JSON file formats
- Visual Studio Code or Jupyter Notebook

### 5. Modules
- `app.py`: Main menu and user interaction.
- `tracker.py`: Add, load, save, and delete expense records.
- `analyzer.py`: Monthly summaries and budget calculations.
- `charts.py`: Spending visualization and PNG export.

### 6. Working
The user selects an option from the menu. Expense details are validated and stored in a CSV file. Pandas reads the records and calculates monthly and category-wise totals. Budget settings are stored in JSON. Matplotlib generates charts from the selected month's data.

### 7. Algorithm
1. Start the application.
2. Display the main menu.
3. Accept the user's choice.
4. If the choice is Add, validate and save expense details.
5. If the choice is View or Delete, perform the selected record operation.
6. If the choice is Budget, save the category budget.
7. If the choice is Summary, calculate monthly totals and budget status.
8. If the choice is Charts, generate and save charts.
9. Repeat until the user selects Exit.
10. Stop.

### 8. Flowchart
```text
          +------------------+
          |      START       |
          +------------------+
                   |
          +------------------+
          | Display Main Menu|
          +------------------+
                   |
          +------------------+
          |  Enter a Choice  |
          +------------------+
                   |
       +-----------+-----------+
       |           |           |
    Add/View    Budget/      Exit
    /Delete     Summary/       |
       |         Charts        |
       |           |           |
       +-----------+           |
                   |           |
          +------------------+ |
          | Perform Selected| |
          |     Operation   | |
          +------------------+ |
                   |           |
          +------------------+ |
          | Return to Menu   | |
          +------------------+ |
                   |           |
                   +----(loop) |
                               |
                      +------------------+
                      |       STOP       |
                      +------------------+
```

### 9. Conclusion
The project demonstrates how Python can be used to solve a practical expense-management problem. It combines file handling, modular programming, Pandas data analysis, and Matplotlib visualization. It can be extended into a web-based application in the future.
