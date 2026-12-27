# Day 28 · 미니 프로젝트 ①: AI API로 CLI 도구 만들기

**4부 미니 프로젝트** 첫날이에요. 오늘부터 사흘 동안, 지금까지 만든 부품을 모아 **AI 오늘의 운세 CLI**를 조립해요. 별명과 별자리를 적으면 운세 네 줄이 나오고, 날마다 파일로 쌓여요. 새로 배우는 것은 명령줄의 말을 받아 주는 **argparse** 하나뿐이에요. 넷째 주를 완주하는 날이기도 해요.

> 오늘 연습은 키도 인터넷도 없이 할 수 있어요(`--offline`). 마지막에 한 번만 Day 19에 받은 Gemini 키를 써요. 키는 내 컴퓨터의 `.env`에만 넣고, 이 저장소 · 댓글 · 캡처 어디에도 올리지 마세요.

## 0. 그림으로 먼저 — 운세 가게의 네 자리

| 자리 | 파일 | 하는 일 | 어디서 온 부품일까 |
|---|---|---|---|
| ① 창구 | `cli.py` | 별명과 별자리를 듣고, 마지막에 결과 알려 주기 | 오늘 새로(`argparse`) |
| ② 배달 | `client.py` | Gemini에 다녀오기 | Day 27 `gemini.py` |
| ③ 검수대 | `models.py` | 답이 약속한 세 칸 모양인지 대 보기 | Day 15 Pydantic, Day 12 별자리 목록 |
| ④ 장부 | `storage.py` | 공책 두 권(JSON · CSV)에 적기 | Day 16 경로, Day 17 JSON, Day 18 CSV |

여기에 견본 답 `fixtures/fortune_sample.json`(Day 25의 픽스처)이 더해져 파일이 다섯 개예요. 자리마다 한 가지 일만 하니까, 문제가 생기면 어느 자리인지 바로 알아요.

**CLI**는 명령줄에서 글자로 부리는 프로그램이에요. `git status`, `pip install`, `pytest`가 모두 CLI예요. 우리 CLI의 약속은 이래요.

- **입력 약속**: `python fortune/cli.py 별명 별자리`(적는 차례가 정해져 있어요)
- **출력 약속**: 화면 네 줄과 기록 파일 두 개
- "재미로 보는 운세"라는 말을 늘 붙이고, 생년월일 같은 개인정보는 받지 않아요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
3. 오늘부터 사흘은 날짜 폴더 대신, 실습 폴더 **맨 위의 `fortune` 폴더 하나**에서 작업해요.

```
mkdir fortune
mkdir fortune/fixtures
```

새로 설치할 것은 없어요. `argparse`는 파이썬에 들어 있고, `httpx` · `pydantic` · `python-dotenv`는 앞에서 설치했어요.

> 이 저장소에는 오늘 끝난 모습이 [`day28/fortune`](fortune)에 있어요. 여러분의 실습 폴더에서는 `day28`이 아니라 `AI-Dev-30/fortune`에 만들어요.

## 2. 검수대 — models.py

[`fortune/models.py`](fortune/models.py)

```python
from pydantic import BaseModel, Field

SIGNS = ["양자리", "황소자리", "쌍둥이자리", "게자리", "사자자리", "처녀자리",
         "천칭자리", "전갈자리", "궁수자리", "염소자리", "물병자리", "물고기자리"]

class Fortune(BaseModel):
    message: str = Field(min_length=1)
    lucky_color: str = Field(min_length=1)
    lucky_number: int
```

- `SIGNS`: 고를 수 있는 별자리 열두 개. 창구가 이 목록으로 손님의 별자리를 확인해요.
- `Fortune`: 검수대의 세 칸 틀. `message`(운세 문장)와 `lucky_color`(행운의 색)는 `min_length=1`로 빈 글자를 막고, `lucky_number`(행운의 숫자)는 정수여야 해요.

## 3. 배달 — client.py

