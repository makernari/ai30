# Day 8 · 리스트: 여러 값을 줄 세우기와 복사 함정

**1부 Python 기초** 다섯째 날이자 **둘째 주의 첫날**이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **기분 점수로 행운의 색을 골라 주는 프로그램** `lucky.py`예요. 그리고 초보자가 가장 많이 빠지는 함정, **같은 리스트를 두 이름이 가리키는 문제**도 풀어 봐요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요. 오늘 파일은 모두 이 안에 만들어요.

```
mkdir day08
```

폴더는 한 번만 만들면 돼요. `already exists`나 `File exists`가 나오면 이미 있다는 뜻이니 그대로 써요.

## 2. 리스트 만들고 꺼내기 — colors.py

리스트는 **번호 칸이 한 줄로 있는 색연필 통**이에요. 대괄호 안에 값을 쉼표로 이어 넣고, 통 전체에 이름표(`colors`) 하나를 붙여요.

```python
colors = ["빨강", "주황", "노랑", "초록", "파랑"]
print(colors)
print(colors[0], colors[1])
print(colors[-1])
print(len(colors))
```

```
['빨강', '주황', '노랑', '초록', '파랑']
빨강 주황
파랑
5
```

| 쓴 것 | 뜻 |
|---|---|
| `colors[0]` | 첫 칸. **인덱스는 0부터** 세요(어제 `range()`와 같아요) |
| `colors[-1]` | 끝 칸. 뒤에서 첫째 칸이라는 뜻 |
| `len(colors)` | 칸 개수 → `5`. 칸이 다섯이면 인덱스는 `0`~`4`, 마지막 번호는 **개수보다 하나 작아요** |

리스트에는 숫자도 글자도 섞어 넣을 수 있지만, 보통은 행운의 색 목록, 별자리 목록처럼 같은 종류를 모아 담아요.

## 3. 슬라이스 — slice.py

대괄호 안에 `시작:끝`을 쓰면 여러 칸을 한꺼번에 잘라 내요. **끝 번호는 포함하지 않아요.**

```python
colors = ["빨강", "주황", "노랑", "초록", "파랑"]
print(colors[1:3])
print(colors[:2])
print(colors[3:])
```

```
['주황', '노랑']
['빨강', '주황']
['초록', '파랑']
```

| 쓴 것 | 뜻 |
|---|---|
| `colors[1:3]` | 1번부터 3번 **바로 앞**까지 → 주황, 노랑 |
| `colors[:2]` | 앞을 비우면 처음부터 → 앞의 두 개 |
| `colors[3:]` | 뒤를 비우면 끝까지 → 3번 칸(네 번째 색)부터 끝까지 |

슬라이스 결과는 **새 리스트**라서 대괄호에 담겨 나와요.

## 4. 바꾸기 · 더하기 · 들어 있나 — change.py · more.py

```python
colors = ["빨강", "주황", "노랑", "초록", "파랑"]
colors[0] = "분홍"
colors.append("보라")
print(colors)
print(len(colors))
print("파랑" in colors)
print("검정" in colors)
```

```
['분홍', '주황', '노랑', '초록', '파랑', '보라']
6
True
False
```

[`more.py`](more.py)에서 도구를 몇 개 더 써 봐요.

```python
colors = ["빨강", "주황", "노랑", "초록", "파랑"]
colors.remove("주황")
print(colors)
colors.sort()
print(colors)
empty = []
empty.append("하양")
print(empty, len(empty))
```

```
['빨강', '노랑', '초록', '파랑']
['노랑', '빨강', '초록', '파랑']
['하양'] 1
```

| 쓴 것 | 뜻 |
|---|---|
| `colors[0] = "분홍"` | 첫 칸의 값을 바꿔요. 리스트는 만든 뒤에도 바꿀 수 있어요 |
| `colors.append("보라")` | 맨 뒤에 하나 더해요 |
| `"파랑" in colors` | 들어 있으면 `True`, 없으면 `False`. 결과가 부울이라 `if` 조건에 바로 써요 |
| `colors.remove("주황")` | 그 값이 든 칸을 빼고, 뒤의 값들이 한 칸씩 당겨져요 |
| `colors.sort()` | 순서대로 정렬해요. 한글은 가나다순이 돼요 |
| `empty = []` | 빈 리스트. 비워 두고 반복하며 `append`로 하나씩 채우는 모양을 아주 자주 써요 |

