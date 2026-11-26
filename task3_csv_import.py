"""Task 3: read users from a CSV and insert them into SQLite.

Assumptions: CSV has a header row with 'name' and 'email'. Email is unique,
so duplicates are skipped. Rows with a missing name or an invalid email
are rejected and counted.
"""
import csv
import sqlite3

CSV_FILE = "users.csv"
DB_FILE = "users.db"


def is_valid(row):
    name = (row.get("name") or "").strip()
    email = (row.get("email") or "").strip()
    return bool(name) and "@" in email and "." in email.split("@")[-1]


def main():
    with sqlite3.connect(DB_FILE) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )""")

        good, bad = [], 0
        with open(CSV_FILE, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if is_valid(row):
                    good.append((row["name"].strip(), row["email"].strip().lower()))
                else:
                    bad += 1

        before = conn.total_changes
        conn.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", good)
        inserted = conn.total_changes - before

        print(f"Inserted: {inserted}, duplicates skipped: {len(good) - inserted}, invalid rows: {bad}")
        for row in conn.execute("SELECT id, name, email FROM users"):
            print(row)


if __name__ == "__main__":
    main()
