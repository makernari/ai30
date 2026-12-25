def ask_score():
    while True:
        try:
            score = int(input("기분 점수(1~10): "))
            if not 1 <= score <= 10:
                raise ValueError("1부터 10까지만 돼요")
            return score
        except ValueError as e:
            print("다시! →", e)

print("점수:", ask_score())
