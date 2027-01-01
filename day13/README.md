# Day 13 · 예외 처리: 실패를 알리고 받아내기

**1부 Python 기초** 열째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 지금까지는 에러가 나면 프로그램이 그 자리에서 멈췄어요. 오늘은 빨간 에러 메시지를 **어느 줄부터 읽는지** 정식으로 익히고, `try`와 `except`로 실패를 **받아 내고**, `raise`로 문제를 **직접 알려요**. 오늘 만들 것은 **잘못된 별자리나 숫자를 넣어도 멈추지 않고 다시 묻는 입력 프로그램** `ask.py`예요. 마지막에 완성할 AI 오늘의 운세의 맨 앞 입구가 돼요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day13
```

## 2. 예외 = 사고 보고서 — oops.py

[`oops.py`](oops.py)는 일부러 에러를 내요. 글자 `"일곱"`은 숫자로 바꿀 수 없어요. 실행하면 에러가 나는 게 정상이에요.

```python
number = int("일곱")
print(number)
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day13/oops.py", line 1, in <module>
    number = int("일곱")
             ~~~^^^^^^^^
ValueError: invalid literal for int() with base 10: '일곱'
```

이렇게 실행 중에 생긴 문제를 **예외**라고 해요. 예외는 프로그램이 들고 오는 **사고 보고서**예요. 아무도 받지 않으면 프로그램은 그 줄에서 멈추고, 아래 `print(number)`는 실행되지 않아요.

## 3. 트레이스백은 맨 아래 줄부터

에러 메시지(트레이스백)는 위에서부터 읽지 말고 **맨 아래 줄부터** 읽어요.

| 순서 | 어디를 | 위 예에서 |
|---|---|---|
| ① | 맨 아래 줄: 콜론 앞이 **종류**, 뒤가 **내용** | `ValueError` : `invalid literal for int() with base 10: '일곱'` |
| ② | 위로 올라가 **파일 이름 · 줄 번호** | `oops.py`, `line 1` |
| ③ | 그 아래 **코드 줄**과 `~~~^^^` 표시 | 정확히 어느 부분인지 가리켜요 |

맨 위 `Traceback (most recent call last)`는 "가장 최근 일이 맨 아래에 있다"는 뜻이에요.

## 4. 받아 내기 — safe.py (try · except)

```python
text = input("행운의 숫자(1~9): ")
try:
    number = int(text)
    print(f"행운의 숫자 {number}, 좋아요!")
except ValueError:
    print("숫자로 입력해 주세요.")
print("프로그램은 계속 돌아가요.")
```

같은 파일을 두 번 실행해요. 한 번은 `칠`(한글), 한 번은 `7`(숫자).

```
행운의 숫자(1~9): 칠
숫자로 입력해 주세요.
프로그램은 계속 돌아가요.
```

```
행운의 숫자(1~9): 7
행운의 숫자 7, 좋아요!
프로그램은 계속 돌아가요.
```

| 쓴 것 | 뜻 |
|---|---|
| `try:` | **일단 해 보는 곳**. 실패할 수도 있는 코드를 넣어요 |
| `except ValueError:` | **실패했을 때만 들르는 곳**. `int()`에서 `ValueError`가 나는 순간 `try`의 남은 줄은 건너뛰고 여기로 와요 |
| 성공하면 | `try` 안이 끝까지 실행되고, `except`는 통째로 건너뛰어요 |

어느 쪽이든 마지막 줄 `프로그램은 계속 돌아가요.`는 나와요. 멈추지 않았죠. 숫자 입력 받기나 파일 열기처럼 **바깥에서 들어오는 값**을 다룰 때 `try`를 써요.

## 5. 직접 알리기 — check.py (raise)

이번에는 내가 예외를 **알리는** 쪽이에요.

```python
SIGNS = ["양자리", "황소자리", "쌍둥이자리", "게자리", "사자자리", "처녀자리",
         "천칭자리", "전갈자리", "궁수자리", "염소자리", "물병자리", "물고기자리"]

