from pydantic import BaseModel, Field

SIGNS = ["양자리", "황소자리", "쌍둥이자리", "게자리", "사자자리", "처녀자리",
         "천칭자리", "전갈자리", "궁수자리", "염소자리", "물병자리", "물고기자리"]

class Fortune(BaseModel):
    message: str = Field(min_length=1)
    lucky_color: str = Field(min_length=1)
    lucky_number: int = Field(ge=1, le=99)
