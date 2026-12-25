class Fortune:
    def __init__(self, sign, message, lucky_color, lucky_number):
        self.sign = sign
        self.message = message
        self.lucky_color = lucky_color
        self.lucky_number = lucky_number

a = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
b = Fortune("사자자리", "오랜 친구에게 연락이 와요", "노랑", 1)
print(a.sign, a.lucky_number)
print(b.sign, b.lucky_number)
print(type(a))
