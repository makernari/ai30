# Day 29 · 미니 프로젝트 ②: 자동 테스트와 오류 처리

**4부 미니 프로젝트** 둘째 날, 마지막 이틀 중 첫날이에요. 오늘도 실습 폴더 `AI-Dev-30` 맨 위의 **`fortune` 폴더**에서 이어 가요(`day29` 폴더는 따로 만들지 않아요). 어제 조립한 운세 CLI는 일이 잘 풀릴 때만 잘 돌았어요. 오늘은 사고에 대비해요. **오류 표**와 **종료 코드**를 배우고, **자동 테스트를 열 개**로 늘리고, **키가 새지 않았는지** 점검해요.

> 테스트 열 개와 `--offline` 실행에는 API 키도 인터넷도 필요 없어요. 진짜 키는 내 컴퓨터의 `.env`에만 두고, 이 저장소 · 댓글 · 캡처 어디에도 올리지 마세요.

## 0. 그림으로 먼저 — 문 열기 전, 마지막 점검

| 운세 가게 | 코드 | 뜻 |
|---|---|---|
| ① 나무 인형 가짜 손님 셋을 보내 보기 | **테스트** | 없는 별자리 · 붐비는 가게(429) · 엉뚱한 답을 일부러 넣어 보기 |
| ② 벽에 붙인 사고 대응표 | **오류 표** | 사고마다 손님에게 할 말을 미리 정해 두기 |
| ③ 문 앞에 꽂는 깃발 | **종료 코드** | 초록은 무사히(0), 빨강은 사고(1 · 2) |

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
3. `git status`로 어제 작업이 커밋돼 있는지 봐요. 끝줄이 `커밋할 사항 없음, 작업 폴더 깨끗함`이면 좋아요.

`httpx` · `pydantic` · `python-dotenv` · `pytest`는 앞에서 모두 설치했어요. 오늘 새로 설치할 것은 없어요.

| 오늘 쓰는 파일 | 하는 일 |
|---|---|
| `fortune/models.py` · `fortune/cli.py` | 고치기 |
| `fortune/test_models.py` · `fortune/test_client.py` · `fortune/test_cli.py` | 새로 쓰기 |
| `fortune/client.py` · `fortune/storage.py` | 어제 그대로 |

## 2. 오류 표와 종료 코드

**종료 코드**는 프로그램이 끝나면서 남기는 숫자예요. `0`은 성공, 그 밖의 숫자는 실패예요. 다른 프로그램은 이 숫자를 보고 성공했는지 알아요.

| 사고 | 손님에게 하는 말 | 종료 코드 |
|---|---|---|
| ① 입력 오류(없는 별자리) | `argparse`가 막고 알려 줌 | `2` |
| ② 키 없음 | `GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.` | `1` |
| ③ 요청 실패(400 · 429 · 500번대, 연결 문제) | `요청 실패: 상태 코드 …` · `연결 실패: …` | `1` |
| ④ AI의 답이 약속한 모양과 다름 | `AI의 답이 약속한 모양과 달라요. 저장하지 않았어요.` | `1` |
| 성공 | 운세 네 줄 | `0` |

## 3. 테스트 먼저 — test_models.py

검수대(`models.py`)부터 시험해요. 가짜 답 네 개를 준비해요.

[`fortune/test_models.py`](fortune/test_models.py)

```python
import pytest
from pydantic import ValidationError
from models import Fortune

GOOD = {"message": "작은 도전이 큰 기쁨이 돼요", "lucky_color": "파랑", "lucky_number": 7}

def test_good_answer():
    card = Fortune.model_validate(GOOD)
    assert card.lucky_number == 7

def test_missing_color():
    answer = {"message": "좋은 날", "lucky_number": 7}
    with pytest.raises(ValidationError):
        Fortune.model_validate(answer)

def test_number_is_word():
    answer = {**GOOD, "lucky_number": "많이"}
    with pytest.raises(ValidationError):
        Fortune.model_validate(answer)

def test_number_too_big():
    answer = {**GOOD, "lucky_number": 777}
    with pytest.raises(ValidationError):
        Fortune.model_validate(answer)
```

| 테스트 | 넣어 보는 답 | 이래야 통과 |
|---|---|---|
| `test_good_answer` | 좋은 답 | 검수를 통과하고 숫자가 7 |
| `test_missing_color` | 색이 빠진 답 | `ValidationError`가 남 |
| `test_number_is_word` | 숫자 자리에 `"많이"` | `ValidationError`가 남 |
| `test_number_too_big` | 숫자가 777 | `ValidationError`가 남 |

