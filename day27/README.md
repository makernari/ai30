# Day 27 · 튼튼한 API 클라이언트: 시간 제한·재시도·테스트

**3부 HTTP와 API** 다섯째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 그제 만든 편지 배달 로봇은 한 번 실패하면 그대로 포기했어요. 오늘은 **시간 제한**과 **재시도**를 넣어 튼튼하게 고치고, **pytest**로 인터넷 없이 확인해요. 오늘 만들 것은 운세 API 클라이언트(`gemini.py`)와 가짜 응답 테스트 다섯 개(`test_gemini.py`)예요.

> 테스트에는 API 키도 인터넷도 필요 없어요. `run.py`에서만 Day 19에 받은 Gemini 키를 써요. 키는 내 컴퓨터의 `.env`에만 넣고, 이 저장소 · 댓글 · 캡처 어디에도 올리지 마세요.

## 0. 그림으로 먼저 — 배달 로봇의 규칙 세 가지

| 규칙 | 로봇이 하는 일 | 코드 |
|---|---|---|
| ① 모래시계 | 모래가 다 떨어지면 답장이 없어도 돌아오기 | `timeout` |
| ② 다시 가기 | 가게가 붐비면 조금 기다렸다 다시 가기, 많아야 세 번. 문 앞에 "3초 뒤에 오세요" 팻말이 있으면 그만큼 기다리기 | 재시도, 팻말은 `Retry-After` 헤더 |
| ③ 가짜 우체통 | 진짜 가게에 가지 않고 마당에서 가짜 답장으로 연습하기 | 테스트, `httpx.MockTransport` |

주소나 열쇠가 틀렸을 때는 다시 가지 않아요. 몇 번을 가도 같으니까요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day27
```

`httpx`와 `python-dotenv`는 앞에서 설치했어요. `pytest`는 5번에서 설치해요.

## 2. 첫 규칙, 모래시계 — timeout.py

[`timeout.py`](timeout.py)

```python
import httpx

url = "https://jsonplaceholder.typicode.com/posts/1"
try:
    httpx.get(url, timeout=0.001)
except httpx.TimeoutException as e:
    print("시간 초과:", type(e).__name__)

