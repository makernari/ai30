# Day 11 · 함수: 입력과 반환의 약속

**1부 Python 기초** 여덟째 날이에요. 오늘부터 둘째 열흘이 시작돼요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **가짜 운세를 돌려주는 함수** `make_fortune`(`fake.py`)이에요. 별명과 별자리를 넣으면 운세 한 장(딕셔너리)을 돌려줘요. 마지막 주에는 이 함수의 안쪽만 진짜 AI(Gemini)를 부르는 코드로 바뀌어요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day11
```

## 2. 함수 만들고 부르기 — greet.py

```python
def greet(nickname):
    print(f"{nickname}님, 반가워요!")

greet("코비")
greet("모모")
```

```
코비님, 반가워요!
모모님, 반가워요!
```

| 쓴 것 | 뜻 |
|---|---|
| `def` | 함수를 **정의**한다 |
| `greet` | 함수 이름 |
| `(nickname)` | **매개변수**: 주문서의 빈칸 |
| `:` + 네 칸 들여쓰기 | 함수가 할 일(`if`·`for`와 같은 규칙) |
| `greet("코비")` | **호출**: 이름 뒤에 `( 값 )`. `"코비"`처럼 실제로 넣는 값을 **인자**라고 해요 |

- `def` 블록만 있으면 아무 일도 일어나지 않아요. 창구를 지어 둔 것일 뿐, 불러야(호출해야) 일해요.
- 인사 코드는 한 번만 썼는데 두 번 일했어요. 그동안 써 온 `print()`와 `len()`도 Python이 미리 만들어 둔 함수예요.

## 3. print와 return — back.py

```python
def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

x = add_print(3, 4)
print("x:", x)
y = add_return(3, 4)
print("y * 10:", y * 10)
```

```
7
x: None
y * 10: 70
```

| 줄 | 무슨 일이? |
|---|---|
| `7` | `add_print` 안의 `print`가 화면에 보여 줬어요 |
| `x: None` | `add_print`는 값을 돌려주지 않아요. `return`이 없는 함수는 **`None`**(값 없음)을 돌려줘요 |
| `y * 10: 70` | `add_return`이 돌려준 7이 `y`에 담겨서 다음 계산에 쓰였어요 |

- **`print`는 사람 눈에 보여 주기, `return`은 코드에 값 넘기기**예요. `return`으로 돌려받은 값을 **반환값**이라고 해요.
- 함수 안에서는 `return`으로 돌려주고, 출력은 받은 쪽에서 하는 습관을 들여요. 그래야 받은 값을 저장하거나 꾸미는 데 쓸 수 있어요.
- `return`을 만나면 함수는 그 자리에서 끝나요.

## 4. 기본값과 키워드 인자 — default.py

```python
def lucky_number(sign, base=7):
    return base + len(sign)

print(lucky_number("양자리"))
print(lucky_number("양자리", 1))
print(lucky_number(sign="물병자리", base=2))
```

```
10
4
6
```

| 호출 | 계산 |
|---|---|
| `lucky_number("양자리")` | `base`를 생략해 **기본값** 7을 써요. 7 + 3(글자 수) = 10 |
| `lucky_number("양자리", 1)` | 넣은 값 1이 기본값 대신 쓰여요. 1 + 3 = 4 |
| `lucky_number(sign="물병자리", base=2)` | **키워드 인자**: 칸 이름을 붙여 넘겨요. 2 + 4 = 6 |

- `base=7`은 주문서에 **미리 인쇄된 칸**이에요. 부를 때 생략하면 그 값을 써요.
- 기본값이 **없는** 매개변수를 앞에, **있는** 것을 뒤에 써요.
- 키워드 인자는 순서를 바꿔 써도 돼요(`lucky_number(base=2, sign="물병자리")`). 나중에 AI API를 부를 때도 모델 이름 같은 설정값을 이렇게 이름 붙여 넘겨요.

## 5. 일부러 틀려 보기 — oops.py

[`oops.py`](oops.py)는 `lucky_number`를 빈 괄호로 불러요. 실행하면 에러가 나는 게 정상이에요.

```python
def lucky_number(sign, base=7):
    return base + len(sign)