- `{**GOOD, "lucky_number": 777}`은 좋은 답의 칸을 그대로 펼쳐 놓고 **숫자 칸만 바꾼** 딕셔너리예요(Day 18).
- `with pytest.raises(ValidationError):` 아래에서는 그 에러가 **나야** 통과예요(Day 27).

```
pytest fortune -q
```

```
...F                                                                   [100%]
(가운데 줄임)
>       with pytest.raises(ValidationError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE ValidationError

fortune/test_models.py:23: Failed
FAILED fortune/test_models.py::test_number_too_big - Failed: DID NOT RAISE ValidationError
1 failed, 3 passed in 0.18s
```

아래에서부터 읽어요.

1. **맨 아래 줄**: 하나 실패, 셋 통과
2. **`FAILED` 줄**: 실패한 테스트 이름은 `test_number_too_big`
3. **`E` 줄**: 에러가 나야 하는데 나지 않았어요

이번에는 테스트가 아니라 **코드가** 틀렸어요. 어제의 검수대는 777도 통과시키고 있었어요. 테스트가 빈틈을 찾아냈어요.

## 4. 한 줄 고치기 — models.py

[`fortune/models.py`](fortune/models.py)의 마지막 줄이에요.

```python
    lucky_number: int                        # 어제
    lucky_number: int = Field(ge=1, le=99)   # 오늘
```

`ge`는 이상, `le`는 이하예요. 1부터 99까지만 통과해요. 저장하고 다시 실행해요.

```
....                                                                   [100%]
4 passed in 0.09s
```

**실패를 본다 → 고친다 → 통과를 확인한다.** 오늘의 순서예요.

## 5. 창구 고치기 — cli.py

[`fortune/cli.py`](fortune/cli.py) 전체예요.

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
from storage import DATA, save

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

