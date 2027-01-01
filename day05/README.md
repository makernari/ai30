# Day 5 · 연산과 형 변환: "3"+3은 왜 에러일까

**1부 Python 기초** 둘째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 작은 **가격 계산기**예요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요. 오늘 파일은 모두 이 안에 만들어요.

```
mkdir day05
```

## 2. 연산자 한눈에 — ops.py

7과 2로 실험한 결과예요. 오늘 다 외우지 않아도 돼요. 필요할 때 이 표를 다시 보면 돼요.

| 기호 | 이름 | `7 ○ 2` 결과 |
|---|---|---|
| `+` | 더하기 | `9` |
| `-` | 빼기 | `5` |
| `*` | 곱하기 | `14` |
| `/` | 나누기 (결과는 늘 실수 float) | `3.5` |
| `//` | 몫 | `3` |
| `%` | 나머지 | `1` |
| `**` | 거듭제곱 (`2 ** 10`) | `1024` |

비교 `>` `<` `==` `!=` `>=` `<=`의 결과는 언제나 `True` 아니면 `False`예요. `=` 하나는 이름표 붙이기, 같은지 물을 때는 `==` 두 개예요.

## 3. 따라 하기 — price.py

`day05` 폴더에 `price.py`를 만들고 열 줄을 입력해요(빈 줄 포함). 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
price = 4500
count = 3
total = price * count
print("합계:", total)

