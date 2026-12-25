from pathlib import Path

path = Path("day16") / "today.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write("물병자리: 작은 도전이 큰 기쁨이 돼요\n")
print("저장했어요:", path)
