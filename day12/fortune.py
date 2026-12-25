SIGNS = ["양자리", "황소자리", "쌍둥이자리", "게자리", "사자자리", "처녀자리",
         "천칭자리", "전갈자리", "궁수자리", "염소자리", "물병자리", "물고기자리"]

def make_fortune(nickname, sign):
    return {
        "nickname": nickname,
        "sign": sign,
        "message": f"{sign}에게 작은 행운이 찾아와요",
        "lucky_color": "파랑",
        "lucky_number": len(sign) + 3,
    }

print("fortune.py의 __name__:", __name__)

if __name__ == "__main__":
    print(make_fortune("시험", "양자리"))
