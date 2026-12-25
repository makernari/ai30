import json

text = '{"sign": "물병자리", "lucky_number": 7}'
data = json.loads(text)
print(type(text), type(data))
print(data["lucky_number"] + 1)
