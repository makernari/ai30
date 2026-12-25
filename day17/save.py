import json
from pathlib import Path

cards = [
    {"sign": "양자리", "message": "새 출발에 좋은 날", "lucky_color": "빨강", "lucky_number": 3},
    {"sign": "물병자리", "message": "작은 도전이 큰 기쁨이 돼요", "lucky_color": "파랑", "lucky_number": 7},
]
path = Path(__file__).parent / "fortunes.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(cards, f, ensure_ascii=False, indent=2)
print("저장:", path.name)
