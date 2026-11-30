import csv
import os
import re
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "users.csv")
DB_NAME = os.path.join(BASE_DIR, "users.db")

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)


def import_users(conn):
    added = 0
    skipped = 0

    with open(CSV_FILE, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or "name" not in reader.fieldnames or "email" not in reader.fieldnames:
            print("The CSV needs a header row: name,email")
            return 0, 0

        for line_number, row in enumerate(reader, start=2):  
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()

            # Skip bad rows instead of stopping the whole import
            if not name or not EMAIL_PATTERN.match(email):
                print(f"Line {line_number}: invalid data, skipping -> {row}")
                skipped += 1
                continue

            cursor = conn.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                (name, email),
            )

            if cursor.rowcount == 1:
                added += 1
            else:
                print(f"Line {line_number}: {email} already exists, skipping")
                skipped += 1

    conn.commit()
    return added, skipped


def show_users(conn):
    rows = conn.execute("SELECT id, name, email FROM users ORDER BY id").fetchall()

    print("\nUsers in the database:")
    print(f"{'ID':<4} {'Name':<20} Email")
    print("-" * 50)
    for user_id, name, email in rows:
        print(f"{user_id:<4} {name:<20} {email}")


def main():
    conn = sqlite3.connect(DB_NAME)
    create_table(conn)

    try:
        added, skipped = import_users(conn)
    except FileNotFoundError:
        print(f"Could not find {CSV_FILE}. Put users.csv next to main.py.")
        conn.close()
        return

    if added == 0 and skipped == 0:
        print("No data rows found. Is users.csv saved and does it have rows under the header?")
    else:
        print(f"Done. Added {added} users, skipped {skipped}.")

    show_users(conn)
    conn.close()


if __name__ == "__main__":
    main()