# Day 15 · 타입 힌트와 Pydantic: AI가 준 데이터를 검증하기

**1부 Python 기초** 열두째 날이자 마지막 날이에요. 오늘부터 셋째 주예요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **AI가 줄 운세 JSON을 흉내 낸 대답을 검사해 통과와 탈락을 가려내는 프로그램** `check.py`예요. AI의 대답은 내가 쓴 코드가 아니라 바깥에서 들어온 데이터라서, 쓰기 전에 검사하는 문이 필요해요. 마지막에 완성할 AI 오늘의 운세의 안전문이 되는 부품이에요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day15
```

Pydantic은 [Day 12](../day12/)에 `pip`로 이미 설치했어요. 오늘은 따로 설치할 것이 없어요.

## 2. 타입 힌트 — hint.py

어제 데이터클래스에서 `sign: str`, `lucky_number: int`처럼 이름 옆에 자료형을 적었죠. 이 표시가 **타입 힌트**예요. 함수에도 붙일 수 있어요.

```python
def double(n: int) -> int:
    return n * 2

print(double(3))
print(double("3"))
```

```
6
33
```

| 쓴 것 | 뜻 |
|---|---|
| `n: int` | 넣을 값의 약속: `n`에는 정수를 넣어 주세요 |
| `-> int` | 돌려줄 값의 약속: 돌려주는 값도 정수예요 |

마지막 줄은 약속을 어기고 글자 `"3"`을 넣었어요. 에러가 날 것 같지만 결과는 `33`이에요. 글자 곱하기 2는 글자를 두 번 이어 붙이는 거라서요.

- 타입 힌트는 **약속 표시일 뿐, 실행 중에 파이썬이 막아 주지 않아요.** 택배 상자에 붙인 내용물 스티커 같아서, 붙어 있어도 상자를 열어 보지는 않아요.
- 그래도 쓸모가 있어요. VS Code가 자동 완성을 더 잘 도와주고, 코드를 읽는 사람이 무엇을 넣을지 바로 알 수 있어요.

## 3. Optional — optional.py

```python
from typing import Optional

def greet(nickname: str, sign: Optional[str] = None) -> str:
    if sign is None:
        return f"{nickname}님, 반가워요!"
    return f"{nickname}님({sign}), 반가워요!"

print(greet("코비"))
print(greet("모모", "사자자리"))
```

```
코비님, 반가워요!
모모님(사자자리), 반가워요!
```

- `Optional[str]`은 **글자일 수도 있고, 아무것도 없을 수도(`None`) 있다**는 표시예요. 설문지의 선택 항목처럼, 별자리나 경고 문구같이 비워 둬도 되는 칸에 써요.
- `Optional[str]`은 `str | None`과 같은 뜻이에요. 요즘은 뒤의 모양을 더 많이 써요.

## 4. Pydantic 모델 — model.py

AI의 대답은 칸을 빼먹기도 하고, 숫자 자리에 글자를 넣기도 해요. **Pydantic**은 이런 바깥 데이터를 쓰기 전에 검사해 줘요.

```python
from pydantic import BaseModel

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int
    warning: str | None = None

data = {"sign": "물병자리", "message": "작은 도전이 큰 기쁨이 돼요",
        "lucky_color": "파랑", "lucky_number": "7"}
card = Fortune.model_validate(data)
print(card)
print(card.lucky_number + 1)
```

```
sign='물병자리' message='작은 도전이 큰 기쁨이 돼요' lucky_color='파랑' lucky_number=7 warning=None
8
```

| 쓴 것 | 하는 일 |
|---|---|
| `class Fortune(BaseModel):` | 어제 데이터클래스와 거의 같은 모양. 칸 이름과 자료형 목록이 **검사용 체크리스트**예요 |
| `warning: str \| None = None` | 기본값이 있어서 없어도 되는 **선택 칸** |
| `Fortune.model_validate(data)` | 딕셔너리를 칸마다 체크리스트에 대 보고, 통과하면 카드(모델)를 돌려줘요 |

- 데이터에서는 `lucky_number`를 글자 `"7"`로 보냈는데, 카드에서는 따옴표 없는 `7`이에요. `+ 1`을 하면 `8`이 나오니 정말 숫자가 됐어요. `int` 칸에 숫자로 바꿀 수 있는 글자가 오면 **숫자로 다듬어** 넣어 줘요.
- 데이터에 없던 `warning`은 기본값 `None`으로 채워졌어요.
- 타입 힌트는 표시만 하고 지나갔지만, Pydantic은 그 표시를 **실제로 읽고 검사**해요.

## 5. 일부러 틀려 보기 — bad.py

`lucky_color` 칸을 빼고, `lucky_number`에는 숫자로 바꿀 수 없는 글자 `"행운"`을 넣었어요. [Day 13](../day13/)에 배운 `try` / `except`로 감싸요.

```python
from pydantic import BaseModel, ValidationError

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int

