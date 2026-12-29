from flask import Flask
from tabulate import tabulate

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
    print(tabulate(ROOMS, headers="keys", tablefmt="grid"))
    return("RT Tracker")
