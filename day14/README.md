# Day 14 · 클래스와 객체: 데이터에 기능 붙이기

**1부 Python 기초** 열한째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **운세 한 장을 담고, 그 내용을 스스로 보여 줄 줄 아는 운세 클래스** `Fortune`이에요(`card.py` · `method.py`). 마지막에 완성할 AI 오늘의 운세에서 운세 한 장의 모양을 맡아요. 그리고 오늘은 **둘째 주를 끝내는 날**이에요.

> 경험자 길(Day 1 → Day 14~19 → Day 25~30)로 오늘부터 합류했다면 환영해요. 실습 폴더 `AI-Dev-30`과 `.venv`만 있으면 바로 따라올 수 있어요. Day 12를 건너뛰었다면 `pip install pydantic`만은 해 두세요. 내일 Day 15에서 바로 써요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요. 오늘 파일은 모두 이 안에 만들어요.

```
mkdir day14
```

## 2. 클래스 · 인스턴스 — 틀과 찍은 카드

운세 가게 작업대에 나무 카드 인쇄 틀이 있다고 생각해 봐요. 틀에는 별자리 · 운세 문장 · 행운의 색 · 행운의 숫자를 넣을 빈칸 네 개가 있어요.

| 말 | 뜻 | 예 |
|---|---|---|
| **클래스** | 무엇을 담고 무엇을 할 줄 아는지 정해 둔 **틀** (붕어빵 틀) | 운세 카드 틀, 회원 카드 틀 |
| **인스턴스**(객체) | 그 틀로 **찍어 낸 하나하나** | 물병자리 카드, 사자자리 카드 |
| **메서드** | 찍혀 나온 카드가 **할 줄 아는 일** | 자기 내용 보여 주기 |

틀 하나로 카드는 몇 장이든 찍을 수 있어요. 사실 우리는 이미 클래스를 써 왔어요. Day 6에서 `type("물병자리")`가 `<class 'str'>`이라고 알려 줬죠. 문자열도 파이썬이 미리 만들어 둔 클래스예요.

## 3. 틀 만들고 찍기 — card.py

```python
class Fortune:
    def __init__(self, sign, message, lucky_color, lucky_number):
        self.sign = sign
        self.message = message
        self.lucky_color = lucky_color
        self.lucky_number = lucky_number

a = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
b = Fortune("사자자리", "오랜 친구에게 연락이 와요", "노랑", 1)
print(a.sign, a.lucky_number)
print(b.sign, b.lucky_number)
print(type(a))
```

```
python day14/card.py
```

```
물병자리 7
사자자리 1
<class '__main__.Fortune'>
```

| 쓴 것 | 뜻 |
|---|---|
| `class Fortune:` | 틀의 이름. 클래스 이름은 보통 **대문자로 시작**해요 |
| `def __init__(self, ...):` | "던더 이닛". 던더 = 밑줄 두 개, 이닛 = initialize(준비하다). **카드를 찍는 순간 자동으로 불리는** 특별한 함수예요 |
| `self.sign = sign` | 괄호로 들어온 값(오른쪽)을 **이 카드의 칸**(왼쪽)에 적어 둬요 |
| `Fortune(...)` | 함수를 부르듯 클래스 이름을 부르면 **카드 한 장**(인스턴스)이 만들어져요 |
| `a.sign` | 카드에 적힌 값은 **점으로** 꺼내요. 이렇게 인스턴스에 붙은 값을 **속성**이라고 해요 |
| `<class '__main__.Fortune'>` | 직접 실행한 이 파일(`__main__`, Day 12)에서 만든 `Fortune` 클래스라는 뜻 |

## 4. self = 이 카드 자신

오늘 가장 헷갈리는 게 `self`예요. `self`는 **지금 찍고 있는 바로 이 카드 자신**이에요.

- `a`를 만들 때 `self` → `a`, `b`를 만들 때 `self` → `b`
- `self.sign = sign`: 왼쪽은 카드에 붙은 칸, 오른쪽은 괄호로 들어온 값
- `self.` 없이 `sign`에만 담으면, `__init__`이 끝날 때 그 이름도 함께 사라져요. 카드에 오래 남기려면 꼭 `self.`을 붙여요.

## 5. 메서드 — method.py

클래스 안에 들어 있는 함수를 **메서드**라고 해요. 카드가 할 줄 아는 일이에요.

```python
class Fortune:
    def __init__(self, sign, message, lucky_color, lucky_number):
        self.sign = sign
        self.message = message
        self.lucky_color = lucky_color
        self.lucky_number = lucky_number

    def show(self):
        print(f"[{self.sign}] {self.message}")
        print(f"행운의 색 {self.lucky_color}, 숫자 {self.lucky_number}")

    def is_lucky(self, number):
        return number == self.lucky_number

a = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
a.show()
print(a.is_lucky(7), a.is_lucky(3))
```

```
python day14/method.py
```

