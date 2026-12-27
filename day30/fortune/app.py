import json
import os
import time
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Response

from client import ask_fortune
from models import SIGNS, Fortune

load_dotenv()
app = FastAPI()
HERE = Path(__file__).parent

def get_answer(sign):
    if os.getenv("FORTUNE_OFFLINE"):
        with open(HERE / "fixtures" / "fortune_sample.json", encoding="utf-8") as f:
            return json.load(f)
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(500, "서버에 GEMINI_API_KEY가 없어요")
    with httpx.Client(timeout=30) as client:
        return ask_fortune(client, key, sign)

@app.get("/api/fortune")
def fortune(sign: str, response: Response) -> Fortune:
    if sign not in SIGNS:
        raise HTTPException(400, "없는 별자리예요")
    try:
        card = Fortune.model_validate(get_answer(sign))
    except httpx.HTTPError:
        raise HTTPException(503, "AI에게 답을 받지 못했어요")
    except ValueError:
        raise HTTPException(502, "AI의 답이 약속한 모양과 달라요")
    left = 86400 - (int(time.time()) + 9 * 3600) % 86400  # 한국 시간으로 오늘이 몇 초 남았는지
    response.headers["Cache-Control"] = f"public, s-maxage={left}"
    return card

app.frontend("/", directory=HERE / "web")
