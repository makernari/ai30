from pathlib import Path
from datetime import date

here = Path(__file__).parent
log = here / "fortune_log.txt"
sign = input("별자리: ")
with open(log, "a", encoding="utf-8") as f:
    f.write(f"{date.today()} {sign} 작은 행운이 찾아와요\n")

with open(log, encoding="utf-8") as f:
    lines = f.readlines()
print(f"기록 {len(lines)}줄")
for line in lines:
    print(line.strip())
