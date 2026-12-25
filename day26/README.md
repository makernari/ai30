# Day 26 · 비동기 async/await: 기다리는 동안 다른 일 하기

**3부 HTTP와 API** 넷째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 어제 Gemini에게 질문을 보낸 뒤, 답이 올 때까지 프로그램은 가만히 멈춰 있었어요. 오늘은 그 **기다리는 시간을 겹치는** 방법, 비동기를 배워요. 운세 세 개를 하나씩 기다릴 때(3.0초)와 함께 기다릴 때(1.0초)를 직접 재서 비교해요.

> 오늘은 API 키가 필요 없어요. 남의 서버에 부담을 주지 않도록, 내 컴퓨터에서 1초씩 쉬는 것으로 기다림을 흉내 내요.

## 0. 그림으로 먼저 — 찻주전자 세 개, 코비는 한 명

운세 가게에 손님 세 명이 와서 코비가 차를 끓여요.

| 장면 | 하는 일 | 걸린 시간 |
|---|---|---|
| ① 하나씩 | 주전자 하나를 올리고 끓을 때까지 그 앞에 서 있기 | 1초 × 3 = 3초 |
| ② 함께 올리기 | 세 주전자를 한꺼번에 불에 올리기 | |
| ③ 끓는 대로 따르기 | 주전자 사이를 돌아보다가 끓은 것부터 따르기 | 1초면 끝 |

코비가 늘어난 게 아니에요. **기다리는 시간을 겹친** 거예요.

| 찻주전자 | 파이썬 | 뜻 |
|---|---|---|
| 주전자 끓이기 한 건 | **코루틴** (`async def`로 만든 일) | 중간에 멈췄다가 나중에 이어 갈 수 있는 일 |
| "끓을 동안 다른 주전자 보고 올게" | **`await`** | 기다리는 동안 자리를 비키는 표시 |
| 주전자를 돌아보는 순찰 | **이벤트 루프** | 비켜 준 사이에 다음 일을 고르기. `asyncio.run()`이 시작시켜요 |
| 세 주전자를 한꺼번에 불에 | **`asyncio.gather()`** | 여러 일을 함께 기다리고 결과를 모으기 |

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day26
```

새로 설치할 것은 없어요. `asyncio`와 `time`은 파이썬에 들어 있고, `httpx`는 어제 설치했어요.

## 2. 하나씩 기다리기 — one_by_one.py

[`one_by_one.py`](one_by_one.py)

```python
import time

def draw(sign):
    time.sleep(1)
    return f"{sign} 운세 완성"

start = time.perf_counter()
for sign in ["양자리", "게자리", "물병자리"]:
    print(draw(sign))
print(f"걸린 시간: {time.perf_counter() - start:.1f}초")
```

```
python day26/one_by_one.py
```

```
양자리 운세 완성
게자리 운세 완성
물병자리 운세 완성
걸린 시간: 3.0초
```

- `time.sleep(1)`: 1초 쉬기. 서버의 답을 기다리는 흉내예요.
- `time.perf_counter()`: 스톱워치. 시작과 끝에 한 번씩 눌러 **차이**를 봐요.
- `:.1f`: 소수 첫째 자리까지만 보여 달라는 표시예요.

글자가 1초에 한 줄씩 나와요.

## 3. async를 붙여 보기 — await_each.py

[`await_each.py`](await_each.py)

```python
import asyncio
import time

async def draw(sign):
    await asyncio.sleep(1)
    return f"{sign} 운세 완성"

async def main():
    start = time.perf_counter()
    for sign in ["양자리", "게자리", "물병자리"]:
        print(await draw(sign))
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())
```

```
양자리 운세 완성
게자리 운세 완성
물병자리 운세 완성
걸린 시간: 3.0초
```

바뀐 곳은 세 가지예요.

| 바뀐 곳 | 뜻 |
|---|---|
| `async def` 두 곳 | `draw`와 `main`을 코루틴 함수로 |
| `await` 두 곳 | 기다림이 생기는 줄에서 자리 비켜 주기 |
| `asyncio.run(main())` | 이벤트 루프를 시작해 `main` 실행하기 |

그런데 **여전히 3.0초**예요. `for` 안에서 하나씩 `await` 했기 때문이에요. 불에 올린 주전자가 하나뿐이라, 비켜 줘도 돌아볼 다른 주전자가 없어요. `async`를 붙였다고 저절로 빨라지지 않아요.

## 4. 함께 기다리기 — together.py

[`together.py`](together.py)에서 달라진 곳은 `main` 안이에요.

```python
async def main():
    start = time.perf_counter()
    results = await asyncio.gather(draw("양자리"), draw("게자리"), draw("물병자리"))
    for result in results:
        print(result)
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")
```

```
양자리 운세 완성
게자리 운세 완성
물병자리 운세 완성
걸린 시간: 1.0초
```

- `asyncio.gather(...)`는 세 주전자를 한꺼번에 불에 올리고, 모두 끝나면 결과를 **리스트**로 모아 줘요.
- 결과는 끝난 순서가 아니라 **넣은 순서**대로 돌아와요.
- 이번에는 글자 세 줄이 한꺼번에 나와요.

```
하나씩  [양자리 1초][게자리 1초][물병자리 1초]   → 3.0초
함께    [양자리 1초]
        [게자리 1초]
        [물병자리 1초]                           → 1.0초