```
[물병자리] 작은 도전이 큰 기쁨이 돼요
행운의 색 파랑, 숫자 7
True False
```

- 메서드도 **첫 칸은 `self`**예요. 그래서 안에서 `self.sign`, `self.message`로 이 카드의 값을 꺼내 써요.
- `is_lucky`는 `self` 다음에 `number`를 하나 더 받아요. 들어온 숫자가 이 카드의 행운의 숫자와 같으면 `True`, 다르면 `False`.
- 그런데 부를 때는 `a.is_lucky(7)`처럼 **숫자 하나만** 넣었어요. 정의에는 `self`와 `number` 두 칸이 있는데요. `self` 자리는 파이썬이 알아서 채워 줘요. 정말 그런지 아래에서 일부러 틀려 봐요.

## 6. 일부러 틀려 보기 — oops.py

[`oops.py`](oops.py)는 `show`의 괄호를 비워 `self`를 빼먹었어요. 실행하면 에러가 나는 게 정상이에요.

```python
class Fortune:
    def __init__(self, sign):
        self.sign = sign

    def show():
        print("운세를 보여 줘요")

a = Fortune("물병자리")
a.show()
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day14/oops.py", line 9, in <module>
    a.show()
    ~~~~~~^^
TypeError: Fortune.show() takes 0 positional arguments but 1 was given
```

맨 아래 줄부터 읽어요. "`Fortune.show()`는 위치 인자를 **하나도 받지 않는데 한 개가 들어왔다**"는 뜻이에요. 우리는 `a.show()` 괄호 안에 아무것도 넣지 않았는데 말이죠.

**비밀은 이거예요.** `a.show()`는 사실 `Fortune.show(a)`와 같아요. **점 앞의 카드가 자동으로 첫 번째 인자**가 되어 `self` 자리에 들어가요. `self`를 빼먹으면 받을 자리는 0개인데 카드가 1개 들어오니 에러가 나요.

고치는 법: `def show(self):`처럼 괄호 안에 `self`를 넣어요. **메서드의 첫 칸은 `self`**, 이렇게 기억하세요.

## 7. 짧게 쓰기 — data.py (@dataclass)

`card.py`에서는 `__init__` 안에 `self.무엇 = 무엇`을 네 줄이나 썼죠. 칸이 많아지면 귀찮아요. 이럴 때 **데이터클래스**를 써요.

```python
from dataclasses import dataclass

@dataclass
class Fortune:
    sign: str
    message: str
    lucky_color: str
    lucky_number: int

a = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
b = Fortune("물병자리", "작은 도전이 큰 기쁨이 돼요", "파랑", 7)
print(a)
print(a == b)
```

```
python day14/data.py
```

```
Fortune(sign='물병자리', message='작은 도전이 큰 기쁨이 돼요', lucky_color='파랑', lucky_number=7)
True
```

- 클래스 바로 위에 붙인 `@dataclass`처럼, 위에 붙여 기능을 더하는 표시를 **데코레이터**라고 해요.
- 안에는 `sign: str`처럼 **이름과 자료형만** 적어요. `__init__`이 없어도 데이터클래스가 대신 만들어 줘요. `이름: 자료형` 표시는 **내일 Day 15**에서 자세히 배워요.
- `print(a)`를 하면 칸 이름과 값을 읽기 좋게 보여 줘요.
- 같은 내용으로 따로 찍은 `a`와 `b`를 `==`로 비교하면 `True`. 내용이 같으면 같은 카드로 봐 줘요.

값을 담는 게 주된 일인 클래스라면 데이터클래스부터 쓰면 편해요.

## 8. 딕셔너리 vs 클래스

Day 9에서는 운세 한 장을 딕셔너리로 담았어요.

| | 딕셔너리 `{ }` · Day 9 | 클래스 `class` · 오늘 |
|---|---|---|
| 꺼내기 | `card["sign"]` · 따옴표로 키를 써서 | `a.sign` · 점으로. 점을 찍으면 VS Code가 자동 완성 목록을 보여 줘서 오타가 줄어요 |
| 담는 것 | 값만 | 값 + 기능(`show()` 같은 메서드) |
| 자주 쓰는 곳 | JSON처럼 바깥에서 오는 값 | 프로그램 안에서 다룰 카드 |

오늘 제목이 **데이터에 기능 붙이기**인 이유예요.

## 9. 운세 프로젝트 지도

Day 6 입구(별자리 받기) → Day 9 운세 한 장 딕셔너리 → Day 11 함수로 가짜 운세 → Day 12 `fortune.py`로 나누기 → Day 13 잘못된 입력 막기 → **오늘 `Fortune` 클래스(운세 한 장의 모양)** → Day 15 Pydantic으로 검증 → Day 28 CLI 도구 조립

오늘 코드도 꼭 남겨 두세요.

## 10. 따라 하기 — method.py 직접 해 보기

