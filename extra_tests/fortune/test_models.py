import pytest
from pydantic import ValidationError
from models import Fortune

GOOD = {"message": "작은 도전이 큰 기쁨이 돼요", "lucky_color": "파랑", "lucky_number": 7}

def test_good_answer():
    card = Fortune.model_validate(GOOD)
    assert card.lucky_number == 7

def test_missing_color():
    answer = {"message": "좋은 날", "lucky_number": 7}
    with pytest.raises(ValidationError):
        Fortune.model_validate(answer)

def test_number_is_word():
    answer = {**GOOD, "lucky_number": "많이"}
    with pytest.raises(ValidationError):
        Fortune.model_validate(answer)

def test_number_too_big():
    answer = {**GOOD, "lucky_number": 777}
    with pytest.raises(ValidationError):
        Fortune.model_validate(answer)