```

**비동기**는 기다릴 때 비켜 줄 수 있게 코드를 쓰는 방식이고, **동시**는 그 덕분에 여러 일이 겹쳐서 함께 진행되는 모습이에요.

## 5. 일부러 틀려 보기 — oops.py

[`oops.py`](oops.py)는 `draw` 앞의 `await`를 빼먹었어요.

```python
async def main():
    result = draw("양자리")
    print(result)
```

```
<coroutine object draw at 0x10a29eb50>
.../python3.15/asyncio/events.py:94: RuntimeWarning: coroutine 'draw' was never awaited
  self._context.run(self._callback, *self._args)
RuntimeWarning: Enable tracemalloc to get the object allocation traceback
```

1. 운세 대신 `<coroutine object …>`가 나왔어요. 코루틴 함수는 부르기만 하면, 아직 불에 올리지 않은 주전자만 건네줘요. `0x…` 숫자는 실행할 때마다 달라요.
2. 맨 아래 줄은 더 자세히 추적하는 방법 안내예요.
3. 핵심은 그 위, `RuntimeWarning`이 **처음 나온 줄**이에요. `draw`를 한 번도 `await` 하지 않았다는 뜻이에요.

에러가 아니라 **경고**라서 프로그램은 끝까지 돌아요. 그래서 놓치기 쉬워요. `result = await draw("양자리")`로 고치면 돼요. (터미널에 따라 경고가 `<coroutine …>` 줄보다 먼저 보일 수도 있어요.)

## 6. 함정 — block.py

[`block.py`](block.py)는 `gather`까지 제대로 썼는데 `draw` 안이 `time.sleep(1)`이에요.

```python
async def draw(sign):
    time.sleep(1)
    return f"{sign} 운세 완성"
```

```
3 개 완성
걸린 시간: 3.0초
```

`time.sleep`은 자리를 비켜 주지 않아요. 코비가 첫 주전자 앞에 꼼짝 않고 서 있으니 순찰을 못 돌아요. [파이썬 공식 문서](https://docs.python.org/3/library/asyncio-dev.html)도 이렇게 자리를 막는 코드를 이벤트 루프에서 직접 부르지 말라고 해요.

`async` 안에서는 비켜 주는 짝을 골라 써요.

| 자리를 막아요 | 비켜 줘요 |
|---|---|
| `time.sleep(1)` | `await asyncio.sleep(1)` |
| `httpx.get(url)` | `httpx.AsyncClient`의 `await client.get(url)` |

**언제 쓸까요?** API 답을 기다리거나 여러 주소에서 데이터를 받는 것처럼 **기다림이 많은 일**에 써요. 계산이 오래 걸리는 일은 겹칠 기다림이 없어서 비동기로 빨라지지 않아요.

## 7. [추가] 진짜 요청 세 건을 함께 — three_posts.py

[`three_posts.py`](three_posts.py)는 연습용 서버 [JSONPlaceholder](https://jsonplaceholder.typicode.com/)에서 1 · 2 · 3번 글을 함께 받아요.

```python
import asyncio
import time
import httpx

async def get_id(client, number):
    url = f"https://jsonplaceholder.typicode.com/posts/{number}"
    response = await client.get(url)
    response.raise_for_status()
    return response.json()["id"]

async def main():
    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=10) as client:
        ids = await asyncio.gather(get_id(client, 1), get_id(client, 2), get_id(client, 3))
    print("받은 글 번호:", ids)
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())
```

```
받은 글 번호: [1, 2, 3]
걸린 시간: 0.2초
```

- 걸린 시간 `0.2초`는 강의를 만든 컴퓨터의 값이에요. 인터넷에서 받아 오기 때문에 **컴퓨터와 인터넷 상태마다 달라요.** 글 번호가 `[1, 2, 3]`으로 나오면 성공이에요.
- `async with`는 Day 16의 `with open`처럼, 다 쓰면 알아서 닫아 주는 `with`의 async 판이에요.
- 여럿이 함께 쓰는 연습용 서버예요. 세 건만 받고, 여러 번 되풀이하지 마세요.

## 8. 운세 프로젝트에서는

**AI 오늘의 운세**는 별자리 하나를 받아 Gemini에게 **한 번만** 물어요. 겹칠 기다림이 없으니, 내일부터 만드는 클라이언트는 어제처럼 보통 방식 `httpx`로 만들어요.

비동기는 열두 별자리 운세를 한꺼번에 받고 싶을 때 쓸 수 있어요(추가 과제). 다만 한꺼번에 많이 물으면 무료 한도를 넘어 `429`가 돌아올 수 있어요.

## 9. 퀴즈

1초짜리 둘과 2초짜리 하나를 함께 기다리면 걸린 시간은 얼마일까요?([`quiz.py`](quiz.py))

```python
import asyncio
import time

