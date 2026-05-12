import sqlite3
from tabulate import tabulate  # optional but nice formatting

DB_NAME = "data/ride_data.db"  # adjust if needed


def print_all_data():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("SELECT * FROM waits ORDER BY timestamp ASC")
    rows = c.fetchall()

    conn.close()

    if not rows:
        print("No data found in database.")
        return

    headers = ["id", "timestamp", "ride_name", "wait", "status"]

    print(tabulate(rows, headers=headers, tablefmt="grid"))


if __name__ == "__main__":
    print_all_data()