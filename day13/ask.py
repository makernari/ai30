SIGNS = ["양자리", "황소자리", "쌍둥이자리", "게자리", "사자자리", "처녀자리",
         "천칭자리", "전갈자리", "궁수자리", "염소자리", "물병자리", "물고기자리"]

def check_sign(sign):
    if sign not in SIGNS:
        raise ValueError(f"모르는 별자리: {sign}")
    return sign

while True:
    try:
        sign = check_sign(input("별자리: ").strip())
        number = int(input("행운의 숫자(1~9): "))
        break
    except ValueError as e:
        print("다시 입력해 주세요 →", e)

print(f"{sign}, 행운의 숫자 {number}")