print(lucky_number())
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day11/oops.py", line 4, in <module>
    print(lucky_number())
          ~~~~~~~~~~~~^^
TypeError: lucky_number() missing 1 required positional argument: 'sign'
```

에러는 **맨 아랫줄부터** 읽어요. "`lucky_number()`에 꼭 필요한 위치 인자 1개가 빠졌고, 그 이름은 `sign`"이라는 뜻이에요. `base`는 기본값이 있어서 괜찮지만 `sign`은 기본값이 없어서 꼭 넣어야 해요. 위쪽 줄은 4번째 줄에서 났다고 알려 주고, `~~~^^` 표시가 문제의 호출을 가리켜요.

## 6. 따라 하기 — fake.py

`day11` 폴더에 `fake.py`를 만들고 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
def make_fortune(nickname, sign):
    return {
        "nickname": nickname,
        "sign": sign,
        "message": f"{sign}에게 작은 행운이 찾아와요",
        "lucky_color": "파랑",
        "lucky_number": len(sign) + 3,
    }

card = make_fortune("코비", "물병자리")
print(card["message"])
print(f"행운의 숫자: {card['lucky_number']}")

for sign in ["양자리", "사자자리", "물고기자리"]:
    print(make_fortune("모모", sign)["message"])
```

```
python day11/fake.py
```

```
물병자리에게 작은 행운이 찾아와요
행운의 숫자: 7
양자리에게 작은 행운이 찾아와요
사자자리에게 작은 행운이 찾아와요
물고기자리에게 작은 행운이 찾아와요
```

- 돌려주는 딕셔너리는 Day 9에 만든 운세 한 장과 같은 모양이에요(키 다섯 개).
- 물병자리는 네 글자라 4 + 3 = 7이 나왔어요. 아직은 정해진 규칙대로 만드는 **가짜 운세**예요.
- 함수 안의 코드는 한 번만 썼는데 몇 번이든 부를 수 있어요. 별자리가 열두 개로 늘어도 목록만 바꾸면 되고, 문장을 고칠 때도 함수 한 곳만 고치면 모든 결과가 함께 바뀌어요.

운세 문장 네 줄과 행운의 숫자 한 줄이 나오면 성공이에요. 더 해 볼 것:

- `message` 문장에 `nickname`도 넣어서 누구의 운세인지 보이게 바꾸기
- [`back.py`](back.py)의 `add_return`에서 `return`을 `print`로 바꿔 실행해 보기. `y * 10` 줄에서 어떤 일이 생기는지 확인(에러가 나면 맨 아랫줄부터 읽어 보세요)

## 7. 함수의 약속

| 약속 | make_fortune |
|---|---|
| 이름 | `make_fortune` |
| 받는 것 | `nickname`, `sign` |
| 돌려주는 것 | 키 다섯 개 딕셔너리 |

쓰는 사람은 이 세 줄만 알면 되고, 안에서 어떻게 만드는지는 몰라도 괜찮아요.

- 이름은 무엇을 하는지 **동사로** 시작해요: `make` · `get` · `pick`
- **한 함수에 한 가지 일**만. 이름이 자꾸 길어지면 두 개로 나눌 때예요.
- 마지막 주에는 `make_fortune`의 **안쪽만** 진짜 Gemini 호출로 바뀌어요. 이름 · 받는 값 · 돌려주는 딕셔너리 모양은 그대로라, 이 함수를 부르는 나머지 코드는 고칠 필요가 없어요.

## 8. 퀴즈

아래 코드를 실행하면 화면에 무엇이 나올까요? ([`quiz.py`](quiz.py))

```python
def hello():
    print("안녕")

x = hello()
print(x)
```

1. `안녕` / `안녕`
2. `안녕` / `None`
3. `None` 한 줄

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. `hello()`를 부를 때 안의 `print`가 `안녕`을 먼저 찍어요. 그런데 `return`이 없으니 돌려받은 값은 `None`이고, `x`를 출력하면 `None`이 나와요. 3번의 `add_print`와 같은 원리예요.

