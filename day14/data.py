from dataclasses import dataclass

@dataclass
class Fortune:
    sign: str
    message: str
    lucky_color: str
    lucky_number: int

a = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
b = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
print(a)
print(a == b)
