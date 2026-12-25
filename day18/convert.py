import csv
import json
from pathlib import Path
from pydantic import BaseModel, Field, ValidationError

class Record(BaseModel):
    date: str
    nickname: str
    sign: str = Field(min_length=1)
    lucky_number: int

here = Path(__file__).parent
good, bad = [], []
with open(here / "history.csv", encoding="utf-8", newline="") as f:
    for line_no, row in enumerate(csv.DictReader(f), start=2):
        try:
            good.append(Record.model_validate(row).model_dump())
        except ValidationError as e:
            bad.append({"line": line_no, **row, "error": e.errors()[0]["msg"]})

with open(here / "history.json", "w", encoding="utf-8") as f:
    json.dump(good, f, ensure_ascii=False, indent=2)
with open(here / "bad_rows.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["line", "date", "nickname", "sign", "lucky_number", "error"])
    writer.writeheader()
    writer.writerows(bad)
print(f"좋은 행 {len(good)}개 → history.json")
print(f"잘못된 행 {len(bad)}개 → bad_rows.csv")
for b in bad:
    print(f"  {b['line']}번째 줄: {b['error']}")
