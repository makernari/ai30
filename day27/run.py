import os
import httpx
from dotenv import load_dotenv
from gemini import ask

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise SystemExit("GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.")

with httpx.Client(timeout=30) as client:
    try:
        print(ask(client, key, "물병자리의 오늘 운세를 한 문장으로 알려 줘."))
    except httpx.HTTPStatusError as e:
        print("실패: 상태 코드", e.response.status_code)