점 뒤에 붙는 이런 도구를 **메서드**라고 해요. 자세한 건 Day 14에 배워요.

## 5. 따라 하기 — lucky.py

`day08` 폴더에 `lucky.py`를 만들고 여섯 줄을 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
colors = ["빨강", "주황", "노랑", "초록", "파랑"]
score = int(input("기분 점수(1~10): "))
index = score % len(colors)
print(f"오늘 행운의 색: {colors[index]}")
for color in colors:
    print("-", color)
```

터미널에서 실행해요.

```
python day08/lucky.py
```

`7`과 `3`을 넣었을 때예요.

```
기분 점수(1~10): 7
오늘 행운의 색: 노랑
- 빨강
- 주황
- 노랑
- 초록
- 파랑
```

```
기분 점수(1~10): 3
오늘 행운의 색: 초록
- 빨강
- 주황
- 노랑
- 초록
- 파랑
```

- `score % len(colors)`는 점수를 색 개수로 나눈 **나머지**(Day 5의 `%`)예요. `7 % 5`는 `2`라서 2번 칸 노랑이에요. 나머지는 늘 `0`~`4`라서 점수가 아무리 커도 `IndexError`가 나지 않아요.
- 색 개수를 `len()`으로 구했기 때문에, 리스트에 색을 더 넣어도 다른 줄은 고치지 않아도 돼요.
- 마지막 두 줄은 어제 배운 `for`예요. 인덱스를 직접 세지 않고 처음부터 끝까지 값을 하나씩 꺼내요. 반복 이름표는 `color`, 리스트는 `colors`처럼 단수와 복수로 지어요.

## 6. 일부러 틀려 보기 — oops.py

실행하면 에러가 나는 게 정상이에요. [`oops.py`](oops.py)는 다섯 칸짜리 리스트의 5번 칸을 꺼내요.

```python
colors = ["빨강", "주황", "노랑", "초록", "파랑"]
print(colors[5])
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day08/oops.py", line 2, in <module>
    print(colors[5])
          ~~~~~~^^^
IndexError: list index out of range
```

| 맨 아랫줄 | 뜻 |
|---|---|
| `IndexError: list index out of range` | 번호가 범위를 벗어났어요. 칸이 다섯이면 마지막 번호는 `4`예요. 다섯 번째 칸은 `colors[4]` |

`IndexError`를 만나면 `print(len(colors))`로 길이를 출력해, 내가 쓴 번호와 나란히 놓고 비교해 보세요.

## 7. 오늘의 함정 — share.py · fix.py

친구에게 내 목록을 "복사"해 주고, 친구 목록에 검정을 더했어요.

```python
mine = ["빨강", "노랑"]
yours = mine
yours.append("검정")
print("내 목록:", mine)
print("네 목록:", yours)
print(mine is yours)
```

```
내 목록: ['빨강', '노랑', '검정']
네 목록: ['빨강', '노랑', '검정']
True
```

나는 아무것도 안 했는데 **내 목록에도 검정**이 들어 있어요. `yours = mine`은 색연필 통을 하나 더 만드는 게 아니라, **원래 통에 이름표를 하나 더 붙이는 것**이에요. 통은 하나, 이름표는 둘이에요. `mine is yours`는 두 이름이 같은 리스트를 가리키는지 묻는 비교라 `True`가 나와요.

진짜 복사본이 필요하면 `.copy()`를 써요. [`fix.py`](fix.py)는 둘째 줄만 달라요.

```python
mine = ["빨강", "노랑"]
yours = mine.copy()
yours.append("검정")
print("내 목록:", mine)
print("네 목록:", yours)
print(mine is yours)
```

```
내 목록: ['빨강', '노랑']
네 목록: ['빨강', '노랑', '검정']
False
```

| 쓴 것 | 뜻 |
|---|---|
| `yours = mine` | 이름표만 하나 더. 한쪽을 고치면 다른 쪽에서도 보여요 |
| `yours = mine.copy()` | 통을 하나 더 만들고 안의 값도 옮겨 담아요. 원본은 그대로 |
| `yours = mine[:]` | 처음부터 끝까지 슬라이스해도 같은 복사본이 생겨요 |
| `mine is yours` | 같은 리스트인지 묻기. 이름표만 둘이면 `True`, 복사본이면 `False` |

숫자나 글자는 바꿀 수 없는 값이라 이 문제가 드러나지 않지만, 리스트처럼 **바꿀 수 있는 값**에서는 꼭 조심해요. 원본을 지키면서 고쳐 보고 싶을 때는 **먼저 `copy()`**.

## 8. 퀴즈

아래 코드의 결과는 무엇일까요?

```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

