import json
from datetime import date
from pathlib import Path

path = Path(__file__).parent / "history.json"
if path.exists():
    with open(path, encoding="utf-8") as f:
        history = json.load(f)
else:
    history = []

sign = input("별자리: ")
history.append({"date": str(date.today()), "sign": sign, "lucky_number": len(sign) + 3})
with open(path, "w", encoding="utf-8") as f:
    json.dump(history, f, ensure_ascii=False, indent=2)
print(f"기록 {len(history)}개, 마지막: {history[-1]}")
