from dataclasses import dataclass

@dataclass
class Fortune:
    nickname: str
    sign: str
    lucky_number: int

    def show(self):
        print(f"{self.nickname}님({self.sign})의 행운의 숫자는 {self.lucky_number}")

for card in [Fortune("코비", "물병자리", 7), Fortune("모모", "양자리", 3)]:
    card.show()