1. `[1, 2]`
2. `[1, 2, 3]`
3. 에러

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. `b = a`는 이름표만 하나 더 붙였을 뿐, 리스트는 하나예요. 그래서 `b`로 넣은 `3`이 `a`에서도 보여요.

터미널에서 한 줄로 확인해 볼 수도 있어요.

```
python -c 'a = [1, 2]; b = a; b.append(3); print(a)'
```

```
[1, 2, 3]
```

원본을 지키려면 `b = a.copy()`였어요.

</details>

## 9. 오늘의 미션

1. 내가 좋아하는 **색 네 개로 리스트**를 만들고, **`append`로 하나를 더한 뒤 첫 칸과 끝 칸**을 출력하기 (끝 칸은 `-1`로)
2. **슬라이스로 가운데 두 색**(두 번째와 세 번째)을 잘라 출력하기
3. **`copy()`로 "오늘 목록"**을 따로 만들어 색을 하나 더하고, 원래 목록이 그대로인지 확인하기. 그리고 영상 댓글에 **`Day 8 완료`**와 내 행운의 색 목록 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
colors = ["하양", "하늘", "민트", "살구"]
colors.append("보라")
print(colors[0], colors[-1])
print(colors[1:3])
today = colors.copy()
today.append("금색")
print("원래 목록:", colors)
print("오늘 목록:", today)
```

```
하양 보라
['하늘', '민트']
원래 목록: ['하양', '하늘', '민트', '살구', '보라']
오늘 목록: ['하양', '하늘', '민트', '살구', '보라', '금색']
```

색은 여러분 것이면 돼요. 원래 목록에 `금색`이 없으면 성공이에요. `today = colors`로 바꿔 실행해 보면 원래 목록에도 `금색`이 들어가는 걸 볼 수 있어요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `IndexError: list index out of range` | 없는 칸 번호를 썼어요 ([`oops.py`](oops.py)) | `len()`으로 길이를 출력해 보고, 마지막 번호는 길이 − 1 |
| 슬라이스 결과가 하나 모자라요 | 끝 번호는 포함하지 않아요 | `[1:3]`은 1번·2번. 3번까지 원하면 `[1:4]` |
| 친구 목록을 고쳤는데 내 목록도 바뀌어요 | `yours = mine`으로 이름표만 하나 더 붙였어요 ([`share.py`](share.py)) | `yours = mine.copy()` ([`fix.py`](fix.py)) |
| `ValueError: list.remove(x): x not in list` | 리스트에 없는 값을 `remove`했어요 | `if "주황" in colors:`로 먼저 확인 |
| 점수를 넣었는데 `TypeError` | `input()`으로 받은 글자를 그대로 `%` 계산에 썼어요 | `int(input(...))`로 받기 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day08/lucky.py`가 있는지 확인 |

## 파일

- [`lucky.py`](lucky.py): 오늘의 따라 하기 코드(영상과 같음)
- [`colors.py`](colors.py): 리스트 만들기, 인덱스 `0` · `-1`, `len()`
- [`slice.py`](slice.py): 슬라이스 `[시작:끝]`
- [`change.py`](change.py) · [`more.py`](more.py): 바꾸기 · `append` · `in` · `remove` · `sort` · 빈 리스트
- [`oops.py`](oops.py): 일부러 `IndexError`를 내는 예(실행하면 에러가 나는 게 정상)
- [`share.py`](share.py) · [`fix.py`](fix.py): 같은 리스트 함정과 `copy()`로 해결
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록

## 내일 · Day 9

번호 대신 **이름으로 값을 찾는 딕셔너리**를 배워요. 운세 한 장을 딕셔너리로 담아 보고, AI가 줄 응답 모양도 미리 만나요.
