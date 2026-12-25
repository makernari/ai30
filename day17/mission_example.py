import json

card = {"nickname": "코비", "sign": "물병자리", "lucky_color": "파랑", "lucky_number": 7}
text = json.dumps(card, ensure_ascii=False)
print(text)
back = json.loads(text)
print(back == card, back["nickname"])
