# Day 25 · Python으로 API 호출하기

**3부 HTTP와 API** 셋째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 지금까지는 브라우저가 편지를 대신 보내 줬지만, 오늘은 **파이썬 코드가 직접** 보내요. 연습용 API를 부르고, 마지막에는 **Gemini에게 첫 질문**을 보내요.

> 1~7번은 API 키가 필요 없어요. 8번에서만 Day 19에 받은 Gemini 키를 써요. 키는 내 컴퓨터의 `.env`에만 넣고, 이 저장소 · 댓글 · 캡처 어디에도 올리지 마세요.

## 0. 그림으로 먼저 — 편지 배달 로봇

| 그림 | 코드 | 하는 일 |
|---|---|---|
| 배달 로봇 | `requests` · `httpx` | HTTP 요청을 대신 보내 주는 패키지 |
| 모래시계 | `timeout` | 이만큼 소식이 없으면 그만 기다리기 |
| 도장 | `response.status_code` | 상태 코드. **가장 먼저** 봐요 |
| 딱지 | `response.headers` | 본문 형식 같은 덧붙임 |
| 속지 | `response.json()` | 본문 JSON을 딕셔너리나 리스트로 |

## 1. 매일 시작 순서와 설치

VS Code로 `AI-Dev-30` 폴더를 열고 새 터미널에서 `(.venv)`를 확인해요.

```
mkdir day25
pip install requests httpx
pip show requests httpx
```

만들 때 설치된 버전은 requests `2.34.2`, httpx `0.29.0`이에요. 이 강의는 내일 배울 비동기까지 되는 **httpx**를 기본으로 써요.

## 2. 첫 요청 — get_httpx.py

[`get_httpx.py`](get_httpx.py)

```python
import httpx

url = "https://jsonplaceholder.typicode.com/posts/1"
response = httpx.get(url, timeout=10)
print("상태 코드:", response.status_code)
print("본문 형식:", response.headers["Content-Type"])
data = response.json()
print(type(data).__name__, "| 제목:", data["title"][:20])
```

```
python day25/get_httpx.py
```

```
상태 코드: 200
본문 형식: application/json; charset=utf-8
dict | 제목: sunt aut facere repe
```

[`get_requests.py`](get_requests.py)는 같은 일을 `requests`로 한 거예요. 이름 두 군데만 다르고 출력 세 줄이 같아요.

**timeout은 늘 적어요.** `timeout=10`은 10초 동안 아무 소식이 없으면 그만 기다리라는 뜻이에요. `requests`는 적지 않으면 끝없이 기다릴 수 있고, `httpx`는 기본이 5초예요.

## 3. 일부러 틀려 보기 — oops.py

없는 글 9999를 그냥 읽어요([`oops.py`](oops.py)).

```python
import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/posts/9999", timeout=10)
print("상태 코드:", response.status_code)
data = response.json()
print("제목:", data["title"])
```

```
상태 코드: 404
Traceback (most recent call last):
  File ".../AI-Dev-30/day25/oops.py", line 6, in <module>
    print("제목:", data["title"])
                   ~~~~^^^^^^^^^
KeyError: 'title'
```

잘못은 없는 글을 달라고 한 **3번째 줄의 요청**인데, 에러는 제목을 꺼내는 **6번째 줄**에서 났어요. `404`도 답장이라서 파이썬은 멈춰 주지 않아요. 그래서 도장을 먼저 검사해요.

## 4. 도장 먼저 — check.py

[`check.py`](check.py)

```python
import httpx

for number in [1, 9999]:
    url = f"https://jsonplaceholder.typicode.com/posts/{number}"
    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()
        print(number, "성공:", response.json()["title"][:20])
    except httpx.HTTPStatusError as e:
        print(number, "실패: 상태 코드", e.response.status_code)
```

```
1 성공: sunt aut facere repe
9999 실패: 상태 코드 404
```

`raise_for_status()`는 상태 코드가 200번대가 아니면 그 자리에서 예외를 일으켜요. Day 13의 `try` · `except`로 받아요.

## 5. 조건 붙여 여러 개 받기 — posts.py

[`posts.py`](posts.py)

```python
import httpx
from pydantic import BaseModel

class Post(BaseModel):
    userId: int
    id: int
    title: str
    body: str

url = "https://jsonplaceholder.typicode.com/posts"
response = httpx.get(url, params={"userId": 1}, timeout=10)
response.raise_for_status()
print("보낸 주소:", response.url)
posts = [Post.model_validate(item) for item in response.json()]
print(len(posts), "개 | 첫 글 번호:", posts[0].id)
```

```
보낸 주소: https://jsonplaceholder.typicode.com/posts?userId=1
10 개 | 첫 글 번호: 1
```

- `params`에 딕셔너리를 넘기면 주소 끝에 `?userId=1`이 알아서 붙어요.
- 받은 글은 Day 15의 Pydantic으로 하나씩 검사해요.

## 6. 픽스처 — save.py · offline.py

**픽스처**(fixture)는 저장해 둔 견본 응답이에요. 한 번 받아서 서랍에 넣어 두고, 인터넷 없이 꺼내 읽어요.

