import json

card = {"sign": "물병자리", "lucky_number": 7, "ok": True, "warning": None}
print(json.dumps(card))
print(json.dumps(card, ensure_ascii=False))
print(json.dumps(card, ensure_ascii=False, indent=2))
