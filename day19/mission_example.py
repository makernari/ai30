import os
from dotenv import load_dotenv

load_dotenv()
for name in ["GEMINI_API_KEY", "FORTUNE_NICKNAME"]:
    value = os.getenv(name)
    print(name, "있음" if value else "없음")