async def wait(seconds):
    await asyncio.sleep(seconds)
    return seconds

async def main():
    start = time.perf_counter()
    await asyncio.gather(wait(1), wait(1), wait(2))
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())
```

1. 4초
2. 2초
3. 1초

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번, 2초**예요. 모두 더한 4초가 아니라, **가장 오래 걸리는 것만큼만** 걸려요.

```
걸린 시간: 2.0초
```

</details>

## 10. 오늘의 미션

1. `one_by_one.py`와 `together.py`를 따라 쓰고 **걸린 시간 비교**하기
2. `mission.py`를 만들어 **별자리 다섯 개**를 `gather`로 함께 기다리기. `5 개 완성`과 `걸린 시간: 1.0초`가 나오면 돼요
3. `block.py`의 `time.sleep(1)`을 `await asyncio.sleep(1)`로 고쳐 **1초**가 되는지 확인하기. 영상 댓글에 `Day 26 완료`와 내 걸린 시간 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

1. `3.0초`와 `1.0초`. 컴퓨터에 따라 끝자리가 조금 다를 수 있어요.
2. [`mission_example.py`](mission_example.py)

```python
import asyncio
import time

async def draw(sign):
    await asyncio.sleep(1)
    return f"{sign} 운세 완성"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(
        draw("양자리"), draw("황소자리"), draw("쌍둥이자리"), draw("게자리"), draw("사자자리")
    )
    print(len(results), "개 완성")
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())
```

```
5 개 완성
걸린 시간: 1.0초
```

3. `draw` 안의 한 줄만 바꾸면 돼요.

```python
async def draw(sign):
    await asyncio.sleep(1)
    return f"{sign} 운세 완성"
```

```
3 개 완성
걸린 시간: 1.0초
```

</details>

미션까지 마치면 커밋으로 기록해요.

```
git add day26
git commit -m "Day 26: 비동기로 함께 기다리기"
```

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `<coroutine object draw at 0x…>`가 나와요 | 코루틴을 부르기만 하고 `await`를 빼먹었어요 | `await draw("양자리")`처럼 앞에 `await` 붙이기 |
| `RuntimeWarning: coroutine '…' was never awaited` | 위와 같아요. 따옴표 안이 빼먹은 함수 이름이에요 | 그 함수를 부르는 곳에 `await`. `main`이라면 `asyncio.run(main())`으로 실행 |
| `SyntaxError: 'await' outside async function` | 보통 `def` 안에서 `await`를 썼어요 | `def`를 `async def`로 바꾸기 |
| `SyntaxError: 'await' outside function` | 함수 밖에서 `await`를 썼어요 | `async def main():` 안으로 옮기고 `asyncio.run(main())` |
| `gather`를 썼는데도 3초예요 | `async def` 안에 `time.sleep`이 있어요 | `await asyncio.sleep(1)`로 바꾸기 |
| async로 바꿨는데 그대로 3초예요 | `for` 안에서 하나씩 `await` 했어요(`await_each.py`에서는 정상) | `asyncio.gather(...)`로 묶기 |
| `TypeError: … unhashable type: 'list'` | `gather`에 대괄호로 묶은 리스트를 넣었어요 | `gather(draw("양자리"), draw("게자리"))`처럼 쉼표로 나란히 넣기 |
| `TypeError: … a coroutine or an awaitable is required` | `asyncio.run(main)`처럼 괄호를 빼먹었어요 | `asyncio.run(main())` |
| `TypeError: 'Response' object can't be awaited` | `await httpx.get(...)`이라고 썼어요 | `AsyncClient`를 열고 `await client.get(...)` |
| `NameError: name 'asyncio' is not defined` | 맨 위 `import asyncio`가 없어요 | 첫 줄에 `import asyncio` 넣기 |
| `AttributeError: module 'asyncio' has no attribute 'run'` | 내 폴더에 `asyncio.py`라는 파일을 만들었어요 | 파일 이름을 `together.py`처럼 바꾸기 |
| `three_posts.py`에서 `ModuleNotFoundError: No module named 'httpx'` | `(.venv)`가 꺼졌거나 어제 설치하지 않았어요 | 새 터미널에서 `(.venv)` 확인 후 `pip install httpx` |

## 파일

- [`one_by_one.py`](one_by_one.py) · [`await_each.py`](await_each.py) · [`together.py`](together.py): 하나씩 3.0초 → 함께 1.0초
- [`oops.py`](oops.py) · [`block.py`](block.py): 일부러 틀려 보기와 함정
- [`three_posts.py`](three_posts.py): [추가] 연습용 서버에서 글 세 건 함께 받기
- [`quiz.py`](quiz.py) · [`mission_example.py`](mission_example.py): 퀴즈 코드와 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day26_slides.pdf`](day26_slides.pdf): 영상 슬라이드 19장(PDF)

## 내일 · Day 27

**튼튼한 API 클라이언트**를 만들어요. 시간 제한과 재시도를 넣고, 가짜 응답으로 인터넷 없이 테스트해요.
