import csv
from pathlib import Path

rows = [
    ["date", "nickname", "sign", "lucky_number"],
    ["2026-12-21", "코비", "물병자리", "7"],
    ["2026-12-22", "모모", "사자자리", "1"],
    ["2026-12-23", "보리", "", "5"],
    ["2026-12-24", "코비", "물병자리", "칠"],
    ["2026-12-25", "하루", "양자리", "3"],
]
path = Path(__file__).parent / "history.csv"
with open(path, "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(rows)
print("만들었어요:", path.name, len(rows) - 1, "행")
