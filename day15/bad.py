from pydantic import BaseModel, ValidationError

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int

data = {"sign": "물병자리", "message": "작은 도전이 큰 기쁨이 돼요",
        "lucky_number": "행운"}
try:
    Fortune.model_validate(data)
except ValidationError as e:
    print(e)