def check_sign(sign):
    if sign not in SIGNS:
        raise ValueError(f"모르는 별자리: {sign}")
    return sign

print(check_sign("물병자리"))
print(check_sign("고양이자리"))
```

```
물병자리
Traceback (most recent call last):
  File ".../AI-Dev-30/day13/check.py", line 10, in <module>
    print(check_sign("고양이자리"))
          ~~~~~~~~~~^^^^^^^^^^^^^^
  File ".../AI-Dev-30/day13/check.py", line 6, in check_sign
    raise ValueError(f"모르는 별자리: {sign}")
ValueError: 모르는 별자리: 고양이자리
```

- `raise ValueError("...")`는 **빨간 깃발**이에요. 범위를 벗어난 숫자, 빈 입력처럼 **파이썬은 모르지만 내 프로그램에는 문제인 경우**에 직접 알려요. 괄호 안의 문장이 맨 아래 줄에 그대로 나와요.
- 트레이스백이 **두 단계**예요. 맨 아래 줄부터 읽고 위로: `line 6, in check_sign`(**사고가 난 곳**, `raise` 줄) → `line 10, in <module>`(**거기까지 오게 한 호출**, `print` 줄). 어제처럼 파일이 여럿이어도 같은 순서로 읽어요.

## 6. 따라 하기 — ask.py

`day13` 폴더에 `ask.py`를 만들고 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
SIGNS = ["양자리", "황소자리", "쌍둥이자리", "게자리", "사자자리", "처녀자리",
         "천칭자리", "전갈자리", "궁수자리", "염소자리", "물병자리", "물고기자리"]

def check_sign(sign):
    if sign not in SIGNS:
        raise ValueError(f"모르는 별자리: {sign}")
    return sign

while True:
    try:
        sign = check_sign(input("별자리: ").strip())
        number = int(input("행운의 숫자(1~9): "))
        break
    except ValueError as e:
        print("다시 입력해 주세요 →", e)

print(f"{sign}, 행운의 숫자 {number}")
```

```
python day13/ask.py
```

일부러 틀리게 넣어 봐요. 모르는 별자리(`고양이자리`), 그다음 별자리는 맞게, 숫자는 한글로(`칠`), 마지막엔 둘 다 맞게.

```
별자리: 고양이자리
다시 입력해 주세요 → 모르는 별자리: 고양이자리
별자리: 물병자리
행운의 숫자(1~9): 칠
다시 입력해 주세요 → invalid literal for int() with base 10: '칠'
별자리: 물병자리
행운의 숫자(1~9): 7
물병자리, 행운의 숫자 7
```

| 줄 | 하는 일 |
|---|---|
| `while True:` | 될 때까지 다시 묻기 |
| `break` | 별자리 검사와 숫자 바꾸기가 **둘 다 성공하면** 반복을 빠져나가기 |
| `except ValueError as e:` | 받아 낸 예외에 `e`라는 이름을 붙여요. `e`를 출력하면 예외에 담긴 메시지가 나와요 |

- 첫 메시지 `모르는 별자리: 고양이자리`는 **내가 `raise`한 문장**, 둘째 메시지 `invalid literal ...`은 **`int()`가 낸 영어 문장**이에요.
- 눈여겨볼 점: **숫자에서 틀렸는데 별자리부터 다시 물어요.** 반복이 `try` 전체를 처음부터 다시 돌기 때문이에요. 질문마다 반복을 따로 두면 맞게 쓴 별자리는 다시 묻지 않아요(미션 ②에서 해 봐요).
- 앞뒤에 빈칸을 섞은 별자리(`  물병자리 `)도 넣어 보세요. `.strip()` 덕분에 통과해요.
- `while True`에서 빠져나오지 못하면 **`Ctrl+C`**를 누르면 돼요. macOS와 Windows 모두 같아요.

## 7. 일부러 틀려 보기 — wide.py와 narrow.py

