import csv
from pathlib import Path

path = Path(__file__).parent / "history.csv"
with open(path, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row)
