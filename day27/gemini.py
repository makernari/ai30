import time
import httpx

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.5-flash-lite"
RETRY_STATUS = {429, 500, 503}
MAX_TRIES = 3

def wait_seconds(response, attempt):
    retry_after = response.headers.get("Retry-After", "")
    if retry_after.isdigit():
        return min(int(retry_after), 10)
    return 2 ** attempt

def ask(client, key, question, pause=time.sleep):
    headers = {"x-goog-api-key": key}
    letter = {"model": MODEL, "input": question}
    for attempt in range(MAX_TRIES):
        response = client.post(URL, headers=headers, json=letter)
        if response.status_code not in RETRY_STATUS:
            break
        if attempt < MAX_TRIES - 1:
            pause(wait_seconds(response, attempt))
    response.raise_for_status()
    for step in response.json()["steps"]:
        if step["type"] == "model_output":
            return step["content"][0]["text"]
    raise ValueError("답에 글이 없어요")
