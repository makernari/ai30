import httpx
from gemini import wait_seconds

def test_wait_doubles():
    plain = httpx.Response(503)
    assert wait_seconds(plain, 0) == 1
    assert wait_seconds(plain, 1) == 2
    assert wait_seconds(plain, 2) == 4

def test_wait_follows_server():
    assert wait_seconds(httpx.Response(429, headers={"Retry-After": "5"}), 0) == 5