response = httpx.get(url, timeout=10)
print("넉넉히 기다리면:", response.status_code)
```

```
python day27/timeout.py
```

```
시간 초과: ConnectTimeout
넉넉히 기다리면: 200
```

- `timeout=0.001`은 1000분의 1초예요. 연결하다가 시간이 다 돼서 `ConnectTimeout`이 났어요.
- `httpx`는 적지 않아도 **5초 동안 아무 소식이 없으면** 그만 기다려요. 그래도 몇 초인지 늘 직접 적어 두세요. 코드만 봐도 기다릴 시간이 보여요.

## 3. 둘째 규칙, 다시 가기 — gemini.py

아무 실패나 다시 가면 안 돼요. 상태 코드를 보고 나눠요.

| 조금 뒤면 나아질 수 있어요 → 다시 가기 | 몇 번을 가도 같아요 → 바로 알리기 |
|---|---|
| `429` 너무 많은 요청 | `400` 요청이 잘못됨 |
| `500` 서버 안 문제 | `403` 권한 없음 |
| `503` 서버가 붐빔 | `404` 없음 |

[Gemini 공식 문서](https://aistudio.google.com/docs/troubleshooting)도 잠깐의 문제(429 · 408 · 500번대)만 다시 시도하고, 400 · 402 · 403은 다시 시도하지 말라고 권해요(2026-12-25 확인). 우리는 그 가운데 세 개만 골랐어요. `429`라도 **하루 한도**를 다 쓴 경우에는 다시 가도 소용없어서, 많아야 세 번만 해 보고 포기해요.

[`gemini.py`](gemini.py)

```python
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
```

**얼마나 기다릴까 — `wait_seconds`**

| 서버의 답장 | 기다릴 시간 |
|---|---|
| `Retry-After: 3` | 3초(서버가 말한 만큼) |
| `Retry-After: 60` | 10초(`min`으로 10초를 넘지 않게 막음) |
| 헤더 없음, 첫 번째 실패(`attempt` 0) | `2 ** 0` = 1초 |
| 헤더 없음, 두 번째 실패(`attempt` 1) | `2 ** 1` = 2초 |
| 헤더 없음, `attempt` 2 | `2 ** 2` = 4초(함수의 계산. `ask`는 마지막 차례에 기다리지 않아서 실제로는 2초까지만) |

`Retry-After`는 서버가 몇 초 뒤에 오라고 알려 주는 HTTP 헤더예요. **늘 오는 건 아니에요.** Gemini 문서에도 이 헤더를 준다는 안내는 없어요. 그래서 있으면 따르고, 없으면 두 배씩 늘려요.

**보내고, 보고, 다시 — `ask`**

1. `for`가 많아야 세 번 돌면서 편지를 보내고 상태 코드를 봐요.
2. `RETRY_STATUS`에 없는 코드면 성공이든 실패든 `break`로 나와요.
3. 있는 코드면 `pause`로 기다렸다가 다시 돌아요. 마지막 차례에는 기다리지 않아요.
4. 반복이 끝나면 `raise_for_status()`가 나쁜 상태 코드를 예외로 알리고, 괜찮으면 답 글을 돌려줘요.

시간 초과는 다시 가지 않고 예외 그대로 알려요.

**가장 헷갈리는 곳 — `pause=time.sleep`**

`pause`는 **기다리는 동작을 갈아 끼우는 자리**예요.

| 언제 | 끼우는 것 | 하는 일 |
|---|---|---|
| 평소 | `time.sleep`(기본값) | 진짜로 그 초만큼 기다리기 |
| 테스트 | `waits.append` | 기다리지 않고, 기다릴 초를 목록 `waits`에 적기만 하기 |

괄호를 붙이지 않고 이름만 넘겨요. 부르는 일은 `ask`가 해요.

## 4. 불러 보기 — run.py

[`run.py`](run.py)

```python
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
```

`.env`는 실습 폴더 **맨 위**(`AI-Dev-30`)에 있어야 해요. 없으면 만들고, `=` 뒤에 [Google AI Studio](https://aistudio.google.com/app/apikey)에서 받은 내 키를 넣어요.

```
GEMINI_API_KEY=여기에_내_키를_넣으세요
```

```
python day27/run.py
```

연습용 가짜 키 `AIzaSy-FAKE-0000-DEMO-KEY-1234`를 둔 채 실행한 실제 결과예요.

```
실패: 상태 코드 400
```

`400`은 다시 가도 같으니 한 번에 끝난 게 맞아요. 진짜 키를 넣으면 이 자리에 운세 한 문장이 나와요. 답은 실행할 때마다 달라요. ([공식 문서](https://aistudio.google.com/docs/api-errors)에는 키 오류가 `401`로 적혀 있지만, 2026-12-25에 가짜 키로 불러 보니 `400`이 왔어요. `401`도 다시 가지 않는 코드예요.)

> 무료 등급에 보낸 내용은 Google의 서비스 개선에 쓰일 수 있어요. 질문에 개인정보나 회사 자료를 넣지 마세요.

## 5. 셋째 규칙, 가짜 답장으로 시험 — pytest

`429`나 `503`이 오면 정말 기다렸다 다시 갈까요? 진짜 서버를 마구 두드려 볼 수도 없고, `503`은 내 마음대로 낼 수도 없어요. 그래서 가짜 답장으로 시험해요. 코드가 약속대로 움직이는지 확인하는 코드가 **테스트**예요.

```
pip install pytest
pytest --version
```

만들 때 설치된 버전은 `pytest 9.2.0`이에요.

- 파일 이름과 함수 이름을 `test_`로 시작하면 pytest가 알아서 찾아 실행해요.
- `assert`는 "이래야 한다"고 적는 확인 한 줄이에요. `assert 1 + 1 == 2`는 조용히 지나가고, `assert 1 + 1 == 3`은 틀렸다고 알려 줘요.

[`test_gemini.py`](test_gemini.py)

```python
import httpx
import pytest
from gemini import ask

GOOD = {"steps": [{"type": "model_output",
                   "content": [{"type": "text", "text": "좋은 하루예요"}]}]}

def fake_client(responses):
    calls = []

    def handler(request):
        response = responses[len(calls)]
        calls.append(response.status_code)
        return response

    return httpx.Client(transport=httpx.MockTransport(handler)), calls

def test_success():
    client, calls = fake_client([httpx.Response(200, json=GOOD)])
    assert ask(client, "fake-key", "질문") == "좋은 하루예요"
    assert calls == [200]

def test_retry_then_success():
    client, calls = fake_client([httpx.Response(429), httpx.Response(200, json=GOOD)])
    waits = []
    assert ask(client, "fake-key", "질문", pause=waits.append) == "좋은 하루예요"
    assert calls == [429, 200]
    assert waits == [1]

def test_retry_after_header():
    client, calls = fake_client([httpx.Response(429, headers={"Retry-After": "3"}),
                                 httpx.Response(200, json=GOOD)])
    waits = []
    ask(client, "fake-key", "질문", pause=waits.append)
    assert waits == [3]

def test_give_up_after_three():
    client, calls = fake_client([httpx.Response(503), httpx.Response(503), httpx.Response(503)])
    waits = []
    with pytest.raises(httpx.HTTPStatusError):
        ask(client, "fake-key", "질문", pause=waits.append)
    assert calls == [503, 503, 503]
    assert waits == [1, 2]

