from flask import Flask

app = Flask(__name__)

ROOMS = [
    {"room": "201", "floor": 2, "status": "Dirty"},
    {"room": "202", "floor": 2, "status": "In progress"},
    {"room": "203", "floor": 2, "status": "Clean"},
    {"room": "301", "floor": 3, "status": "Inspected"},
    {"room": "302", "floor": 3, "status": "Dirty"},
]

@app.route("/")
def main():
    print(f"{'Room':<6} {'Floor':<7} {'Status':<12}")
    print("-" * 27)
    for r in ROOMS:
        print(f"{r['room']:<6} {r['floor']:<7} {r['status']:<12}")
    return("RT Tracker")