[`save.py`](save.py)

```python
import json
from pathlib import Path
import httpx

folder = Path(__file__).parent / "fixtures"
folder.mkdir(exist_ok=True)
response = httpx.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
response.raise_for_status()
path = folder / "post_1.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(response.json(), f, ensure_ascii=False, indent=2)
print("저장:", path.name)
```

```
저장: post_1.json
```

[`offline.py`](offline.py)에는 `import httpx`가 없어요.

```python
import json
from pathlib import Path

path = Path(__file__).parent / "fixtures" / "post_1.json"
with open(path, encoding="utf-8") as f:
    data = json.load(f)
print("인터넷 없이 읽음:", data["id"], data["title"][:20])
```

```
인터넷 없이 읽음: 1 sunt aut facere repe
```

- 연습할 때마다 남의 서버를 부르지 않아도 돼요.
- 인터넷이나 무료 한도와 상관없이 같은 입력으로 되풀이할 수 있어요.

이 폴더에도 [`fixtures/post_1.json`](fixtures/post_1.json)을 넣어 뒀어요. 연습용 서버 [JSONPlaceholder](https://jsonplaceholder.typicode.com/)의 공개 데이터예요.

## 7. 속지를 담아 보내기 — post_demo.py

[`post_demo.py`](post_demo.py)

```python
import httpx

url = "https://jsonplaceholder.typicode.com/posts"
letter = {"title": "오늘의 운세", "body": "작은 도전이 큰 기쁨이 돼요", "userId": 1}
response = httpx.post(url, json=letter, timeout=10)
print("상태 코드:", response.status_code)
print(response.json())
```

```
상태 코드: 201
{'title': '오늘의 운세', 'body': '작은 도전이 큰 기쁨이 돼요', 'userId': 1, 'id': 101}
```

`201`은 새로 만들었다는 도장이에요. 다만 연습용 서버는 받는 척만 하고 실제로 저장하지 않아요.

## 8. Gemini에 첫 질문 — ask_gemini.py

### .env에 내 키를 넣는 방법

1. [Google AI Studio의 API 키 페이지](https://aistudio.google.com/app/apikey)에서 키를 만들어 복사해요(Day 19).
2. 실습 폴더 **맨 위**(`AI-Dev-30`)의 `.env`를 열어요. 없으면 만들어요. `day25` 안이 아니에요.
3. 아래 한 줄에서 `=` 뒤를 내 키로 바꾸고 저장해요. 띄어쓰기와 따옴표는 넣지 않아요.

```
GEMINI_API_KEY=여기에_내_키를_넣으세요
```

4. `.gitignore`에 `.env`가 있는지 확인해요(Day 20). 있으면 커밋에 들어가지 않아요.

### 편지 네 칸

[`ask_gemini.py`](ask_gemini.py)

```python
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
```

| 칸 | 내용 |
|---|---|
| 주소 | Gemini의 **Interactions API**. 공식 문서가 새 프로젝트에 권하는 방식이에요 |
| 메서드 | `POST` |
| 헤더 | `x-goog-api-key`에 키. 주소에는 넣지 않아요 |
| 본문 | `model`과 `input` 두 칸 |

가볍고 빠른 모델이에요. 그래도 사람이 몰리면 늦을 수 있어서 `timeout=30`으로 넉넉히 줬어요.

### 가짜 키면 400

`.env`에 연습용 가짜 키 `AIzaSy-FAKE-0000-DEMO-KEY-1234`를 둔 채 실행한 실제 결과예요.

```
상태 코드: 400
요청이 실패했어요. 키와 주소를 확인하세요.
```

[공식 문서](https://aistudio.google.com/docs/api-errors)에는 키 오류가 `401`로 적혀 있지만, 2026-12-25에 가짜 키로 불러 보니 `400`이 왔어요. 둘 다 400번대, **요청한 쪽에서 고칠 일**이에요.

### 진짜 키면

상태 코드 `200` 다음 줄에 운세 한 문장이 나와요. 답은 실행할 때마다 달라요. 영상과 실행 기록에는 가짜 키 결과만 있으니, 진짜 답은 내 화면에서 확인해요.

글은 `steps` 목록에서 `type`이 `model_output`인 것의 `content` 첫 칸 `text`에 있어요. 앞에 다른 단계가 섞여 올 수 있어서 첫 칸으로 정해 두지 않고 찾아요.

### 무료 한도와 데이터 사용

- **데이터**: 무료 등급에 보낸 내용과 받은 답은 Google의 서비스 개선에 쓰일 수 있고, 사람이 읽어 볼 수도 있어요. 이름 · 생년월일 같은 개인정보나 회사 자료는 넣지 마세요. ([약관](https://aistudio.google.com/docs/terms))
- **한도**: 넘으면 `429`가 와요. 한도는 키가 아니라 **프로젝트 단위**라, 같은 프로젝트에서 키를 더 만들어도 늘지 않아요. 내 한도 숫자는 AI Studio에서 확인해요. ([한도 안내](https://aistudio.google.com/docs/rate-limits))
- **모델 이름**: `gemini-3.5-flash-lite`는 2026-12-27에 확인한 이름이에요. 바뀔 수 있으니 안 되면 [모델 문서](https://aistudio.google.com/docs/models)를 봐요.

## 9. 퀴즈

없는 글 9999를 `httpx.get`으로 읽으면 어떻게 될까요?([`quiz.py`](quiz.py))

```python
import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/posts/9999", timeout=10)
print(response.status_code, response.json())
```

1. 파이썬 에러가 나서 멈춘다
2. 에러 없이 상태 코드 `404`와 빈 딕셔너리가 온다
3. 한참 기다리다 타임아웃이 난다

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. 못 찾았다는 답장도 제때 온 답장이라서 에러도 타임아웃도 아니에요.

```
404 {}
```

</details>

## 10. 오늘의 미션

1. `get_httpx.py`를 따라 쓰고 실행해 **상태 코드 200** 보기
2. `mission.py`를 만들어 `/comments`에 `params`로 `postId` 1을 넘기기. `5 개 | 첫 댓글 번호: 1`이 나오면 돼요
3. `ask_gemini.py`의 질문을 **내 별자리**로 바꿔 운세 한 문장 받기. 영상 댓글에 `Day 25 완료` 남기기(받은 운세는 적어도 좋지만 **키는 절대 적지 않기**)

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

2. [`mission_example.py`](mission_example.py)

```python
import httpx

url = "https://jsonplaceholder.typicode.com/comments"
response = httpx.get(url, params={"postId": 1}, timeout=10)
response.raise_for_status()
comments = response.json()
print(len(comments), "개 | 첫 댓글 번호:", comments[0]["id"])
```

```
5 개 | 첫 댓글 번호: 1
```

3. `input`의 `물병자리`만 내 별자리로 바꾸면 돼요.

</details>

미션까지 마치면 설치 목록을 고치고 커밋으로 기록해요.

```
pip freeze > requirements.txt
git add day25 requirements.txt
git commit -m "Day 25: 파이썬으로 API 호출"
```

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `ModuleNotFoundError: No module named 'httpx'` | `(.venv)`가 꺼졌거나 설치하지 않았어요 | 새 터미널에서 `(.venv)` 확인 후 `pip install requests httpx` |
| `AttributeError: module 'httpx' has no attribute 'get'` | 내 폴더에 `httpx.py`라는 파일을 만들었어요 | 파일 이름을 `get_httpx.py`로 바꾸기 |
| `KeyError: 'title'` | 없는 글을 읽었어요(`oops.py`에서는 정상) | 상태 코드부터 확인. `raise_for_status()` 넣기 |
| `httpx.ConnectError` | 인터넷이 끊겼거나 주소가 틀렸어요 | 연결과 주소 철자 확인. `offline.py`는 인터넷 없이도 돼요 |
| `httpx.ReadTimeout` | 정한 시간 동안 소식이 없었어요 | 잠시 뒤 다시. Gemini라면 `timeout=60`으로 늘려 보기 |
| `offline.py`에서 `FileNotFoundError` | 픽스처를 아직 만들지 않았어요 | `save.py`를 먼저 실행 |
| `GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.` | `.env`가 없거나 이름이 달라요 | `.env`가 `AI-Dev-30` 맨 위에 있는지, 이름 철자가 같은지 확인 |
| Gemini가 `400`이나 `401`이에요 | 가짜 키가 그대로 있거나 키를 잘못 붙였어요 | `.env`의 키를 다시 붙여 넣고 저장 |
| Gemini가 `404`예요 | 모델 이름이나 주소가 틀렸어요 | 코드의 철자와 공식 문서의 모델 이름 확인 |
| Gemini가 `429`예요 | 무료 한도를 넘었어요 | 잠시 뒤 다시. 하루 한도라면 초기화된 뒤에 |

## 파일

- [`get_httpx.py`](get_httpx.py) · [`get_requests.py`](get_requests.py): 첫 요청, 두 패키지 비교
- [`oops.py`](oops.py) · [`check.py`](check.py): 일부러 틀려 보기와 도장 검사
- [`posts.py`](posts.py): 조건 붙이기와 Pydantic 검사
- [`save.py`](save.py) · [`offline.py`](offline.py) · [`fixtures/post_1.json`](fixtures/post_1.json): 픽스처 만들고 읽기
- [`post_demo.py`](post_demo.py): 속지를 담아 보내기
- [`ask_gemini.py`](ask_gemini.py): Gemini에 첫 질문(키는 `.env`에서 읽어요)
- [`quiz.py`](quiz.py) · [`mission_example.py`](mission_example.py): 퀴즈 코드와 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day25_slides.pdf`](day25_slides.pdf): 영상 슬라이드 21장(PDF)
- `.env`는 이 저장소에 **없어요**. 각자 내 컴퓨터에만 만들어요.

## 내일 · Day 26

**비동기 async/await**를 배워요. 기다리는 동안 다른 일을 하는 법이에요. 걸린 시간을 재서 비교해 봐요.
