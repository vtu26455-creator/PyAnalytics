
import sqlite3
import csv
from pathlib import Path

DB_NAME = "expenses.db"


def connect_db():
    """Connect to SQLite database."""
    return sqlite3.connect(DB_NAME)



def create_table():
    """Create expenses table if it doesn't exist."""
    conn = connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL
            )
        """)

        conn.commit()

    finally:
        conn.close()


def add_expense(date, category, description, amount):
    """Insert a new expense into database."""
    conn = connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

        conn.commit()

    finally:
        conn.close()


def get_all():
    """Get all expenses."""
    conn = connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM expenses
        """)

        return cursor.fetchall()

    finally:
        conn.close()


def totals_by_category(month=None):
    """Calculate total expenses by category."""
    conn = connect_db()

    try:
        cursor = conn.cursor()

        if month:
            cursor.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
            """, (month + "%",))

        else:
            cursor.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
            """)

        return cursor.fetchall()

    finally:
        conn.close()



def import_csv(path):
    """Import CSV expenses without duplicates."""
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    required_columns = {"date", "category", "description", "amount"}
    imported = 0
    skipped = 0

    conn = connect_db()

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                raise ValueError("CSV file has missing or incorrect columns.")

            cursor = conn.cursor()

            for row in reader:
                try:
                    date = row["date"].strip()
                    category = row["category"].strip().capitalize()
                    description = row["description"].strip()
                    amount = float(row["amount"])

                    if not date or not category or not description or amount <= 0:
                        skipped += 1
                        continue

                    cursor.execute("""
                        SELECT id FROM expenses
                        WHERE date = ? AND category = ?
                        AND description = ? AND amount = ?
                    """, (date, category, description, amount))

                    if cursor.fetchone():
                        skipped += 1
                        continue

                    cursor.execute("""
                        INSERT INTO expenses
                        (date, category, description, amount)
                        VALUES (?, ?, ?, ?)
                    """, (date, category, description, amount))

                    imported += 1

                except (ValueError, TypeError):
                    skipped += 1

            conn.commit()

    finally:
        conn.close()

    print(f"Imported: {imported}, Skipped: {skipped}")
    return imported
