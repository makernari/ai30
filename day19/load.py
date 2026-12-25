import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise SystemExit("GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.")
print("키를 읽었어요:", key[:6] + "..." + key[-4:], f"({len(key)}자)")
