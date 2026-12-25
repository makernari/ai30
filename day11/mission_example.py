def pick_color(score):
    colors = ["빨강", "주황", "노랑", "초록", "파랑"]
    return colors[score % len(colors)]

def make_fortune(nickname, sign, score=5):
    return {
        "nickname": nickname,
        "sign": sign,
        "message": f"{nickname}님, {sign}에게 웃을 일이 생겨요",
        "lucky_color": pick_color(score),
        "lucky_number": score + len(sign),
    }

card = make_fortune("코비", "물병자리", 9)
print(card)
print(make_fortune("모모", "양자리")["lucky_color"])