def main(argv=None):
    parser = argparse.ArgumentParser(description="AI 오늘의 운세 (재미로 보는 운세)")
    parser.add_argument("nickname", help="별명")
    parser.add_argument("sign", choices=SIGNS, help="별자리")
    parser.add_argument("--offline", action="store_true", help="저장해 둔 답으로 연습")
    parser.add_argument("--data", default=DATA, help="기록을 쌓을 폴더")
    args = parser.parse_args(argv)

    try:
        answer = get_answer(args.sign, args.offline)
        card = Fortune.model_validate(answer)
    except httpx.HTTPStatusError as e:
        print("요청 실패: 상태 코드", e.response.status_code)
        return 1
    except httpx.HTTPError as e:
        print("연결 실패:", type(e).__name__)
        return 1
    except ValueError:
        print("AI의 답이 약속한 모양과 달라요. 저장하지 않았어요.")
        return 1

    record = {"date": str(date.today()), "nickname": args.nickname,
              "sign": args.sign, **card.model_dump()}
    count = save(record, args.data)

    print(f"[{args.sign}] {args.nickname}님의 오늘의 운세")
    print(card.message)
    print(f"행운의 색 {card.lucky_color}, 행운의 숫자 {card.lucky_number}")
    print(f"(재미로 보는 운세예요. 오늘 {count}번째 기록)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**① 테스트가 드나들 문 두 개**

| 달라진 곳 | 왜 |
|---|---|
| `def main(argv=None):` · `parser.parse_args(argv)` | `argv`는 손님이 한 말의 목록. 비워 두면 터미널에서 친 말을 읽고, 테스트는 목록을 직접 넣어요 |
| `--data`(기본값 `DATA`) · `save(record, args.data)` | 기록을 쌓을 폴더를 바꿀 수 있어요. 테스트가 내 진짜 장부를 건드리지 않아요 |

**② 사고 대응표를 코드로**

| 갈래 | 잡는 사고 |
|---|---|
| `except httpx.HTTPStatusError` | 답장은 왔는데 상태 코드가 나쁨(400 · 429 · 503 …) |
| `except httpx.HTTPError` | 연결이 안 되거나 시간이 초과됨 |
| `except ValueError` | JSON이 깨졌거나, 칸이 빠졌거나, 숫자가 아니거나, 범위 밖 |

- **좁은 것을 위에** 써요. `HTTPStatusError`는 `HTTPError`의 한 종류라서, 순서를 바꾸면 위에서 다 잡혀 상태 코드를 알려 주지 못해요.
- 깨진 JSON의 `JSONDecodeError`도, Pydantic의 `ValidationError`도 `ValueError` 가족이라 한 갈래로 받아요.
- `try` 안에는 **실패할 수 있는 두 줄만** 넣어요. 저장과 출력은 `try` 밖이에요(Day 13).

**③ 맨 아래 줄**

`raise SystemExit(main())`은 `main()`이 돌려준 숫자를 그대로 종료 코드로 남겨요.

## 6. 종료 코드 보기

`echo "종료 코드: $?"`는 방금 끝난 프로그램의 종료 코드를 보여 줘요.

```
python fortune/cli.py 코비 물병자리 --offline; echo "종료 코드: $?"
```

```
[물병자리] 코비님의 오늘의 운세
작은 도전이 큰 기쁨이 돼요
행운의 색 파랑, 행운의 숫자 7
(재미로 보는 운세예요. 오늘 3번째 기록)
종료 코드: 0
```

`3번째`는 제 화면 값이에요. 오늘 몇 번 실행했는지에 따라 달라요.

```
python fortune/cli.py 코비 고양이자리 --offline; echo "종료 코드: $?"
```

```
(위쪽 usage 줄임)
cli.py: error: argument sign: invalid choice: '고양이자리', maybe you meant '양자리'? (choose from …)
종료 코드: 2
```

- **Windows(PowerShell)**: 프로그램을 실행한 **다음 줄**에 `echo $LASTEXITCODE`를 쳐요.
- **Python 3.14 이하**: `maybe you meant` 제안 없이 고를 수 있는 목록만 나와요. 종료 코드는 똑같이 `2`예요.

## 7. 사고를 손으로 내 보기

**① 요청 실패** — `--offline`을 빼고 진짜 주소에 물어요.

```
python fortune/cli.py 코비 물병자리; echo "종료 코드: $?"
```

```
요청 실패: 상태 코드 400
종료 코드: 1
```

`.env`에 연습용 가짜 키를 둔 채 실행한 실제 결과예요. 어제는 같은 명령에 긴 에러가 쏟아졌어요. **진짜 키를 넣은 분은 운세가 나오는 게 맞아요.** ([공식 문서](https://aistudio.google.com/docs/api-errors)에는 키 오류가 `401`로 적혀 있지만, 2026-12-25에 가짜 키로 불러 보니 `400`이 왔어요.)

**② 키 없음** — `.env`의 이름을 잠깐 바꿔요.

```
mv .env .env.bak
python fortune/cli.py 코비 물병자리; echo "종료 코드: $?"
mv .env.bak .env
```

```
GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.
종료 코드: 1
```

이름 바꾸기는 VS Code 탐색기에서 해도 돼요(Windows도 같아요). `.env.bak`은 Day 22에 더한 `.env.*` 규칙 덕분에 Git에 잡히지 않아요. **확인했으면 이름을 꼭 되돌리세요.**

**③ 이상한 답** — `fortune/fixtures/fortune_sample.json`의 숫자 `7`을 `"많이"`로 바꾸고 저장해요.

```
python fortune/cli.py 코비 물병자리 --offline; echo "종료 코드: $?"
```

```
AI의 답이 약속한 모양과 달라요. 저장하지 않았어요.
종료 코드: 1
```

검수대가 막아서 장부에는 한 줄도 적히지 않아요. 이제 견본을 되돌려요.

```
git restore fortune/fixtures/fortune_sample.json
git status --short
```

`git restore`는 커밋하지 않은 변경을 **버리고** 되돌려요. 버린 내용은 되살리기 어려우니 파일 이름을 잘 보고 쓰세요.

## 8. 테스트 열 개로 늘리기

**배달 자리** — [`fortune/test_client.py`](fortune/test_client.py)

```python
import json
import httpx
import pytest
from client import ask_fortune

ANSWER = {"message": "좋은 하루예요", "lucky_color": "초록", "lucky_number": 3}
GOOD = {"steps": [{"type": "model_output",
                   "content": [{"type": "text", "text": json.dumps(ANSWER, ensure_ascii=False)}]}]}

def fake_client(responses):
    calls = []

    def handler(request):
        response = responses[len(calls)]
        calls.append(response.status_code)
        return response

    return httpx.Client(transport=httpx.MockTransport(handler)), calls

def test_answer_becomes_dict():
    client, calls = fake_client([httpx.Response(200, json=GOOD)])
    assert ask_fortune(client, "fake-key", "물병자리") == ANSWER

def test_429_then_success():
    client, calls = fake_client([httpx.Response(429), httpx.Response(200, json=GOOD)])
    waits = []
    assert ask_fortune(client, "fake-key", "물병자리", pause=waits.append) == ANSWER
    assert calls == [429, 200]

def test_429_three_times():
    client, calls = fake_client([httpx.Response(429), httpx.Response(429), httpx.Response(429)])
    waits = []
    with pytest.raises(httpx.HTTPStatusError) as error:
        ask_fortune(client, "fake-key", "물병자리", pause=waits.append)
    assert calls == [429, 429, 429]
    assert "fake-key" not in str(error.value)

def test_answer_is_not_json():
    broken = {"steps": [{"type": "model_output",
                         "content": [{"type": "text", "text": "오늘은 좋은 날!"}]}]}
    client, calls = fake_client([httpx.Response(200, json=broken)])
    with pytest.raises(ValueError):
        ask_fortune(client, "fake-key", "물병자리")
```

| 테스트 | 넣어 둔 가짜 답장 | 이래야 통과 |
|---|---|---|
| `test_answer_becomes_dict` | 200 | 답이 딕셔너리로 바뀜 |
| `test_429_then_success` | 429 → 200 | 한 번 더 가서 성공 |
| `test_429_three_times` | 429 → 429 → 429 | 포기하고, 에러 글에 키가 없음 |
| `test_answer_is_not_json` | 200, 글은 `오늘은 좋은 날!` | `ValueError`가 남 |

`429`는 손으로 내 볼 수 없으니 Day 27의 가짜 우체통(`httpx.MockTransport`)에 답장을 순서대로 넣어 둬요.

**창구** — [`fortune/test_cli.py`](fortune/test_cli.py)

```python
import pytest
from cli import main

def test_offline_saves(tmp_path):
    code = main(["코비", "물병자리", "--offline", "--data", str(tmp_path)])
    assert code == 0
    assert (tmp_path / "history.csv").exists()

def test_wrong_sign(tmp_path):
    with pytest.raises(SystemExit) as error:
        main(["코비", "고양이자리", "--offline", "--data", str(tmp_path)])
    assert error.value.code == 2
```

`tmp_path`는 pytest가 테스트마다 빌려주는 **임시 폴더**예요. 여기에 저장하니 내 `fortune/data`는 그대로예요.

```
pytest fortune -q
```

```
..........                                                             [100%]
10 passed in 0.47s
```

`pytest fortune -v`로 실행하면 이름이 한 줄씩 보여요. 창구 둘, 배달 넷, 검수대 넷이에요. 걸린 시간은 실행할 때마다 달라요.

## 9. 올리기 전에 — 키 점검 세 가지

| 순서 | 명령 | 이래야 정상 |
|---|---|---|
| ① 바뀐 파일 목록 | `git status --short` | `.env`가 없음 |
| ② Git이 추적하는 파일 이름 | `git ls-files \| grep -i env` | `.env`가 없음(`.env.example`은 키가 없는 견본이라 괜찮아요) |
| ③ 파일 안쪽 | `git grep -n "내 키의 앞 몇 글자"` | 진짜 키가 든 줄이 없음 |

②는 Windows(PowerShell)에서 `git ls-files | findstr env`로 쳐요. ①과 ③은 Windows도 같아요.

제 화면에서는 ③에 한 줄이 걸렸어요.

```
git grep -n "AIza"
```

```
day19/bad.py:1:API_KEY = "AIzaSy-FAKE-0000-DEMO-KEY-1234"
```

Day 19에 나쁜 예로 일부러 쓴 **가짜 키**라서 괜찮아요. 진짜 키였다면 [Day 22](../day22/)의 순서대로 **새 키를 만드는 일부터** 해야 해요. ③을 칠 때 키 전체를 터미널에 붙여 넣지 말고 앞 몇 글자만 쓰세요.

점검이 끝나면 커밋하고 올려요.

```
git add fortune
git commit -m "Day 29: 오류 처리와 자동 테스트"
git push
```

```
 5 files changed, 100 insertions(+), 8 deletions(-)
```

## 10. 퀴즈

AI가 행운의 숫자로 `777`을 보냈어요. 오늘 고친 우리 프로그램은 어떻게 할까요?

1. 그대로 저장한다
2. 99로 바꿔 저장한다
3. 저장하지 않고 알린 뒤 종료 코드 1로 끝난다

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**3번**이에요. 검수대가 범위 밖 숫자를 막고, 창구가 저장하지 않았다고 알려요. `test_number_too_big`이 지키는 약속이에요.

```
fortune/test_models.py::test_number_too_big PASSED
```

</details>

## 11. 오늘의 미션

1. `test_models.py`를 쓰고 **`1 failed`를 직접 본 뒤**, `models.py`를 고쳐 **`4 passed`** 만들기
2. 사고를 손으로 내고 종료 코드 확인하기: 없는 별자리 `2` · 키 없음 `1` · 이상한 답 `1` · (가짜 키로 연습 중이라면) 요청 실패 `1`
3. 테스트 열 개 **`10 passed`** + 키 점검 세 가지. 영상 댓글에 `Day 29 완료`와 내 passed 숫자 남기기(키는 절대 쓰지 않기)

정답 예시는 이 폴더의 [`fortune/`](fortune/)이에요. 오늘 끝난 모습 그대로라서 막힌 파일만 열어 비교해 보세요. 미션에 새로 쓰는 파일이 따로 없어 `mission_example.py`는 없어요.

이 저장소를 내려받아 테스트만 돌려 보려면 `day29` 폴더로 들어가서 실행해요.

```
cd day29
pytest fortune -q
```

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| 처음부터 `4 passed`가 나와요 | `models.py`에 이미 범위를 넣었어요 | `Field(ge=1, le=99)`를 잠깐 지우고 `1 failed`를 본 뒤 다시 넣기 |
| `ERROR: file or directory not found: fortune` | 터미널이 `AI-Dev-30` 폴더가 아니에요 | VS Code로 `AI-Dev-30`을 열고 새 터미널에서 다시 |
| `TypeError: main() takes 0 positional arguments but 1 was given` | `cli.py`의 `main()`이 어제 그대로예요 | `def main(argv=None):`과 `parser.parse_args(argv)`로 고치기 |
| `assert None == 0` | `main()` 끝에 `return 0`이 없어요 | 맨 아래 `print` 다음 줄에 `return 0` 넣기 |
| `assert 1 == 0`과 `AI의 답이 약속한 모양과 달라요` | 견본 파일이 아직 `"많이"`예요 | `git restore fortune/fixtures/fortune_sample.json` |
| 사고가 났는데 종료 코드가 `0`이에요 | 맨 아래 줄이 어제의 `main()` 그대로예요 | `raise SystemExit(main())`으로 고치기 |
| PowerShell에서 `$?`가 `True` · `False`로 나와요 | PowerShell의 `$?`는 숫자가 아니에요 | 다음 줄에 `echo $LASTEXITCODE` |
| `GEMINI_API_KEY가 없어요.`가 계속 나와요 | `.env.bak`을 되돌리지 않았어요 | 이름을 `.env`로 되돌리기 |
| `요청 실패: 상태 코드 400`이나 `401`이에요 | 가짜 키가 그대로 있거나 키를 잘못 붙였어요 | `.env`의 키를 다시 붙여 넣고 저장 |
| `요청 실패: 상태 코드 429`예요 | 세 번 가 봐도 무료 한도에 걸렸어요 | 잠시 뒤 다시. 하루 한도라면 초기화된 뒤에. 그동안은 `--offline` |
| `연결 실패: ConnectError`예요 | 인터넷이 끊겼거나 막혀 있어요 | 연결을 확인하고 다시. 그동안은 `--offline` |

## 파일

- [`fortune/`](fortune/): 오늘 끝난 모습의 운세 CLI 전체
  - [`cli.py`](fortune/cli.py) 창구 · [`client.py`](fortune/client.py) 배달 · [`models.py`](fortune/models.py) 검수대 · [`storage.py`](fortune/storage.py) 장부
  - [`test_cli.py`](fortune/test_cli.py) · [`test_client.py`](fortune/test_client.py) · [`test_models.py`](fortune/test_models.py): 테스트 열 개
  - [`fixtures/fortune_sample.json`](fortune/fixtures/fortune_sample.json): `--offline`으로 읽는 견본 답
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day29_slides.pdf`](day29_slides.pdf): 영상 슬라이드 21장(PDF)
- `.env`와 기록 폴더 `fortune/data`는 이 저장소에 **없어요**. 각자 내 컴퓨터에만 만들어요.

## 내일 · Day 30

마지막 날, **미니 프로젝트 ③: GitHub 제출과 30일 회고**예요. 설명서 README를 쓰고, 완성한 **AI 오늘의 운세 CLI**를 GitHub에 제출해요.
