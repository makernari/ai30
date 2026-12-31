# Day 4 · 변수와 자료형: 값에 이름표 붙이기

오늘부터 **1부 Python 기초**예요. Day 3에 만든 실습 폴더 `AI-Dev-30`에서 이어 가요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들고, 탐색기에서 그 안에 `profile.py`를 만들어요.

```
mkdir day04
```

## 2. 따라 하기 — profile.py

한 줄씩 입력하고 저장해요(macOS `⌘S`, Windows `Ctrl+S`).

```python
name = "코비"
age = 3
height = 1.2
likes_code = True

print(name, age, height, likes_code)
print(type(name))
print(type(age))
print(type(height))
print(type(likes_code))

age = age + 1
print("내년 나이:", age)
```

터미널에서 실행해요.

```
python day04/profile.py
```

결과가 이렇게 나오면 성공이에요. 값을 내 것으로 바꿨다면 첫 줄과 마지막 줄은 달라져요.

```
코비 3 1.2 True
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
내년 나이: 4
```

| 쓴 것 | 뜻 |
|---|---|
| `name = "코비"` | "코비"라는 값에 `name`이라는 이름표를 붙여요. `=`는 "같다"가 아니라 **오른쪽 값에 왼쪽 이름을 붙여라** |
| `"코비"` · `"15"` | 따옴표 안은 **문자열(str)** |
| `3` · `0` · `-7` | 소수점 없는 수는 **정수(int)** |
| `1.2` · `3.0` | 소수점 있는 수는 **실수(float)**. 끝이 0이어도 점이 있으면 실수 |
| `True` · `False` | 참·거짓 두 값만 있는 **부울(bool)**. 첫 글자는 대문자 |
| `type(값)` | 값의 자료형을 알려 줘요. 앞의 `class`는 Day 14에 배워요 |
| `age = age + 1` | 오른쪽(3 + 1 = 4)을 먼저 계산하고, 그다음 `age` 이름표를 4에 옮겨 붙여요 |

### 한 값을 여러 곳에 — card.py

[`card.py`](card.py)를 실행하면 셋째 줄이 `코비 는 3 살이에요.`처럼 나와요.
맨 위의 `name`만 바꾸면 이름이 들어간 **첫째 줄과 셋째 줄**이 함께 바뀌어요. 둘째 줄은 `age`만 쓰니 그대로예요.
`print`는 쉼표로 이은 값 사이에 늘 한 칸을 띄워요. 깔끔하게 붙여 쓰는 법은 Day 6에 배워요.

## 3. 이름 짓기 규칙

1. 영어 글자, 숫자, 밑줄(`_`)로 지어요. 두 단어면 `likes_code`처럼 밑줄로 이어요
2. 숫자로 시작할 수 없어요 (`2nd_name` ✕ → `name2` ○)
3. 대문자와 소문자는 다른 글자예요 (`name` ≠ `Name`)
4. 뜻이 보이게 지어요 (`x` ✕, `age` ○). `print`, `type`처럼 Python이 쓰는 이름은 피해요

## 4. 오늘의 미션

1. 나만의 프로필 변수 **네 개** 만들기: 문자열·정수·실수·부울이 하나씩 들어가게
   (사는 도시, 하루 공부 시간, 오늘 기온, 커피를 마셨는지 같은 것도 좋아요)
2. 네 변수를 모두 **`type()`**에 넣어 자료형 확인하기
3. 영상 댓글에 **`Day 4 완료`**와 함께 출력된 첫 줄 남기기 (실명·나이 대신 별명이나 예시 값으로 바꿔도 좋아요)

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
city = "서울"
study_minutes = 15
temperature = -2.5
had_coffee = False

print(city, study_minutes, temperature, had_coffee)
print(type(city))
print(type(study_minutes))
print(type(temperature))
print(type(had_coffee))
```

```
서울 15 -2.5 False
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

이름과 값은 여러분 것이면 돼요. 네 줄의 자료형이 `str`, `int`, `float`, `bool`로 하나씩 나오면 성공이에요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 | 이럴 때 | 고치기 |
|---|---|---|
| `SyntaxError: invalid decimal literal` | 이름이 숫자로 시작했어요 ([`oops.py`](oops.py)) | 숫자를 뒤로: `name2` |
| `NameError: name 'Name' is not defined. Did you mean: 'name'?` | 붙일 때와 부를 때 대소문자가 달라요 ([`oops2.py`](oops2.py)). `print`가 아니라 괄호 안의 `Name`이 문제예요 | 이름을 똑같이. 두세 글자 치고 자동 완성을 엔터로 고르면 오타가 줄어요 |
| `NameError: name 'true' is not defined. Did you mean: 'True'?` | `True`를 소문자로 썼어요 | 첫 글자를 대문자로 |
| 결과가 예전 그대로 | 저장하지 않고 실행했어요 | 저장(`⌘S` / `Ctrl+S`)하고 다시 실행 |
| `can't open file '…/day04/profile.py': [Errno 2] No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day04/profile.py`가 있는지 확인 |

## 파일

- [`profile.py`](profile.py): 오늘의 따라 하기 코드(영상과 같음)
- [`card.py`](card.py): 한 값을 여러 곳에 쓰는 예
- [`oops.py`](oops.py) · [`oops2.py`](oops2.py): 일부러 에러를 내는 예(실행하면 에러가 나는 게 정상)
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day04_slides.pdf`](day04_slides.pdf): 영상 슬라이드 19장(PDF)

## 내일 · Day 5

이 값들로 계산을 해요. 그리고 `"3" + 3`이 왜 에러인지 풀어 봐요.
