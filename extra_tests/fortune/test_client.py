import json
import httpx
import pytest
from client import ask_fortune

ANSWER = {"message": "좋은 하루예요", "lucky_color": "초록", "lucky_number": 3}
GOOD = {"steps": [{"type": "model_output",
                   "content": [{"type": "text", "text": json.dumps(ANSWER, ensure_ascii=False)}]}]}

def fake_client(responses):
    calls = []

    def handler(request):
        response = responses[len(calls)]
        calls.append(response.status_code)
        return response

    return httpx.Client(transport=httpx.MockTransport(handler)), calls

def test_answer_becomes_dict():
    client, calls = fake_client([httpx.Response(200, json=GOOD)])
    assert ask_fortune(client, "fake-key", "물병자리") == ANSWER

def test_429_then_success():
    client, calls = fake_client([httpx.Response(429), httpx.Response(200, json=GOOD)])
    waits = []
    assert ask_fortune(client, "fake-key", "물병자리", pause=waits.append) == ANSWER
    assert calls == [429, 200]

def test_429_three_times():
    client, calls = fake_client([httpx.Response(429), httpx.Response(429), httpx.Response(429)])
    waits = []
    with pytest.raises(httpx.HTTPStatusError) as error:
        ask_fortune(client, "fake-key", "물병자리", pause=waits.append)
    assert calls == [429, 429, 429]
    assert "fake-key" not in str(error.value)

def test_answer_is_not_json():
    broken = {"steps": [{"type": "model_output",
                         "content": [{"type": "text", "text": "오늘은 좋은 날!"}]}]}
    client, calls = fake_client([httpx.Response(200, json=broken)])
    with pytest.raises(ValueError):
        ask_fortune(client, "fake-key", "물병자리")
