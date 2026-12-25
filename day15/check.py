from pydantic import BaseModel, ValidationError

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int

answers = [
    {"sign": "양자리", "message": "새 출발에 좋은 날", "lucky_color": "빨강", "lucky_number": 3},
    {"sign": "게자리", "message": "집에서 쉬어요", "lucky_color": "초록", "lucky_number": "많이"},
    {"sign": "사자자리", "message": "박수 받을 일이 생겨요", "lucky_number": 1},
]
for answer in answers:
    try:
        card = Fortune.model_validate(answer)
        print("통과:", card.sign, card.lucky_number)
    except ValidationError as e:
        print("탈락:", answer["sign"], e.error_count(), "곳이 잘못됨")
