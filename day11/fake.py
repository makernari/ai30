def make_fortune(nickname, sign):
    return {
        "nickname": nickname,
        "sign": sign,
        "message": f"{sign}에게 작은 행운이 찾아와요",
        "lucky_color": "파랑",
        "lucky_number": len(sign) + 3,
    }

card = make_fortune("코비", "물병자리")
print(card["message"])
print(f"행운의 숫자: {card['lucky_number']}")

for sign in ["양자리", "사자자리", "물고기자리"]:
    print(make_fortune("모모", sign)["message"])
