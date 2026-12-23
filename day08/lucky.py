colors = ["빨강", "주황", "노랑", "초록", "파랑"]
score = int(input("기분 점수(1~10): "))
index = score % len(colors)
print(f"오늘 행운의 색: {colors[index]}")
for color in colors:
    print("-", color)