def test_no_retry_on_400():
    client, calls = fake_client([httpx.Response(400)])
    with pytest.raises(httpx.HTTPStatusError):
        ask(client, "fake-key", "질문")
    assert calls == [400]
```

**가짜 우체통 `fake_client`**

- `responses`: 순서대로 넣어 둔 가짜 답장들
- `handler`: 편지가 올 때마다 다음 답장을 꺼내 주고, 상태 코드를 `calls`에 적어요
- `httpx.MockTransport(handler)`: 진짜 인터넷 대신 가짜 우체통으로 가게 해요

**테스트 다섯 개**

| 테스트 | 넣어 둔 답장 | 이래야 통과 |
|---|---|---|
| `test_success` | 200 | 한 번에 끝 |
| `test_retry_then_success` | 429 → 200 | `waits == [1]` |
| `test_retry_after_header` | 429(`Retry-After: 3`) → 200 | `waits == [3]` |
| `test_give_up_after_three` | 503 → 503 → 503 | 에러가 나고 `waits == [1, 2]` |
| `test_no_retry_on_400` | 400 | 에러가 나고 `calls == [400]` |

`with pytest.raises(httpx.HTTPStatusError):` 아래에서는 적어 둔 에러가 **나야** 통과예요. 안 나면 실패예요.

```
pytest day27 -q
```

```
.....                                                                  [100%]
5 passed in 0.02s
```

점 하나가 통과한 테스트 하나예요. `in` 뒤의 시간은 실행할 때마다 조금씩 달라요. `pause` 자리에 가짜를 끼운 덕분에 한 번도 기다리지 않아서 1초도 안 걸려요. `-q` 대신 `-v`를 쓰면 테스트 이름이 하나씩 보여요.

## 6. 일부러 틀려 보기

`test_gemini.py` 43번 줄을 `assert waits == [1, 1]`로 잘못 적고 다시 돌려요.

```
...F.                                                                  [100%]
(가운데 줄임)
>       assert waits == [1, 1]
E       assert [1, 2] == [1, 1]
E         
E         At index 1 diff: 2 != 1
E         Use -v to get more diff

day27/test_gemini.py:43: AssertionError
FAILED day27/test_gemini.py::test_give_up_after_three - assert [1, 2] == [1, 1]
1 failed, 4 passed in 0.05s
```

아래에서부터 읽어요.

1. **맨 아래 줄**: 하나 실패, 넷 통과
2. **`FAILED` 옆**: 실패한 테스트 이름
3. **`>` 줄**: 문제의 `assert`
4. **`E` 줄**: 이유. 실제 값은 `[1, 2]`인데 기대는 `[1, 1]`이라 인덱스 1, 곧 둘째 칸이 달라요

이번에는 코드가 아니라 **테스트의 기대값**이 틀렸어요. `[1, 2]`로 되돌리면 다시 `5 passed`예요.

## 7. 운세 프로젝트에서는

오늘 만든 `day27/gemini.py`가 내일 `fortune/client.py`가 돼요. 운세를 JSON으로 받도록 조금만 고쳐요.

- **[추가]** 구글의 공식 파이썬 도구 `google-genai`는 이런 재시도를 알아서 해 줘요. 우리는 원리를 알려고 직접 만들었어요.
- **[추가]** 비동기 판은 어제 본 `httpx.AsyncClient`로 만들 수 있어요.

## 8. 퀴즈

서버가 `429` 답장에 `Retry-After: 60`을 붙여 보냈어요. `wait_seconds`는 몇 초를 기다리라고 할까요?([`quiz.py`](quiz.py))

```python
from gemini import wait_seconds
import httpx

print(wait_seconds(httpx.Response(429, headers={"Retry-After": "60"}), 0))
```

1. 60초
2. 10초
3. 1초

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번, 10초**예요. `min(int(retry_after), 10)`으로 10초를 넘지 않게 막아 뒀어요. 너무 오래 세워 두느니, 짧게 기다려 보고 안 되면 실패를 알리는 편이 나아요.

```
10
```

</details>

## 9. 오늘의 미션

1. `gemini.py`와 `test_gemini.py`를 따라 쓰고 **`5 passed`** 확인하기
2. `day27/test_mission.py`를 만들어 **`wait_seconds`만 시험하는 테스트 두 개** 쓰기. 1 · 2 · 4초로 늘어나는지, `Retry-After`가 5면 5가 나오는지 확인해요. `pytest day27 -q`에서 **`7 passed`**가 나오면 성공이에요
3. 진짜 키로 `python day27/run.py`를 실행해 운세 한 문장 받기. 영상 댓글에 `Day 27 완료`와 내 passed 숫자 남기기(키는 쓰지 않기)

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

②의 예시는 [`mission_example.py`](mission_example.py)예요. 내 실습 폴더에는 **`test_mission.py`**라는 이름으로 저장해야 pytest가 찾아요.

```python
import httpx
from gemini import wait_seconds

