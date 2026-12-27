import httpx
import pytest
from gemini import ask

GOOD = {"steps": [{"type": "model_output",
                   "content": [{"type": "text", "text": "좋은 하루예요"}]}]}

def fake_client(responses):
    calls = []

    def handler(request):
        response = responses[len(calls)]
        calls.append(response.status_code)
        return response

    return httpx.Client(transport=httpx.MockTransport(handler)), calls

def test_success():
    client, calls = fake_client([httpx.Response(200, json=GOOD)])
    assert ask(client, "fake-key", "질문") == "좋은 하루예요"
    assert calls == [200]

def test_retry_then_success():
    client, calls = fake_client([httpx.Response(429), httpx.Response(200, json=GOOD)])
    waits = []
    assert ask(client, "fake-key", "질문", pause=waits.append) == "좋은 하루예요"
    assert calls == [429, 200]
    assert waits == [1]

def test_retry_after_header():
    client, calls = fake_client([httpx.Response(429, headers={"Retry-After": "3"}),
                                 httpx.Response(200, json=GOOD)])
    waits = []
    ask(client, "fake-key", "질문", pause=waits.append)
    assert waits == [3]

def test_give_up_after_three():
    client, calls = fake_client([httpx.Response(503), httpx.Response(503), httpx.Response(503)])
    waits = []
    with pytest.raises(httpx.HTTPStatusError):
        ask(client, "fake-key", "질문", pause=waits.append)
    assert calls == [503, 503, 503]
    assert waits == [1, 2]

def test_no_retry_on_400():
    client, calls = fake_client([httpx.Response(400)])
    with pytest.raises(httpx.HTTPStatusError):
        ask(client, "fake-key", "질문")
    assert calls == [400]
