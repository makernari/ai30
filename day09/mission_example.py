card = {"sign": "사자자리", "message": "웃는 얼굴이 행운을 불러요",
        "lucky_color": "노랑", "lucky_number": 1}
card["date"] = "2027-01-09"
for key, value in card.items():
    print(f"{key}: {value}")
print(card.get("mood", "기분 정보 없음"))
