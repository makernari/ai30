nickname = input("별명: ")
sign = input("별자리: ")
fortune = {
    "sign": sign,
    "message": "작은 도전이 큰 기쁨이 돼요",
    "lucky_color": "파랑",
    "lucky_number": 7,
}
print(f"{nickname}님의 오늘 운세 ({fortune['sign']})")
print(fortune["message"])
print(f"행운의 색: {fortune['lucky_color']}")
print(f"행운의 숫자: {fortune['lucky_number']}")
print(fortune.get("warning", "재미로 보는 운세예요"))