[`wide.py`](wide.py)는 `except` 뒤에 아무 종류도 적지 않았어요(**맨 except**). 그리고 `number`를 쓰다 글자 하나를 빠뜨린 오타 `numbr`가 숨어 있어요.

```python
text = input("행운의 숫자(1~9): ")
try:
    number = int(text)
    print(f"행운의 숫자 {numbr}")
except:
    print("숫자로 입력해 주세요.")
```

```
행운의 숫자(1~9): 7
숫자로 입력해 주세요.
```

`7`을 제대로 넣었는데 "숫자로 입력해 주세요"가 나와요. `int()`는 성공했지만 다음 줄 오타에서 `NameError`가 났고, 맨 except가 그것까지 받아 엉뚱한 안내를 한 거예요. **그물이 너무 커서 진짜 원인이 숨어 버렸어요.**

[`narrow.py`](narrow.py)는 그물을 좁혔어요. 받을 종류를 `ValueError`로 적고, `try` 안에는 실패할 수 있는 `int()` 한 줄만, 성공했을 때 할 일은 `else`로 옮겼어요. 실행하면 에러가 나는 게 정상이에요.

```python
text = input("행운의 숫자(1~9): ")
try:
    number = int(text)
except ValueError:
    print("숫자로 입력해 주세요.")
else:
    print(f"행운의 숫자 {numbr}")
```

```
행운의 숫자(1~9): 7
Traceback (most recent call last):
  File ".../AI-Dev-30/day13/narrow.py", line 7, in <module>
    print(f"행운의 숫자 {numbr}")
                         ^^^^^
NameError: name 'numbr' is not defined. Did you mean: 'number'?
```

이번엔 진짜 원인이 드러났어요. `else`는 **`try`에서 예외가 없을 때만** 실행돼요. 파이썬이 `Did you mean: 'number'?`로 고칠 곳까지 알려 주니, 오타를 고치면 끝이에요.

## 8. 한 표로 정리 — 그물은 좁게

| 규칙 | 이렇게 |
|---|---|
| 1. `except` 뒤에 받을 종류 | `except ValueError:` (맨 `except:`는 쓰지 않기) |
| 2. `try` 안은 실패할 줄만 | 성공한 뒤의 일은 `else`로 |
| 3. 받은 뒤엔 무엇을 다시 할지 안내 | `"숫자로 입력해 주세요."` |

지금까지 만난 예외: `TypeError`(Day 5) · `ValueError` · `NameError`. 이름만 봐도 무엇이 잘못됐는지 짐작돼요. **예상한 실패만 이름으로 골라 받고, 예상 못 한 버그는 크게 드러나게** 두세요.

운세 프로젝트에서 오늘 만든 `ask.py`는 맨 앞 **입구**예요. 인터넷이 끊기거나, API가 늦게 답하거나, AI가 이상한 답을 줄 때도 쓰러지지 않고 안내해야 하니까, Day 27의 튼튼한 API 클라이언트도 오늘 배운 `try` · `except` 위에 서요.

## 9. 퀴즈

아래 코드([`quiz.py`](quiz.py))의 출력은 무엇일까요?

```python
try:
    print("A")
    int("3.5")
    print("B")
except ValueError:
    print("C")
print("D")
```

1. A B D
2. A C D
3. A B C D

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. `"3.5"`는 소수 모양의 글자라서 `int()`가 바꾸지 못하고 `ValueError`를 내요. 그 순간 `B`는 건너뛰고 `C`로 가요. `D`는 `try` 바깥이라 늘 나와요.

```
A
C
D
```

</details>

## 10. 오늘의 미션

1. **일부러 에러를 하나** 내고, 맨 아래 줄의 **종류와 내용**, 그리고 **파일 이름과 줄 번호**를 순서대로 적어 보기
2. 기분 점수를 묻는 **`ask_score()` 함수**를 만들기. 숫자가 아니면 다시 묻기
3. 점수가 **1부터 10 사이가 아니면 `raise ValueError`**로 알리고 다시 묻기. `11`과 한글 `열`을 넣으면 다시 묻고, `8`을 넣으면 `점수: 8`이 나오면 성공. 영상 댓글에 **`Day 13 완료`** 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
def ask_score():
    while True:
        try:
            score = int(input("기분 점수(1~10): "))
            if not 1 <= score <= 10:
                raise ValueError("1부터 10까지만 돼요")
            return score
        except ValueError as e:
            print("다시! →", e)