```
안녕
None
```

</details>

## 9. 오늘의 미션

1. `make_fortune`에 **`score` 매개변수**를 더하고 **기본값을 5**로 정하기. 행운의 숫자는 `score + len(sign)`
2. `score`를 받아 행운의 색 하나를 돌려주는 **`pick_color(score)` 함수**를 따로 만들고, `make_fortune` 안에서 불러 쓰기(색 다섯 개 리스트와 `%` 나머지 연산)
3. `score`를 **넣은 호출**과 **생략한 호출**을 하나씩 해서 결과를 출력하고, 영상 댓글에 **`Day 11 완료`** 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
def pick_color(score):
    colors = ["빨강", "주황", "노랑", "초록", "파랑"]
    return colors[score % len(colors)]

def make_fortune(nickname, sign, score=5):
    return {
        "nickname": nickname,
        "sign": sign,
        "message": f"{nickname}님, {sign}에게 웃을 일이 생겨요",
        "lucky_color": pick_color(score),
        "lucky_number": score + len(sign),
    }

card = make_fortune("코비", "물병자리", 9)
print(card)
print(make_fortune("모모", "양자리")["lucky_color"])
```

```
{'nickname': '코비', 'sign': '물병자리', 'message': '코비님, 물병자리에게 웃을 일이 생겨요', 'lucky_color': '파랑', 'lucky_number': 13}
빨강
```

- `score`를 9로 넣으면 9 % 5 = 4번째 칸 `파랑`, 행운의 숫자는 9 + 4 = 13이에요.
- 생략하면 기본값 5 → 5 % 5 = 0번째 칸 `빨강`이에요.

색과 문장은 여러분 것이면 돼요. 넣은 호출과 생략한 호출의 결과가 다르게 나오면 성공이에요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `TypeError: ... missing 1 required positional argument: 'sign'` | 기본값 없는 매개변수를 빼고 불렀어요 ([`oops.py`](oops.py)) | 부를 때 그 값을 넣기: `lucky_number("양자리")` |
| `TypeError: ... takes 2 positional arguments but 3 were given` | 매개변수보다 인자를 많이 넣었어요 | `def` 줄의 매개변수 수와 맞추기 |
| `SyntaxError: parameter without a default follows parameter with a default` | 기본값 있는 매개변수 뒤에 없는 것을 썼어요 | 기본값 없는 것을 앞으로: `def lucky_number(sign, base=7):` |
| 결과가 `None`으로 나와요 | 함수 안에서 `print`만 하고 `return`을 안 했어요 | 돌려줄 값 앞에 `return` |
| 함수를 만들었는데 아무것도 안 나와요 | `def`만 쓰고 부르지 않았어요 | 아래에 `greet("코비")`처럼 호출하기 |
| `IndentationError` | `def` 다음 줄을 들여 쓰지 않았어요 | 함수 몸통은 네 칸 들여 쓰기 |
| `NameError: name 'make_fortune' is not defined` | 함수를 정의하기 전에 불렀거나 이름이 달라요 | `def`를 호출보다 위에 두고 이름 철자 확인 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day11/fake.py`가 있는지 확인 |

## 파일

- [`fake.py`](fake.py): 오늘의 따라 하기 코드(영상과 같음)
- [`greet.py`](greet.py): 함수 정의와 호출, 매개변수와 인자
- [`back.py`](back.py): `print`와 `return`의 차이(`None`)
- [`default.py`](default.py): 기본값과 키워드 인자
- [`oops.py`](oops.py): 필수 인자를 빼고 부르다 나는 에러(실행하면 에러가 나는 게 정상)
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day11_slides.pdf`](day11_slides.pdf): 영상 슬라이드 19장(PDF)

## 내일 · Day 12

**모듈과 패키지**를 배워요. 오늘 만든 운세 함수를 `fortune.py`라는 파일로 따로 나누어 불러 쓰고, `pip`로 바깥 라이브러리도 설치해 봐요.
