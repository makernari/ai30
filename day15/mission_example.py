from pydantic import BaseModel, ValidationError

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int
    warning: str | None = None

for answer in [
    {"sign": "물병자리", "message": "웃을 일이 생겨요", "lucky_color": "파랑", "lucky_number": 7},
    {"sign": "물고기자리", "message": "쉬어 가요", "lucky_color": "보라", "lucky_number": "칠"},
]:
    try:
        card = Fortune.model_validate(answer)
        print("통과:", card.sign, card.warning)
    except ValidationError as e:
        print("탈락:", e.errors()[0]["loc"], e.errors()[0]["type"])