print("점수:", ask_score())
```

```
기분 점수(1~10): 11
다시! → 1부터 10까지만 돼요
기분 점수(1~10): 열
다시! → invalid literal for int() with base 10: '열'
기분 점수(1~10): 8
점수: 8
```

- `11`은 `int()`는 통과하지만 범위 밖이라 내가 `raise`한 문장이, `열`은 `int()`가 낸 문장이 나와요. 두 실패를 `except ValueError` 하나로 받아요.
- `return score`가 반복을 끝내요. 함수 안이라 `break` 대신 `return`으로 값을 돌려주며 빠져나가요.
- 미션 ①은 정답이 따로 없어요. 위 `oops.py`처럼 `ValueError : 내용` → `oops.py`, `line 1` 순서로 적으면 돼요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `ValueError: invalid literal for int() with base 10: '일곱'` | 숫자가 아닌 글자를 `int()`로 바꾸려 했어요 ([`oops.py`](oops.py)) | 바깥에서 들어오는 값이면 `try` · `except ValueError`로 받기 |
| `ValueError: 모르는 별자리: 고양이자리` | 내가 `raise`한 예외를 아무도 받지 않았어요 ([`check.py`](check.py) 둘째 줄) | 부르는 쪽에서 `try` · `except ValueError`로 받기(`ask.py`처럼) |
| `NameError: name 'numbr' is not defined. Did you mean: 'number'?` | 이름에 오타가 있어요 ([`narrow.py`](narrow.py)) | `Did you mean` 뒤의 이름으로 고치기 |
| 숫자를 맞게 넣었는데 "숫자로 입력해 주세요"가 나와요 | 맨 `except:`가 다른 에러까지 받아 숨겼어요 ([`wide.py`](wide.py)) | `except ValueError:`로 종류를 적고, `try` 안은 짧게 |
| `ask.py`가 끝나지 않고 계속 물어봐요 | `try` 안에 `break`가 빠졌어요 | `Ctrl+C`로 멈추고, 두 입력 바로 다음 줄에 `break` 넣기 |
| 숫자에서 틀렸는데 별자리부터 다시 물어요 | 반복이 `try` 전체를 처음부터 돌아서예요(정상) | 질문마다 `while True`를 따로 두기(미션 ②처럼 함수로) |
| `SyntaxError: expected 'except' or 'finally' block` | `try:` 아래에 `except`를 안 썼거나 들여쓰기가 어긋났어요 | `try:`와 `except`의 들여쓰기를 같은 칸에 맞추기 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day13/ask.py`가 있는지 확인 |

## 파일

- [`ask.py`](ask.py): 오늘의 따라 하기 코드(영상과 같음). 잘못된 별자리·숫자를 넣어도 다시 묻기
- [`oops.py`](oops.py): 일부러 에러 내기, 트레이스백 읽기(실행하면 에러가 나는 게 정상)
- [`safe.py`](safe.py): `try` · `except ValueError`로 받아 내기
- [`check.py`](check.py): `raise ValueError`로 직접 알리기, 두 단계 트레이스백(둘째 줄은 에러가 나는 게 정상)
- [`wide.py`](wide.py): 맨 `except`가 오타(NameError)를 숨기는 예
- [`narrow.py`](narrow.py): `except ValueError` · `else`로 좁히자 오타가 드러나는 예(실행하면 에러가 나는 게 정상)
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day13_slides.pdf`](day13_slides.pdf): 영상 슬라이드 19장(PDF)

## 내일 · Day 14

데이터와 기능을 한 몸으로 묶는 **클래스와 객체**를 배우고, 운세 클래스를 만들어요. 둘째 주를 완주하는 날이에요!
