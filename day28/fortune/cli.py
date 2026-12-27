import argparse
import json
import os
from datetime import date
from pathlib import Path

import httpx
from dotenv import load_dotenv

from client import ask_fortune
from models import SIGNS, Fortune
from storage import save

SAMPLE = Path(__file__).parent / "fixtures" / "fortune_sample.json"

def get_answer(sign, offline):
    if offline:
        with open(SAMPLE, encoding="utf-8") as f:
            return json.load(f)
    load_dotenv()
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise SystemExit("GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.")
    with httpx.Client(timeout=30) as client:
        return ask_fortune(client, key, sign)

def main():
    parser = argparse.ArgumentParser(description="AI 오늘의 운세 (재미로 보는 운세)")
    parser.add_argument("nickname", help="별명")
    parser.add_argument("sign", choices=SIGNS, help="별자리")
    parser.add_argument("--offline", action="store_true", help="저장해 둔 답으로 연습")
    args = parser.parse_args()

    answer = get_answer(args.sign, args.offline)
    card = Fortune.model_validate(answer)
    record = {"date": str(date.today()), "nickname": args.nickname,
              "sign": args.sign, **card.model_dump()}
    count = save(record)

    print(f"[{args.sign}] {args.nickname}님의 오늘의 운세")
    print(card.message)
    print(f"행운의 색 {card.lucky_color}, 행운의 숫자 {card.lucky_number}")
    print(f"(재미로 보는 운세예요. 오늘 {count}번째 기록)")

if __name__ == "__main__":
    main()
