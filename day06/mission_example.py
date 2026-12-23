nickname = input("별명: ")
sign = input("별자리: ")
score = int(input("기분 점수(1~10): "))
print(f"{nickname}님의 별자리: {sign}")
if score >= 8:
    print("오늘은 행운이 가득해요!")
elif score >= 5:
    print("오늘은 차분하게 좋은 하루예요.")
else:
    print("오늘은 나에게 쉼을 선물해요.")
