import json
from pathlib import Path

path = Path(__file__).parent / "fortunes.json"
with open(path, encoding="utf-8") as f:
    cards = json.load(f)
print(type(cards), len(cards))
for card in cards:
    print(f"{card['sign']}: {card['message']} ({card['lucky_number']})")
