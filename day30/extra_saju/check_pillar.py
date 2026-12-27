from datetime import date

from pillar import pillar

# 한국천문연구원 2028년 달력 자료에 나온 음력 초하루 열세 날짜와 그날의 일진
ANSWERS = {
    date(2028, 1, 27): "신해",
    date(2028, 2, 25): "경진",
    date(2028, 3, 26): "경술",
    date(2028, 4, 25): "경진",
    date(2028, 5, 24): "기유",
    date(2028, 6, 23): "기묘",
    date(2028, 7, 22): "무신",
    date(2028, 8, 20): "정축",
    date(2028, 9, 19): "정미",
    date(2028, 10, 18): "병자",
    date(2028, 11, 16): "을사",
    date(2028, 12, 16): "을해",
    date(2029, 1, 15): "을사",
}

right = 0
for day, answer in ANSWERS.items():
    if pillar(day) == answer:
        right += 1
    else:
        print(day, "맞는 일주", answer, "계산", pillar(day))
print(f"{len(ANSWERS)}개 중 {right}개 맞음")
