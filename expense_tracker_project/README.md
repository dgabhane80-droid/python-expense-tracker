# Python Expense Tracker

A menu-driven command-line expense tracker built with Python. It stores expenses in a CSV file, reloads saved entries at startup, calculates category/month totals, and imports a messy CSV while explaining rejected rows.

## Features

- Add expenses with date, category, amount, and note.
- Save each entry to `expenses.csv` using Python's built-in `csv` module.
- Load previous entries automatically when the program starts.
- View all saved expenses.
- Calculate totals by category and by month.
- Import `messy_expenses.csv`; validate rows, skip invalid data, and report the line number and reason.
- Uses only the Python standard library.

## Requirements

- Python 3.8 or newer
- No external packages required

## Run the project

1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

   ```bash
   python expense_tracker.py
   ```

4. Choose an option from the menu. The default data file is `expenses.csv`.

## Menu

![Expense tracker menu](screenshots/menu.png)

## Example totals

![Expense totals](screenshots/totals.png)

## CSV format

The application expects these columns in this order (header names are checked during import):

```csv
date,category,amount,note
2026-12-20,Food,180.00,Lunch
2026-12-21,Travel,75.00,Bus
```

`expenses.csv` is the clean sample data file. `messy_expenses.csv` is an intentionally imperfect import file containing examples of invalid dates, missing categories, invalid/negative amounts, and an extra column. Select menu option **5** to test the importer.

## Import validation

The importer accepts only:
- A date in `YYYY-MM-DD` format
- A non-empty category
- A numeric amount greater than zero

Rows with invalid data are skipped. The program prints each skipped line and its reason, then prints a count grouped by reason. It also stops if required CSV headers are missing.

## Project structure

```text
expense-tracker/
├── expense_tracker.py
├── expenses.csv
├── messy_expenses.csv
├── README.md
└── screenshots/
    ├── menu.png
    └── totals.png
```

## Concepts demonstrated

File handling, CSV reading/writing, lists, dictionaries, functions, loops, conditional statements, input validation, and exception handling.

## Author

Add your name and course details here before submitting.
