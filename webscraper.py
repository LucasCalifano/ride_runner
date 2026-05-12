import requests
import time
import sqlite3
import os
from datetime import datetime, timezone

PARK_ID = 6
URL = f"https://queue-times.com/parks/{PARK_ID}/queue_times.json"

DB_NAME = os.path.join("data", "ride_data.db")


# ----------------------------
# INIT DATABASE
# ----------------------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS waits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            ride_name TEXT,
            wait INTEGER,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


# ----------------------------
# SCRAPE DATA
# ----------------------------
def get_wait_times():
    data = requests.get(URL).json()

    rides = []

    for land in data["lands"]:
        for ride in land["rides"]:
            wait = ride["wait_time"]

            if not isinstance(wait, int):
                continue

            rides.append({
                "name": ride["name"],
                "wait": wait,
                "status": "OPEN" if ride["is_open"] else "CLOSED"
            })

    return rides


# ----------------------------
# SAVE SNAPSHOT TO DB
# ----------------------------
def save_to_db(rides):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    timestamp = datetime.now(timezone.utc).isoformat()

    for r in rides:
        c.execute("""
            INSERT INTO waits (timestamp, ride_name, wait, status)
            VALUES (?, ?, ?, ?)
        """, (timestamp, r["name"], r["wait"], r["status"]))

    conn.commit()
    conn.close()


# ----------------------------
# MAIN LOOP
# ----------------------------
def run_scraper():
    os.makedirs("data", exist_ok=True)
    init_db()

    while True:
        rides = get_wait_times()
        save_to_db(rides)

        print(f"Saved snapshot at {datetime.now(timezone.utc).isoformat()}")
        time.sleep(900)  # 15 minutes


if __name__ == "__main__":
    run_scraper()