print(total / 2)
print(total // 2)
print(total % 1000)
print(total > 10000)
print(total == 13500)
```

터미널에서 실행해요.

```
python day05/price.py
```

결과 여섯 줄이 이렇게 나오면 성공이에요. 가격과 개수를 좋아하는 간식으로 바꿨다면 숫자는 달라져요.

```
합계: 13500
6750.0
6750
500
True
True
```

| 쓴 것 | 뜻 |
|---|---|
| `total = price * count` | 오른쪽을 먼저 계산(4500 × 3)하고 `total` 이름표를 붙여요 |
| `total / 2` | 나누어떨어져도 `6750.0`처럼 **실수(float)**로 나와요 |
| `total // 2` | 몫만 남겨 **정수(int)** `6750` |
| `total % 1000` | 천 원짜리로 내고 남는 잔돈, 나머지 `500`. 짝수인지 볼 때는 2로 나눠요: `total % 2`가 `0`이면 짝수, `1`이면 홀수 |
| `total > 10000` | 비교의 결과는 `True` · `False` |

### 할인과 계산 순서 — sale.py · more.py

- [`sale.py`](sale.py): 10% 할인. `total * 0.1` → `1350.0`, `total - sale` → `12150.0`, `int(total - sale)` → `12150`.
  정수에 실수를 곱하면 실수가 되고, `int()`는 소수점 아래를 **버려요**.
- [`more.py`](more.py): `2 + 3 * 4` → `14`(곱하기 먼저), `(2 + 3) * 4` → `20`(괄호 먼저).
  글자에도 써요: `"안녕" + "코비"` → `안녕코비`(빈칸 없이 이어 붙이기), `"하" * 3` → `하하하`(반복).

## 4. 오늘의 질문 — "3" + 3은 왜 에러일까

[`oops.py`](oops.py)를 실행하면 빨간 글씨가 나와요. 실행하면 에러가 나는 게 정상이에요.

```python
print("3" + 3)
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day05/oops.py", line 1, in <module>
    print("3" + 3)
          ~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

| 줄 | 뜻 |
|---|---|
| `TypeError` (맨 아래) | **무엇이**: 자료형이 맞지 않아요 |
| `can only concatenate str (not "int") to str` | 문자열에는 문자열만 이어 붙일 수 있고, 정수는 안 돼요 |
| `~~~~^~~` | **어디서**: `^`가 정확히 `+`를 가리켜요 |

`"3" + 3`은 숫자 6일 수도, 글자 "33"일 수도 있어요. Python은 짐작하지 않고 멈춰요. 순서를 바꿔 `3 + "3"`으로 써도 `TypeError`인데, 설명은 `unsupported operand type(s) for +: 'int' and 'str'`로 달라져요. 어느 쪽인지는 우리가 **형 변환**으로 정해 줘요.

## 5. 형 변환 — convert.py

자료형을 바꾸는 도구는 이름이 자료형과 같아요. `int()`는 숫자로, `str()`은 글자로 바꿔요.

```python
count = "3"
print(int(count) + 3)
print(count + str(3))
print(int("3") * 4500)
```

```
6
33
13500
```

키보드로 입력한 값, 파일에서 읽은 값, 인터넷에서 받은 값은 대부분 **글자**로 들어와요. 계산하려면 `int()`로 바꿔요.

바꿀 수 없는 값도 있어요. [`oops2.py`](oops2.py)의 `int("세 개")`는 이렇게 끝나요.

```
ValueError: invalid literal for int() with base 10: '세 개'
```

## 6. 오늘의 미션

1. 좋아하는 간식의 **가격과 개수로 합계**를 출력하기
2. 개수를 `"2"`처럼 따옴표 안의 글자로 넣어 곱한 합계를 10000과 비교해 `TypeError`를 만나 보고, **`int()`로 고쳐** 다시 계산하고 비교해 `True`나 `False`를 출력하기
3. 영상 댓글에 **`Day 5 완료`**와 함께 합계 한 줄 남기기

> **2번에서 곱하기는 에러가 안 나요.** `3800 * "2"`는 글자 `2`를 3800번 이어 붙인 긴 글자가 돼요(`"하" * 3`과 같아요). 에러는 그 글자를 숫자와 **비교할 때** 나요. 합계를 `print`하면 아주 길게 나오니, 이렇게 자료형만 확인해 보세요.
>
> ```python
> price = 3800
> count = "2"
> total = price * count
> print(type(total))
> print(total > 10000)
> ```
>
> ```
> <class 'str'>
> TypeError: '>' not supported between instances of 'str' and 'int'
> ```
>
> 셋째 줄을 `total = price * int(count)`로 고치면 합계가 `7600`이 되고 비교도 돼요.

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
price = 3800
count = "2"
total = price * int(count)
print("합계:", total)
print(total > 10000)
```

```
합계: 7600
False
```

간식과 숫자는 여러분 것이면 돼요. 마지막 줄이 `True`든 `False`든 비교 결과가 나오면 성공이에요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 | 이럴 때 | 고치기 |
|---|---|---|
| `TypeError: can only concatenate str (not "int") to str` | 글자와 숫자를 `+`로 섞었어요 ([`oops.py`](oops.py)) | 숫자로 계산하려면 `int("3")`, 글자로 이으려면 `str(3)` |
| `TypeError: '>' not supported between instances of 'str' and 'int'` | 글자를 숫자와 비교했어요 (미션 2번) | 곱하기 전에 `int(count)`로 바꾸기 |
| `ValueError: invalid literal for int() with base 10: '세 개'` | 숫자로 바꿀 수 없는 글자를 `int()`에 넣었어요 ([`oops2.py`](oops2.py)) | 따옴표 안에 숫자만: `int("3")` |
| 결과가 `6750.0`처럼 `.0`이 붙어요 | `/` 나누기는 늘 실수예요 | 몫만 원하면 `//`, 버려도 되면 `int()` |
| 결과가 예전 그대로 | 저장하지 않고 실행했어요 | 저장(`⌘S` / `Ctrl+S`)하고 다시 실행 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day05/price.py`가 있는지 확인 |

## 파일

- [`price.py`](price.py): 오늘의 따라 하기 코드(영상과 같음)
- [`ops.py`](ops.py): 연산자 표 실험(7과 2)
- [`sale.py`](sale.py) · [`more.py`](more.py): 10% 할인, 계산 순서, 글자의 `+` · `*`
- [`convert.py`](convert.py): `int()` · `str()` 형 변환
- [`oops.py`](oops.py) · [`oops2.py`](oops2.py): 일부러 에러를 내는 예(실행하면 에러가 나는 게 정상)
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day05_slides.pdf`](day05_slides.pdf): 영상 슬라이드 19장(PDF)

## 내일 · Day 6

키보드로 값을 입력받고, 조건문으로 프로그램이 스스로 판단하게 해요. Day 4에 본 빈칸 문제를 푸는 f-string도 배워요.
