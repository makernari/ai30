cards = [
    {"sign": "양자리", "color": "빨강", "number": 3},
    {"sign": "물병자리", "color": "파랑", "number": 7},
    {"sign": "사자자리", "color": "노랑", "number": 1},
]
print(len(cards))
print(cards[1]["sign"])
for card in cards:
    print(f"{card['sign']}: 행운의 색 {card['color']}, 숫자 {card['number']}")