어제 만든 `day27/gemini.py`를 복사해 이름을 바꾸고, 두 가지를 고쳐요.

[`fortune/client.py`](fortune/client.py)

```python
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
        "message": {"type": "string", "description": "오늘의 운세 한 문장"},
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
        "input": f"{sign}의 오늘 운세를 한국어 한 문장으로 알려 줘. 재미로 보는 가벼운 운세야.",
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
```

1. **답장 양식 `SCHEMA`**: 어떤 칸을 어떤 모양으로 채울지 적어 `response_format`에 넣으면, Gemini가 그 모양의 JSON으로 답해요([공식 문서 · 구조화 출력](https://aistudio.google.com/docs/structured-output)).
2. **`json.loads(...)`**: 받은 답은 아직 글자라서 딕셔너리로 바꿔 돌려줘요.

함수 이름도 `ask`에서 `ask_fortune`으로 바뀌고, 질문 대신 **별자리만** 받아요. 별명은 가게 밖으로 내보내지 않아요. 시간 제한과 재시도 규칙은 어제 그대로예요.

## 4. 장부 — storage.py

[`fortune/storage.py`](fortune/storage.py)

```python
import csv
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"
FIELDS = ["date", "nickname", "sign", "message", "lucky_color", "lucky_number"]

def save(record, folder=DATA):
    folder = Path(folder)
    folder.mkdir(exist_ok=True)

    day_file = folder / f"{record['date']}.json"
    if day_file.exists():
        with open(day_file, encoding="utf-8") as f:
            records = json.load(f)
    else:
        records = []
    records.append(record)
    with open(day_file, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    csv_file = folder / "history.csv"
    is_new = not csv_file.exists()
    with open(csv_file, "a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow(record)
    return len(records)
```

- `DATA`: `storage.py` 바로 옆의 `data` 폴더. 없으면 만들어요.
- **첫째 장부**(JSON): 오늘 날짜 이름의 파일. 있으면 읽어 오고, 없으면 빈 리스트에서 시작해 한 건을 더하고 다시 저장해요.
- **둘째 장부**(CSV): `history.csv`. 이어 쓰기(`"a"`)로 열어, 처음이면 머리글부터 쓰고 한 줄을 더해요.
- `return len(records)`: 오늘 몇 번째 기록인지 돌려줘요.

## 5. 견본 답 — fixtures/fortune_sample.json

[`fortune/fixtures/fortune_sample.json`](fortune/fixtures/fortune_sample.json)

```json
{
  "message": "작은 도전이 큰 기쁨이 돼요",
  "lucky_color": "파랑",
  "lucky_number": 7
}
```

Gemini가 보낼 답과 같은 모양으로 미리 적어 둔 답이에요. `--offline`을 붙이면 배달 로봇은 쉬고 이 답을 대신 써요. 키가 없어도, 무료 한도를 다 써도, 인터넷이 끊겨도 나머지 세 자리를 연습할 수 있어요.

## 6. 창구 — cli.py

[`fortune/cli.py`](fortune/cli.py)

```python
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
```

**주문서 양식 — argparse**

| 줄 | 칸 | 뜻 |
|---|---|---|
| `add_argument("nickname", ...)` | `args.nickname` | 첫째로 적은 말 = 별명 |
| `add_argument("sign", choices=SIGNS, ...)` | `args.sign` | 둘째로 적은 말 = 별자리. 열두 개 가운데 하나만 받아요 |
| `add_argument("--offline", action="store_true", ...)` | `args.offline` | 붙이면 `True`, 안 붙이면 `False` |

**네 자리를 차례로 — main**

1. `get_answer`가 답을 구해 와요. `--offline`이면 견본 파일, 아니면 `.env`의 키로 Gemini에 물어요.
2. `Fortune.model_validate(answer)`로 검수해요.
3. 날짜 · 별명 · 별자리를 합쳐 `save`로 저장해요.
4. 네 줄을 출력해요.

`timeout=30`은 사람이 몰려 답이 늦을 때를 생각해 넉넉히 준 거예요.

## 7. 먼저 도움말 — --help

```
python fortune/cli.py --help
```

```
usage: cli.py [-h] [--offline]
              nickname {양자리,황소자리,쌍둥이자리,게자리,사자자리,처녀자리,천칭자리,전갈자리,궁수자리,염소자리,물병자리,물고기자리}

AI 오늘의 운세 (재미로 보는 운세)

positional arguments:
  nickname              별명
  {양자리,황소자리,쌍둥이자리,게자리,사자자리,처녀자리,천칭자리,전갈자리,궁수자리,염소자리,물병자리,물고기자리}
                        별자리

options:
  -h, --help            show this help message and exit
  --offline             저장해 둔 답으로 연습
```

도움말을 따로 쓴 적이 없는데 `argparse`가 만들어 줬어요. 한국어는 우리가 `description=`과 `help=`에 적은 말이고, 영어는 `argparse`의 기본 문구예요. 줄이 접히는 자리는 터미널 너비마다 달라요. 도움말의 색 표시는 Python 3.14부터 나와요. 처음 보는 CLI라면 `--help`부터 붙여 보세요.

## 8. 가게 열기 — --offline

```
python fortune/cli.py 코비 물병자리 --offline
```

```
[물병자리] 코비님의 오늘의 운세
작은 도전이 큰 기쁨이 돼요
행운의 색 파랑, 행운의 숫자 7
(재미로 보는 운세예요. 오늘 1번째 기록)
```

장부도 열어 봐요. `data` 폴더가 생겼고 파일이 두 개 있어요. 파일 이름의 날짜는 **실행한 날**이라 여러분 화면에서는 달라요.

```
ls fortune/data
cat fortune/data/*.json
```

```
2026-12-25.json history.csv
```

```json
[
  {
    "date": "2026-12-25",
    "nickname": "코비",
    "sign": "물병자리",
    "message": "작은 도전이 큰 기쁨이 돼요",
    "lucky_color": "파랑",
    "lucky_number": 7
  }
]
```

한 번 더 실행하면 마지막 줄이 `오늘 2번째 기록`으로 바뀌고, CSV에 한 줄이 더 쌓여요. `--offline`이라 운세 문장은 같아요.

```
python fortune/cli.py 모모 사자자리 --offline
cat fortune/data/history.csv
```

```
date,nickname,sign,message,lucky_color,lucky_number
2026-12-25,코비,물병자리,작은 도전이 큰 기쁨이 돼요,파랑,7
2026-12-25,모모,사자자리,작은 도전이 큰 기쁨이 돼요,파랑,7
```

`cat` 대신 VS Code 탐색기에서 파일을 눌러 열어 봐도 돼요.

## 9. 일부러 틀려 보기 — 없는 별자리

```
python fortune/cli.py 코비 고양이자리 --offline
```

```
cli.py: error: argument sign: invalid choice: '고양이자리', maybe you meant '양자리'? (choose from '양자리', '황소자리', '쌍둥이자리', '게자리', '사자자리', '처녀자리', '천칭자리', '전갈자리', '궁수자리', '염소자리', '물병자리', '물고기자리')
```

맨 아래 줄부터 읽어요(위쪽의 `usage` 줄은 줄였어요).

1. `argument sign`: 별자리 칸에서 난 문제
2. `invalid choice`: 고를 수 없는 값
3. `maybe you meant '양자리'?`: 혹시 양자리인가요?
4. `choose from`: 고를 수 있는 열두 개

창구에서 바로 막아서 배달도 검수도 저장도 일어나지 않았어요.

> **Python 버전 차이**: `maybe you meant` 제안은 Python 3.15에서 기본으로 나와요. 3.14 이하에서는 제안 없이 목록만 나오고, 목록의 작은따옴표도 없어요(3.14.3으로 확인).

## 10. 진짜로 묻기 — --offline 떼기

`.env`는 실습 폴더 **맨 위**(`AI-Dev-30`)에 있어야 해요. 없으면 만들고, `=` 뒤에 [Google AI Studio](https://aistudio.google.com/app/apikey)에서 받은 내 키를 넣어요.

```
GEMINI_API_KEY=여기에_내_키를_넣으세요
```

```
python fortune/cli.py 코비 물병자리
```

진짜 키가 있으면 잠시 뒤에 Gemini가 지은 운세가 같은 네 줄 모양으로 나와요. 답은 매번 달라요. 이 저장소에는 진짜 키로 받은 답을 싣지 않았어요. 아래는 연습용 가짜 키 `AIzaSy-FAKE-0000-DEMO-KEY-1234`를 둔 채 실행한 실제 결과의 마지막 두 줄이에요.

```
httpx.HTTPStatusError: Client error '400 Bad Request' for url 'https://generativelanguage.googleapis.com/v1beta/interactions'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/400
```

- 에러 글에 주소는 있지만 **키는 없어요.** 키를 주소가 아니라 헤더에 담아 보냈기 때문이에요.
- [공식 문서](https://aistudio.google.com/docs/api-errors)에는 키 오류가 `401`로 적혀 있지만, 2026-12-25에 가짜 키로 불러 보니 `400`이 왔어요.
- 오늘은 실패하면 이렇게 긴 에러로 멈춰요. 내일 한 줄 안내로 바꿔요.

> 무료 등급에 보낸 내용은 Google의 서비스 개선에 쓰일 수 있어요. 이 프로그램은 별자리만 보내고 별명은 보내지 않아요. 질문을 고치더라도 개인정보나 회사 자료는 넣지 마세요.

## 11. 깃에 기록하기

내 운세 기록은 저장소에 올리지 않아요. `.gitignore` **맨 아래에 `fortune/data/` 한 줄**을 더해요. 다 고친 모양은 [`gitignore.txt`](gitignore.txt)예요.

```
.venv/
.env
.env.*
!.env.example
__pycache__/
fortune/data/
```

```
git add .gitignore fortune
git commit -m "Day 28: 운세 CLI 조립(호출·검증·저장)"
git push
```

```
[main 64a80ad] Day 28: 운세 CLI 조립(호출·검증·저장)
 6 files changed, 132 insertions(+)
 create mode 100644 fortune/cli.py
 create mode 100644 fortune/client.py
 create mode 100644 fortune/fixtures/fortune_sample.json
 create mode 100644 fortune/models.py
 create mode 100644 fortune/storage.py
```

파일 여섯 개는 새 파일 다섯 개와 `.gitignore`예요. `data`는 목록에 없어요. 견본 답이 든 `fixtures`에는 비밀이 없으니 올려요. 해시(`64a80ad`)는 사람마다 달라요.

## 12. 퀴즈

별자리 칸에 없는 별자리 `고양이자리`를 넣으면, Gemini에 요청이 갈까요?

1. 간다. Gemini가 에러를 돌려준다
2. 안 간다. 창구(`argparse`)에서 막는다
3. 가지만 저장만 안 된다

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번, 안 간다**예요. `cli.py`에서 `parser.parse_args()`가 `get_answer(...)`보다 먼저 실행돼요. 목록에 없는 값을 보면 거기서 프로그램을 끝내니까 아래 줄은 실행되지 않아요. `--offline`을 붙였든 안 붙였든 같아요.

</details>

## 13. 오늘의 미션

1. `fortune` 폴더에 파일 다섯 개를 만들고 `--help`와 `--offline`으로 실행하기. 만드는 순서는 `models.py` → `client.py` → `storage.py` → 견본 답 → `cli.py`가 좋아요
2. **내 별명과 별자리로 두 번** 실행하고, `history.csv`에 줄이 쌓였는지 확인하기
3. 진짜 키로 Gemini에 한 번 묻기. 영상 댓글에 `Day 28 완료`와 오늘 받은 행운의 색 남기기(키는 쓰지 않기)

오늘은 미션용 파일이 따로 없어요. [`fortune`](fortune) 폴더가 정답 예시이고, ②의 결과는 8번의 코비 · 모모 기록과 같은 모양이면 성공이에요.

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `can't open file '.../fortune/fortune/cli.py'` | 터미널이 `fortune` 폴더 안에 들어가 있어요 | `cd ..`로 나오거나, VS Code로 `AI-Dev-30`을 열고 새 터미널에서 다시 |
| `ModuleNotFoundError: No module named 'models'` | `models.py`가 `cli.py`와 같은 폴더에 없어요 | 파일 네 개를 모두 `fortune`에 두고 이름 철자 확인 |
| `ModuleNotFoundError: No module named 'httpx'` | `(.venv)`가 꺼졌어요 | 새 터미널에서 `(.venv)` 확인 |
| `FileNotFoundError: ... fortune_sample.json` | 견본 답이 `fixtures` 폴더 안에 없어요 | `fortune/fixtures/fortune_sample.json` 자리와 이름 확인 |
| `the following arguments are required: sign` | 별자리를 빼먹었어요 | 별명 다음에 별자리 하나 적기 |
| `invalid choice: '코비'` | 별명과 별자리의 차례가 바뀌었어요 | 별명 먼저, 별자리 나중 |
| 별명에 빈칸이 있으면 `invalid choice`가 나와요 | 빈칸에서 칸이 나뉘어요 | `"지 영"`처럼 큰따옴표로 묶기 |
| `unrecognized arguments: -offline` | 빼기를 하나만 붙였어요 | `--offline`처럼 두 개 |
| `GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.` | `.env`가 없거나 이름이 달라요 | `.env`가 `AI-Dev-30` 맨 위에 있는지, 이름 철자가 같은지 확인 |
| `400`이나 `401`로 멈춰요 | 가짜 키가 그대로 있거나 키를 잘못 붙였어요 | `.env`의 키를 다시 붙여 넣고 저장 |
| `429`로 멈춰요 | 세 번 가 봐도 무료 한도에 걸렸어요 | 잠시 뒤 다시. 하루 한도라면 초기화된 뒤에. 그동안은 `--offline`으로 연습 |
| `httpx.ReadTimeout`으로 멈춰요 | 30초 동안 답이 없었어요 | 잠시 뒤 다시 실행하거나 `timeout`을 늘리기 |
| 커밋에 `fortune/data`가 들어갔어요 | `.gitignore`에 적기 전에 커밋했어요 | 한 줄을 더하고 `git rm -r --cached fortune/data` 뒤 다시 커밋 |

## 파일

- [`fortune/models.py`](fortune/models.py) · [`fortune/client.py`](fortune/client.py) · [`fortune/storage.py`](fortune/storage.py) · [`fortune/cli.py`](fortune/cli.py): 검수대 · 배달 · 장부 · 창구
- [`fortune/fixtures/fortune_sample.json`](fortune/fixtures/fortune_sample.json): 견본 답
- [`gitignore.txt`](gitignore.txt): 오늘 고친 `.gitignore`와 같은 내용
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day28_slides.pdf`](day28_slides.pdf): 영상 슬라이드 21장(PDF)
- `.env`와 내 기록 `fortune/data`는 이 저장소에 **없어요**. 각자 내 컴퓨터에만 생겨요.

## 내일 · Day 29

**미니 프로젝트 ②: 안티그래비티로 웹 화면 만들기**예요. 터미널에서 보던 운세를 버튼을 눌러 보는 웹 화면으로 바꿔요. 같은 `fortune` 폴더에서 이어 가요.

오류 처리와 자동 테스트를 더 해 보고 싶다면 [`extra_tests`](../extra_tests/)를 보세요.
