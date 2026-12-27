import json
import time
import httpx

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.5-flash-lite"
RETRY_STATUS = {429, 500, 503}
MAX_TRIES = 3
SCHEMA = {
    "type": "object",
    "properties": {
        "message": {"type": "string", "description": "오늘의 운세 세 문장"},
        "lucky_color": {"type": "string", "description": "행운의 색 이름 하나"},
        "lucky_number": {"type": "integer", "description": "1부터 99 사이의 숫자"},
    },
    "required": ["message", "lucky_color", "lucky_number"],
}

def wait_seconds(response, attempt):
    retry_after = response.headers.get("Retry-After", "")
    if retry_after.isdigit():
        return min(int(retry_after), 10)
    return 2 ** attempt

def ask_fortune(client, key, sign, pause=time.sleep):
    headers = {"x-goog-api-key": key}
    letter = {
        "model": MODEL,
        "input": f"{sign}의 오늘 운세를 한국어 세 문장으로 알려 줘. 첫째는 오늘의 흐름, 둘째는 사람 관계, 셋째는 오늘 해 볼 일이야. 재미로 보는 가벼운 운세니까 다정한 해요체로 써 줘.",
        "response_format": {"type": "text", "mime_type": "application/json", "schema": SCHEMA},
    }
    for attempt in range(MAX_TRIES):
        response = client.post(URL, headers=headers, json=letter)
        if response.status_code not in RETRY_STATUS:
            break
        if attempt < MAX_TRIES - 1:
            pause(wait_seconds(response, attempt))
    response.raise_for_status()
    for step in response.json()["steps"]:
        if step["type"] == "model_output":
            return json.loads(step["content"][0]["text"])
    raise ValueError("답에 글이 없어요")
