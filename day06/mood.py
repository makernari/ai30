score = int(input("오늘 기분 점수(1~10): "))
if score >= 8:
    print("최고의 하루가 될 거예요!")
elif score >= 5:
    print("무난하고 편안한 하루예요.")
else:
    print("오늘은 푹 쉬어 가요.")
print("점수:", score)
