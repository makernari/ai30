class Fortune:
    def __init__(self, sign, message, lucky_color, lucky_number):
        self.sign = sign
        self.message = message
        self.lucky_color = lucky_color
        self.lucky_number = lucky_number

    def show(self):
        print(f"[{self.sign}] {self.message}")
        print(f"행운의 색 {self.lucky_color}, 숫자 {self.lucky_number}")

    def is_lucky(self, number):
        return number == self.lucky_number

a = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
a.show()
print(a.is_lucky(7), a.is_lucky(3))
