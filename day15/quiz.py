from pydantic import BaseModel

class Lucky(BaseModel):
    number: int

print(Lucky.model_validate({"number": "12"}).number + 1)
