import os
import httpx
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise SystemExit("GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.")

url = "https://generativelanguage.googleapis.com/v1beta/interactions"
headers = {"x-goog-api-key": key}
letter = {"model": "gemini-3.5-flash-lite", "input": "물병자리의 오늘 운세를 한 문장으로 알려 줘."}

response = httpx.post(url, headers=headers, json=letter, timeout=30)
print("상태 코드:", response.status_code)
if response.status_code != 200:
    raise SystemExit("요청이 실패했어요. 키와 주소를 확인하세요.")
for step in response.json()["steps"]:
    if step["type"] == "model_output":
        print(step["content"][0]["text"])