위의 `method.py`를 직접 입력하고 실행해서 같은 두 줄과 `True False`가 나오는지 확인한 뒤, 아래 세 가지를 더 해 봐요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

1. 사자자리 · 노랑 · 1로 카드 `b`를 하나 더 찍고 `b.show()` 부르기
2. `b.is_lucky(1)`이 `True`인지 확인하기
3. 별자리만 짧게 출력하는 메서드를 하나 더 붙이기 (첫 칸에 `self`를 잊지 마세요)

막히면 위의 코드와 한 줄씩 비교해 보세요.

## 11. 퀴즈

아래 코드의 결과는 무엇일까요? ([`quiz.py`](quiz.py))

```python
class Counter:
    def __init__(self):
        self.count = 0

    def add(self):
        self.count += 1

a = Counter()
b = Counter()
a.add()
a.add()
b.add()
print(a.count, b.count)
```

1. `3 3`
2. `2 1`
3. `1 2`

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. 같은 틀로 찍었어도 **카드마다 자기 `count`를 따로** 가져요. `a`는 두 번, `b`는 한 번 더했으니 `2`와 `1`.

```
2 1
```

</details>

## 12. 오늘의 미션

1. `nickname` · `sign` · `lucky_number` **세 칸을 가진 `Fortune` 데이터클래스** 만들기
2. 그 안에 **`show` 메서드**를 붙여 "누구님(별자리)의 행운의 숫자는 몇" 한 문장 출력하기
3. **카드 두 장을 리스트에 담고 `for` 반복으로** 한 장씩 `show` 부르기. 영상 댓글에 **`Day 14 완료`** 남기기

데이터클래스에도 메서드를 붙일 수 있다는 걸 확인하는 미션이에요.

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
from dataclasses import dataclass

@dataclass
class Fortune:
    nickname: str
    sign: str
    lucky_number: int

    def show(self):
        print(f"{self.nickname}님({self.sign})의 행운의 숫자는 {self.lucky_number}")

for card in [Fortune("코비", "물병자리", 7), Fortune("모모", "양자리", 3)]:
    card.show()
```

```
코비님(물병자리)의 행운의 숫자는 7
모모님(양자리)의 행운의 숫자는 3
```

별명·별자리·숫자는 여러분 것이면 돼요. 카드 두 장이 각자 자기 문장을 출력하면 성공이에요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `TypeError: Fortune.show() takes 0 positional arguments but 1 was given` | 메서드 정의에서 `self`를 빼먹었어요 ([`oops.py`](oops.py)) | `def show(self):`처럼 첫 칸에 `self` |
| `TypeError: Fortune.__init__() missing 1 required positional argument: ...` | 카드를 찍을 때 칸 수만큼 값을 넣지 않았어요 | `Fortune(...)` 괄호 안 값 개수를 `__init__`의 칸(`self` 빼고)과 맞추기 |
| `NameError: name 'sign' is not defined` (메서드 안에서) | 메서드에서 `self.` 없이 `sign`이라고 썼어요 | `self.sign`처럼 `self.`을 붙이기 |
| `AttributeError: 'Fortune' object has no attribute ...` | 없는 칸 이름을 꺼냈거나, `__init__`에서 `self.`을 빼고 담았어요 | 철자 확인, `self.sign = sign`처럼 적었는지 확인 |
| `NameError: name 'dataclass' is not defined` | `@dataclass` 위에 가져오는 줄이 없어요 | 맨 위에 `from dataclasses import dataclass` |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day14/method.py`가 있는지 확인 |

## 파일

- [`card.py`](card.py): 클래스 만들기 · `__init__` · `self` · 인스턴스 찍기 · 속성 꺼내기
- [`method.py`](method.py): 오늘의 따라 하기 코드(영상과 같음). 메서드 `show` · `is_lucky`
- [`oops.py`](oops.py): `self`를 빼먹으면 나는 에러(실행하면 에러가 나는 게 정상)
- [`data.py`](data.py): `@dataclass`로 짧게 쓰기, `print(a)` · `a == b`
- [`quiz.py`](quiz.py): 퀴즈 코드(`Counter`)
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day14_slides.pdf`](day14_slides.pdf): 영상 슬라이드 19장(PDF)

## 둘째 주 완주 🎉

열나흘 동안 여기까지 왔어요. Day 8 리스트 → Day 9 딕셔너리 → Day 10 튜플·집합·문자열 다듬기(중간 점검) → Day 11 함수 → Day 12 모듈과 패키지 → Day 13 예외 처리 → Day 14 클래스.
흩어져 있던 운세 재료가 이제 **`Fortune` 카드 한 장의 모양**이 됐어요. 정말 수고 많으셨어요.

## 내일 · Day 15

셋째 주가 시작돼요. **타입 힌트와 Pydantic**으로, 오늘 만든 틀에 맞는지 AI가 줄 운세 JSON 흉내를 검증해요.