data = {"sign": "물병자리", "message": "작은 도전이 큰 기쁨이 돼요",
        "lucky_number": "행운"}
try:
    Fortune.model_validate(data)
except ValidationError as e:
    print(e)
```

```
2 validation errors for Fortune
lucky_color
  Field required [type=missing, input_value={'sign': '물병자리', ...lucky_number': '행운'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
lucky_number
  Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='행운', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
```

첫 줄은 Fortune 검사에서 에러가 **두 개** 났다는 뜻이에요. 영어라도 겁먹지 말고 세 단계로 읽어요.

1. **칸 이름**: 들여 쓰지 않은 줄 → `lucky_color`, `lucky_number`
2. **이유**: 그 아래 줄 앞부분 → `Field required`(꼭 있어야 할 칸이 빠짐), `Input should be a valid integer …`(정수여야 하는데 정수로 바꿀 수 없음)
3. **type**: 대괄호 속 오류의 짧은 이름 → `missing`, `int_parsing`

맨 아래 링크는 더 알고 싶을 때 보는 설명서예요. 링크 속 `2.14`는 Pydantic 버전이에요.

## 6. 따라 하기 — check.py

`day15` 폴더에 `check.py`를 만들고 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
from pydantic import BaseModel, ValidationError

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int

answers = [
    {"sign": "양자리", "message": "새 출발에 좋은 날", "lucky_color": "빨강", "lucky_number": 3},
    {"sign": "게자리", "message": "집에서 쉬어요", "lucky_color": "초록", "lucky_number": "많이"},
    {"sign": "사자자리", "message": "박수 받을 일이 생겨요", "lucky_number": 1},
]
for answer in answers:
    try:
        card = Fortune.model_validate(answer)
        print("통과:", card.sign, card.lucky_number)
    except ValidationError as e:
        print("탈락:", answer["sign"], e.error_count(), "곳이 잘못됨")
```

```
python day15/check.py
```

```
통과: 양자리 3
탈락: 게자리 1 곳이 잘못됨
탈락: 사자자리 1 곳이 잘못됨
```

| 줄 | 하는 일 |
|---|---|
| `answers = [...]` | AI 대답 흉내 세 개: 양자리는 네 칸이 다 맞음, 게자리는 숫자 칸에 `"많이"`, 사자자리는 `lucky_color`가 빠짐 |
| `for answer in answers:` + `try` | 하나씩 꺼내 검사. 하나가 탈락해도 멈추지 않고 다음 대답으로 넘어가요 |
| `e.error_count()` | 틀린 곳의 개수 |

통과 하나, 탈락 둘이 나오면 성공이에요. 더 해 볼 것:

- 게자리의 `"lucky_number"`를 `"5"`로 바꿔 보기. 글자 `"5"`는 숫자로 다듬을 수 있으니 게자리가 어떻게 바뀌는지 확인해요
- 넷째 대답을 직접 만들어 일부러 두 군데를 틀려 보고, 탈락 옆의 숫자가 몇인지 보기

## 7. 한 표로 정리 — 힌트 · dataclass · Pydantic

셋 모두 이름 옆에 자료형을 적지만 하는 일이 달라요.

| 쓴 것 | 비유 | 하는 일 |
|---|---|---|
| 타입 힌트 `n: int` | 우편함 스티커 | 표시만. 실행 중에 막지 않음 (`double("3")` → `33`) |
| `@dataclass` ([Day 14](../day14/)) | 틀 만들기 | 틀을 편하게 만들 뿐 값은 검사하지 않음 |
| Pydantic `BaseModel` | 문 앞 검수원 | 검사하고, 다듬을 수 있으면 다듬고, 안 되면 `ValidationError` |

**내 코드 안에서는 힌트로 충분하고, 바깥 데이터의 입구에는 Pydantic을 세워요.**
완성할 AI 오늘의 운세는 `AI에 묻기 → 검증 → 저장` 세 단계로 움직여요. 오늘 만든 `Fortune` 모델이 가운데 검증을 맡아요. 나중에 흉내 낸 딕셔너리 자리에 진짜 AI 대답만 바꿔 넣으면, 검사하는 코드는 한 줄도 바뀌지 않아요. Day 18에는 CSV 기록을 한 줄씩 검사할 때 이 모델을 다시 꺼내 써요.

## 8. 퀴즈

아래 코드의 결과는 무엇일까요?

```python
from pydantic import BaseModel

class Lucky(BaseModel):
    number: int

print(Lucky.model_validate({"number": "12"}).number + 1)
```

1. 13
2. TypeError
3. ValidationError

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**1번, 13**이에요. 글자 `"12"`는 숫자로 바꿀 수 있으니 Pydantic이 숫자 12로 다듬어 줘요. 그래서 1을 더하면 13이죠. ([`quiz.py`](quiz.py))

```
13
```

숫자로 바꿀 수 있는 글자는 살려 주고, 바꿀 수 없는 글자만 돌려보내요.

</details>

## 9. 오늘의 미션

1. `Fortune` 모델에 경고 문구를 담을 **`warning` 칸을 선택 칸**으로 넣기: `warning: str | None = None`
2. **통과하는 대답 하나, 탈락하는 대답 하나**를 만들어 `for` 반복과 `try` / `except ValidationError`로 검사하기
3. 탈락할 때 **`e.errors()[0]`에서 `loc`(칸 위치)와 `type`(오류 이름)**을 꺼내 출력하기. 영상 댓글에 **`Day 15 완료`** 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
from pydantic import BaseModel, ValidationError

class Fortune(BaseModel):
    sign: str
    message: str
    lucky_color: str
    lucky_number: int
    warning: str | None = None

for answer in [
    {"sign": "물병자리", "message": "웃을 일이 생겨요", "lucky_color": "파랑", "lucky_number": 7},
    {"sign": "물고기자리", "message": "쉬어 가요", "lucky_color": "보라", "lucky_number": "칠"},
]:
    try:
        card = Fortune.model_validate(answer)
        print("통과:", card.sign, card.warning)
    except ValidationError as e:
        print("탈락:", e.errors()[0]["loc"], e.errors()[0]["type"])
```

```
통과: 물병자리 None
탈락: ('lucky_number',) int_parsing
```

대답 내용은 여러분 것이면 돼요. 통과 한 줄과, 칸 이름·오류 이름이 찍힌 탈락 한 줄이 나오면 성공이에요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요. ValidationError는 **칸 이름 → 이유 → type** 순서로 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `ModuleNotFoundError: No module named 'pydantic'` | `(.venv)`가 꺼진 터미널이거나 Pydantic을 설치하지 않았어요 | 새 터미널에서 `(.venv)` 확인, 그래도 안 되면 [Day 12](../day12/)처럼 `pip install pydantic` |
| `[type=missing]` · `Field required` | 꼭 있어야 할 칸이 빠졌어요 | 딕셔너리에 그 칸을 넣거나, 없어도 되는 칸이면 `str \| None = None` 선택 칸으로 |
| `[type=int_parsing]` | `int` 칸에 숫자로 바꿀 수 없는 글자가 왔어요 | `"7"`처럼 숫자로 바꿀 수 있는 값을 넣기 |
| 에러가 안 나고 Traceback으로 멈춰요 | `try` / `except ValidationError`로 감싸지 않았어요 | `from pydantic import BaseModel, ValidationError` 후 `except ValidationError as e:` |
| `NameError: name 'ValidationError' is not defined` | `ValidationError`를 가져오지 않았어요 | 첫 줄에 `, ValidationError` 추가 |
| 타입 힌트를 어겼는데 에러가 안 나요 | 타입 힌트는 실행 중에 막지 않아요(정상) | 바깥 데이터는 Pydantic 모델로 검사 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day15/check.py`가 있는지 확인 |

## 파일

- [`check.py`](check.py): 오늘의 따라 하기 코드(영상과 같음)
- [`hint.py`](hint.py): 타입 힌트, `double("3")` → `33`
- [`optional.py`](optional.py): `Optional[str] = None`
- [`model.py`](model.py): `BaseModel`, `model_validate()`, `"7"` → `7`
- [`bad.py`](bad.py): 일부러 두 군데 틀린 데이터와 `ValidationError`
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day15_slides.pdf`](day15_slides.pdf): 영상 슬라이드 18장(PDF)

## 내일 · Day 16

내일부터 **2부 데이터와 협업**(Day 16~22)이에요. 첫날에는 **파일 경로와 읽고 쓰기**를 배워요. 오늘 운세를 파일에 차곡차곡 쌓아 봐요. 1부 Python 기초 완주, 축하해요!
