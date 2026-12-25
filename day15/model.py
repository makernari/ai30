from pydantic import BaseModel

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int
    warning: str | None = None

data = {"sign": "물병자리", "message": "작은 도전이 큰 기쁨이 돼요",
        "lucky_color": "파랑", "lucky_number": "7"}
card = Fortune.model_validate(data)
print(card)
print(card.lucky_number + 1)
