import csv
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"
FIELDS = ["date", "nickname", "sign", "message", "lucky_color", "lucky_number"]

def save(record, folder=DATA):
    folder = Path(folder)
    folder.mkdir(exist_ok=True)

    day_file = folder / f"{record['date']}.json"
    if day_file.exists():
        with open(day_file, encoding="utf-8") as f:
            records = json.load(f)
    else:
        records = []
    records.append(record)
    with open(day_file, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    csv_file = folder / "history.csv"
    is_new = not csv_file.exists()
    with open(csv_file, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow(record)
    return len(records)
