import csv
from pathlib import Path

here = Path(__file__).parent
with open(here / "history.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
signs = [row["sign"] for row in rows if row["sign"]]
print("기록", len(rows), "행, 별자리 종류", len(set(signs)))
