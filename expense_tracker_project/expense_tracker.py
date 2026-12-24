import csv
import os
from datetime import datetime

DATA_FILE = "expenses.csv"
MESSY_FILE = "messy_expenses.csv"
FIELDNAMES = ["date", "category", "amount", "note"]


def valid_expense(date_text, category, amount_text, note):
    """Validate one expense and return (record, error)."""
    try:
        datetime.strptime(date_text.strip(), "%Y-%m-%d")
    except (ValueError, AttributeError):
        return None, "invalid or missing date (expected YYYY-MM-DD)"

    if not category or not category.strip():
        return None, "missing category"

    try:
        amount = float(amount_text)
        if amount <= 0:
            return None, "amount must be greater than zero"
    except (ValueError, TypeError):
        return None, "amount is not a valid number"

    record = {
        "date": date_text.strip(),
        "category": category.strip().title(),
        "amount": f"{amount:.2f}",
        "note": (note or "").strip()
    }
    return record, None


def load_expenses():
    """Load saved entries when the program starts."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDNAMES).writeheader()
        return []

    expenses = []
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            record, error = valid_expense(
                row.get("date", ""), row.get("category", ""),
                row.get("amount", ""), row.get("note", "")
            )
            if record:
                expenses.append(record)
    return expenses


def save_expense(expense):
    """Append one validated expense to the CSV file."""
    file_exists = os.path.exists(DATA_FILE) and os.path.getsize(DATA_FILE) > 0
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense)


def add_expense(expenses):
    print("\n--- Add Expense ---")
    date_text = input("Date (YYYY-MM-DD): ").strip()
    category = input("Category: ").strip()
    amount_text = input("Amount: ").strip()
    note = input("Note: ").strip()

    record, error = valid_expense(date_text, category, amount_text, note)
    if error:
        print("Could not add expense:", error)
        return

    expenses.append(record)
    save_expense(record)
    print("Expense saved successfully.")


def show_expenses(expenses):
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"{'DATE':<12} {'CATEGORY':<16} {'AMOUNT':>10}  NOTE")
    print("-" * 62)
    for item in expenses:
        print(f"{item['date']:<12} {item['category']:<16} "
              f"{float(item['amount']):>10.2f}  {item['note']}")


def show_category_totals(expenses):
    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + float(item["amount"])

    print("\n--- Spending by Category ---")
    if not totals:
        print("No expenses to summarize.")
        return
    for category, total in sorted(totals.items()):
        print(f"{category:<18} Rs. {total:.2f}")
    print(f"{'TOTAL':<18} Rs. {sum(totals.values()):.2f}")


def show_monthly_totals(expenses):
    totals = {}
    for item in expenses:
        month = item["date"][:7]  # YYYY-MM
        totals[month] = totals.get(month, 0) + float(item["amount"])

    print("\n--- Spending by Month ---")
    if not totals:
        print("No expenses to summarize.")
        return
    for month, total in sorted(totals.items()):
        print(f"{month:<18} Rs. {total:.2f}")


def import_messy_file(expenses):
    """Import valid rows and report every skipped row and its reason."""
    path = input(f"CSV path [{MESSY_FILE}]: ").strip() or MESSY_FILE
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    imported = 0
    skipped = 0
    reasons = {}

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            required = set(FIELDNAMES)
            headers = set(reader.fieldnames or [])
            missing = required - headers
            if missing:
                print("Import stopped. Missing columns:", ", ".join(sorted(missing)))
                return

            for line_number, row in enumerate(reader, start=2):
                if None in row:  # extra values beyond the header columns
                    error = "too many columns"
                    skipped += 1
                    reasons[error] = reasons.get(error, 0) + 1
                    print(f"Skipped line {line_number}: {error}")
                    continue

                record, error = valid_expense(
                    row.get("date", ""), row.get("category", ""),
                    row.get("amount", ""), row.get("note", "")
                )
                if error:
                    skipped += 1
                    reasons[error] = reasons.get(error, 0) + 1
                    print(f"Skipped line {line_number}: {error}")
                    continue

                expenses.append(record)
                save_expense(record)
                imported += 1

    except (OSError, csv.Error) as error:
        print("Could not read CSV:", error)
        return

    print(f"\nImport complete: {imported} imported, {skipped} skipped.")
    if reasons:
        print("Skip reasons:")
        for reason, count in sorted(reasons.items()):
            print(f"  {reason}: {count}")


def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} saved expense(s).")

    while True:
        print("""
========== EXPENSE TRACKER ==========
1. Add expense
2. View all expenses
3. Totals by category
4. Totals by month
5. Import messy CSV
6. Exit
=====================================""")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_category_totals(expenses)
        elif choice == "4":
            show_monthly_totals(expenses)
        elif choice == "5":
            import_messy_file(expenses)
        elif choice == "6":
            print("Your expenses are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
