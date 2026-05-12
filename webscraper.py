import requests
import time

#Current Park ID is Magic KINDGOM
#TODO Update to select park ID
#PARK_ID Max = 118
PARK_ID = 6

URL = f"https://queue-times.com/parks/{PARK_ID}/queue_times.json"


def get_wait_times():
    data = requests.get(URL).json()

    rides = []

    for land in data["lands"]:
        for ride in land["rides"]:
            wait = ride["wait_time"]

            # skip "Meet" or any non-numeric wait times
            if not isinstance(wait, int):
                continue

            rides.append({
                "name": ride["name"],
                "wait": wait,
                "status": "OPEN" if ride["is_open"] else "CLOSED"
            })

    rides.sort(key=lambda x: x["name"])

    print("\nMagic Kingdom Wait Times\n")

    for r in rides:
        print(f"{r['name']}: {r['wait']} min ({r['status']})")


while True:
    get_wait_times()
    print("\nRefreshing in 15 minutes...\n")
    time.sleep(900)