def test_wait_doubles():
    plain = httpx.Response(503)
    assert wait_seconds(plain, 0) == 1
    assert wait_seconds(plain, 1) == 2
    assert wait_seconds(plain, 2) == 4

def test_wait_follows_server():
    assert wait_seconds(httpx.Response(429, headers={"Retry-After": "5"}), 0) == 5
```

```
.......                                                                [100%]
7 passed in 0.02s
```

이 저장소에서는 이름이 `test_`로 시작하지 않아 `pytest day27 -q`를 하면 `5 passed`가 나와요. 예시만 돌려 보려면 파일을 콕 집어 주세요.

```
pytest day27/mission_example.py -q
```

</details>

미션까지 마치면 설치 목록을 고치고 커밋으로 기록해요.

```
pip freeze > requirements.txt
git add day27 requirements.txt
git commit -m "Day 27: 재시도하는 클라이언트와 테스트"
```

pytest가 만드는 `.pytest_cache` 폴더는 스스로 Git에서 빠져요. `.gitignore`는 그대로 둬도 돼요.

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `command not found: pytest` | `(.venv)`가 꺼졌거나 아직 설치하지 않았어요 | 새 터미널에서 `(.venv)` 확인 후 `pip install pytest` |
| `no tests ran` | 파일 이름이나 함수 이름이 `test_`로 시작하지 않아요 | `test_gemini.py`, `def test_success():`처럼 고치기 |
| `ERROR: file or directory not found: day27` | 터미널이 `AI-Dev-30` 폴더가 아니에요 | VS Code로 `AI-Dev-30`을 열고 새 터미널에서 다시 |
| `ModuleNotFoundError: No module named 'gemini'` | `gemini.py`가 `test_gemini.py`와 같은 폴더에 없어요 | 두 파일을 모두 `day27`에 두기 |
| 테스트가 몇 초씩 걸리고 `assert [] == [1]`이 나와요 | `pause=waits.append`를 빼먹어서 진짜로 기다렸어요 | `ask(...)` 끝에 `pause=waits.append` 넣기 |
| `TypeError: list.append() takes exactly one argument (0 given)` | `waits.append()`처럼 괄호를 붙였어요 | 괄호 없이 `pause=waits.append` |
| `IndexError: list index out of range`(`handler` 안) | 넣어 둔 가짜 답장보다 편지를 더 많이 보냈어요 | `503`은 세 번 가니 답장도 세 통 넣기 |
| `Failed: DID NOT RAISE HTTPStatusError` | 에러가 나야 하는데 나지 않았어요 | 넣어 둔 답장의 상태 코드와 `gemini.py`의 `raise_for_status()` 확인 |
| `timeout.py`에서 두 번째 줄 대신 에러가 나요 | 인터넷이 끊겼거나 많이 느려요 | 연결을 확인하고 다시 |
| `GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.` | `.env`가 없거나 이름이 달라요 | `.env`가 `AI-Dev-30` 맨 위에 있는지, 이름 철자가 같은지 확인 |
| `run.py`가 `400`이나 `401`이에요 | 가짜 키가 그대로 있거나 키를 잘못 붙였어요 | `.env`의 키를 다시 붙여 넣고 저장 |
| `run.py`가 조금 기다리다 `429`로 끝나요 | 세 번 가 봐도 무료 한도에 걸렸어요 | 잠시 뒤 다시. 하루 한도라면 초기화된 뒤에 |
| `run.py`가 `httpx.ReadTimeout`으로 멈춰요 | 30초 동안 답이 없었어요. 시간 초과는 다시 가지 않아요 | 잠시 뒤 다시 실행하거나 `timeout`을 늘리기 |

## 파일

- [`timeout.py`](timeout.py): 시간 제한 비교
- [`gemini.py`](gemini.py) · [`run.py`](run.py): 다시 가 보는 클라이언트와 불러 보기(키는 `.env`에서 읽어요)
- [`test_gemini.py`](test_gemini.py): 가짜 응답 테스트 다섯 개
- [`quiz.py`](quiz.py) · [`mission_example.py`](mission_example.py): 퀴즈 코드와 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day27_slides.pdf`](day27_slides.pdf): 영상 슬라이드 20장(PDF)
- `.env`는 이 저장소에 **없어요**. 각자 내 컴퓨터에만 만들어요.

## 내일 · Day 28

**미니 프로젝트 ①: AI API로 CLI 도구 만들기**예요. 지금까지 만든 부품으로 **AI 오늘의 운세 CLI**를 조립해요. 넷째 주를 완주하는 날이에요.
