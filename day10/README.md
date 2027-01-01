# Day 10 · 튜플·집합·문자열 다듬기와 컴프리헨션 · 중간 점검

**1부 Python 기초** 일곱째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **지저분한 별자리 입력을 다듬는 프로그램** `clean.py`예요. 사람이 대충 입력한 값을 깔끔하게 만들어 두면, 마지막에 완성할 AI 오늘의 운세에 넘길 값도 믿을 수 있어요. 그리고 오늘은 첫 열흘을 되짚는 **중간 점검** 날이에요(맨 아래 점검표).

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요. 열째 날이라 숫자가 두 자리예요.

```
mkdir day10
```

폴더는 한 번만 만들면 돼요. `already exists`나 `File exists`가 나오면 이미 있다는 뜻이니 그대로 써요.

## 2. 튜플 — pair.py · oops.py

대괄호 대신 **소괄호**로 묶으면 튜플이에요. 꺼내는 법은 리스트와 같아요.

```python
lucky = (7, "파랑")
print(lucky)
print(lucky[0])
number, color = lucky
print(f"숫자 {number}, 색 {color}")
```

```
(7, '파랑')
7
숫자 7, 색 파랑
```

`number, color = lucky`처럼 쓰면 첫 값은 `number`에, 둘째 값은 `color`에 한 번에 나눠 담겨요. 이걸 **언패킹**(풀어 담기)이라고 해요. 어제 `for key, value in fortune.items():`로 키와 값을 꺼낸 것도 사실 이 풀어 담기였어요. 왼쪽 이름 수와 값 개수가 같아야 해요.

튜플은 **한 번 만들면 바꿀 수 없어요**. [`oops.py`](oops.py)는 일부러 값을 바꿔 봐요. 실행하면 에러가 나는 게 정상이에요.

```python
lucky = (7, "파랑")
lucky[0] = 8
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day10/oops.py", line 2, in <module>
    lucky[0] = 8
    ~~~~~^^^
TypeError: 'tuple' object does not support item assignment
```

`append()`도 없어요. 그래서 **바뀌면 안 되는 묶음**에 써요. 행운의 숫자와 색처럼 늘 함께 다니는 짝, 날짜의 연·월·일, 지도의 좌표 같은 것들이에요. 실수로 바꾸려 하면 에러로 막아 줘요.

## 3. 집합 — unique.py

```python
answers = ["물병자리", "양자리", "물병자리", "사자자리", "양자리"]
kinds = set(answers)
print(len(answers), len(kinds))
print("양자리" in kinds)
print(sorted(kinds))
```

```
5 3
True
['물병자리', '사자자리', '양자리']
```

| 쓴 것 | 뜻 |
|---|---|
| `set(answers)` | 겹치는 값은 하나만 남겨요. 5개 → 3종류 |
| `"양자리" in kinds` | 들어 있는지 물어요 → `True` |
| `sorted(kinds)` | 집합에는 **순서가 없어서** 인덱스로 못 꺼내고 출력 순서도 그때그때 달라요. `sorted()`로 가나다순 리스트로 바꿔 보여 줘요 |

몇 명이 냈는지는 리스트로, **몇 종류인지는 집합으로** 세요.

## 4. 문자열 다듬기 — tidy.py

```python
raw = "  물병자리  "
print(f"[{raw}]")
print(f"[{raw.strip()}]")
print("LEO".lower())
print("양자리,물병자리,사자자리".split(","))
```

```
[  물병자리  ]
[물병자리]
leo
['양자리', '물병자리', '사자자리']
```

빈칸은 눈에 안 보여서 앞뒤에 `[ ]`를 붙여 출력했어요.

| 도구 | 하는 일 |
|---|---|
| `.strip()` | 앞뒤 빈칸만 지워요. 가운데 빈칸은 그대로 |
| `.lower()` | 영어 대문자를 소문자로 (`LEO` → `leo`) |
| `.split(",")` | 쉼표마다 잘라 리스트로 돌려줘요 |

- 세 도구 모두 **원래 문자열은 그대로** 두고, 다듬은 새 값을 돌려줘요. 다듬은 값을 쓰려면 변수에 다시 담아요(`raw = raw.strip()`).
- Day 6에서 글자 비교는 빈칸 하나까지 같아야 `True`라고 했죠. 입력받은 값은 **비교하기 전에 `strip()`부터** 하면 엉뚱한 `False`를 막을 수 있어요.

## 5. 컴프리헨션 — comp.py

```python
numbers = [1, 2, 3]
doubled = []
for n in numbers:
    doubled.append(n * 2)
print(doubled)
print([n * 2 for n in numbers])
print([n for n in numbers if n != 2])
```

```
[2, 4, 6]
[2, 4, 6]
[1, 3]
```

위쪽 네 줄(`for` + `append`)과 `[n * 2 for n in numbers]` 한 줄은 같은 일을 해요. 읽는 순서는 이래요.

```
[담을 값  for 이름 in 목록  if 조건]
```

- 앞에는 **담을 값**, 가운데는 **반복**, 끝의 `if`는 있어도 되고 없어도 돼요. 조건이 `True`인 값만 담겨요.
- 한 줄이 너무 길어지거나 `if`가 여러 개 붙으면 오히려 읽기 어려워요. 그럴 땐 `for` 반복으로 풀어 써요.

## 6. 따라 하기 — clean.py

`day10` 폴더에 `clean.py`를 만들고 여섯 줄을 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
raw = input("별자리들을 쉼표로: ")
parts = raw.split(",")
print(parts)
signs = [p.strip() for p in parts if p.strip()]
print(signs)
print(sorted(set(signs)))
```

터미널에서 실행하고, 별자리를 **일부러 지저분하게** 넣어 봐요. 빈칸을 섞고, 쉼표를 두 번 찍고, 같은 별자리를 두 번 써요.

```
python day10/clean.py
```

```
별자리들을 쉼표로:  물병자리 , 양자리,, 사자자리 ,물병자리
[' 물병자리 ', ' 양자리', '', ' 사자자리 ', '물병자리']
['물병자리', '양자리', '사자자리', '물병자리']
['물병자리', '사자자리', '양자리']
```

| 줄 | 하는 일 |
|---|---|
| `raw.split(",")` | ① 쉼표마다 자르기. 쉼표 두 개 사이는 빈 문자열 `''`이 돼요 |
| `[p.strip() for p in parts if p.strip()]` | ② 조각마다 앞뒤 빈칸을 털고, 털고 나서 비어 있지 않은 것만 담기 |
| `sorted(set(signs))` | ③ 겹친 것을 하나로 모아 정렬 → 세 종류 |

빈칸과 쉼표를 마음껏 섞어도 깔끔한 결과가 나오면 성공이에요. 더 해 볼 것:

- 대문자 영어 별자리(`LEO`, `Aries`)를 섞어 넣고, 컴프리헨션의 `p.strip()` 뒤에 `.lower()`를 이어 붙여 보기
- `len()`으로 종류가 몇 개인지 출력해 보기

## 7. 한 표로 정리 — 그릇 네 가지

| 모양 | 그릇 | 특징 |
|---|---|---|
| `[ ]` | 리스트 | 순서 있음 · 바꿀 수 있음 |
| `( )` | 튜플 | 순서 있음 · 바꿀 수 없음 |
| `{키: 값}` | 딕셔너리 | 키와 값 · 이름으로 찾기 |
| `{ }` | 집합 | 값만 · 중복 없음 · 순서 없음 (빈 집합은 `set()`) |

고르는 질문 세 가지: **순서가 필요한가? 바꿔야 하는가? 이름으로 찾는가?**
운세 프로그램에서는 별자리 목록은 리스트, 운세 한 장은 딕셔너리, 겹침 검사는 집합이 맡아요.

## 8. 퀴즈

아래 코드의 결과는 무엇일까요?

```python
print(len(set(["양자리", "양자리", "게자리"])))
```

1. 3
2. 2
3. 1

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. 집합은 겹치는 값을 하나만 남기니까 양자리 하나, 게자리 하나, 두 개가 남아요. 리스트 그대로 `len()`을 했다면 3이었겠죠.

```
2
```

몇 명이 참여했는지는 리스트로, 몇 종류인지는 집합으로 세면 돼요.

</details>

## 9. 오늘의 미션

1. 빈칸과 쉼표가 엉망인 **별자리 문자열**을 하나 만들고, **`split` · `strip` · 컴프리헨션**으로 깨끗한 리스트 만들기
2. **`set`으로 종류가 몇 개인지** 세고, **`sorted`로 정렬해** 출력하기
3. 별자리와 행운의 숫자를 **튜플로 묶고 언패킹**해 한 문장으로 출력하기. 영상 댓글에 **`Day 10 완료`**와 함께, 아래 점검표에서 막힌 줄이 있었다면 그 번호도 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
raw = " 사자자리 ,게자리,, 사자자리, 처녀자리 "
signs = [p.strip() for p in raw.split(",") if p.strip()]
print(signs)
kinds = sorted(set(signs))
print(f"모두 {len(signs)}개, 종류 {len(kinds)}개: {kinds}")
best = ("사자자리", 1)
sign, number = best
print(f"{sign}의 행운의 숫자는 {number}")
```

```
['사자자리', '게자리', '사자자리', '처녀자리']
모두 4개, 종류 3개: ['게자리', '사자자리', '처녀자리']
사자자리의 행운의 숫자는 1
```

문자열과 숫자는 여러분 것이면 돼요. 아무리 엉망으로 넣어도 깨끗한 리스트와 종류 수가 나오면 성공이에요.

</details>

## 10. 중간 점검 — 여기까지 꼭 되는 것

오늘로 서른 날 중 열흘을 왔어요. 내일부터 배울 함수, 모듈, 예외 처리, 클래스는 모두 지금까지의 재료를 조립하는 방법이에요. 아홉 줄을 하나씩 읽으면서 **바로 할 수 있으면 체크**하세요.

**점검표 ① Day 1~5**

- [ ] 1. VS Code로 `AI-Dev-30` 폴더 열기 — [Day 3](../day03/)
- [ ] 2. 새 터미널에서 `(.venv)` 확인 — [Day 3](../day03/)
- [ ] 3. `python dayNN/파일.py` 실행 — [Day 2](../day02/) · [Day 3](../day03/)
- [ ] 4. 변수 · 자료형 · `type()` — [Day 4](../day04/)
- [ ] 5. 연산 · `int()` · `str()` 형 변환 — [Day 5](../day05/)

**점검표 ② Day 6~9**

- [ ] 6. `input` · f-string · `if` / `elif` / `else` — [Day 6](../day06/)
- [ ] 7. `for` · `range` · `while` · `break` — [Day 7](../day07/)
- [ ] 8. 리스트 인덱스 · `append` · `copy` — [Day 8](../day08/)
- [ ] 9. 딕셔너리 · `get` · `items` — [Day 9](../day09/)
- \+ 오늘 배운 `strip` · `split` · 컴프리헨션은 다음 열흘 동안 계속 다시 만나요. 지금 완벽하지 않아도 괜찮아요.

**막혔을 때 따라잡기 세 가지**

1. **그 날 영상 다시 보기**: 설명란 목차를 누르면 필요한 장면으로 바로 가요.
2. **이 저장소의 그 날 폴더**(`dayNN`)를 열어, 정답 코드와 실제 실행 기록(`run_log.txt`)을 내 결과와 한 줄씩 비교해요.
3. **Day 10 영상의 고정 댓글**에 `Day N 어디서 막힘`을 남겨요. 미리 만든 강의라 바로 고칠 수는 없지만, 모인 의견은 보충 영상으로 답할게요. 같은 곳에서 막힌 분 댓글에 먼저 답을 달아 주시면 더 좋아요.

망설여지는 줄이 있어도 부끄러운 일이 아니에요. 다시 보는 사람이 끝까지 가요.

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `TypeError: 'tuple' object does not support item assignment` | 튜플의 값을 바꾸려 했어요 ([`oops.py`](oops.py)) | 바꿔야 하는 값이면 리스트 `[ ]`로 만들기 |
| `ValueError: too many values to unpack` · `not enough values to unpack` | 언패킹할 때 왼쪽 이름 수와 값 개수가 달라요 | `number, color = lucky`처럼 개수를 맞추기 |
| `TypeError: 'set' object is not subscriptable` | 집합을 `kinds[0]`처럼 인덱스로 꺼내려 했어요 | `sorted(kinds)[0]`처럼 리스트로 바꿔서 꺼내기 |
| 결과에 빈 문자열 `''`이 섞여요 | 쉼표가 두 번 찍혀 빈 조각이 생겼어요 | 컴프리헨션 끝에 `if p.strip()` |
| `strip()`을 했는데 빈칸이 그대로예요 | 다듬은 새 값을 변수에 다시 담지 않았어요 | `raw = raw.strip()` |
| 집합 출력 순서가 매번 달라요 | 집합에는 순서가 없어요(정상) | 보여 줄 때는 `sorted()` |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day10/clean.py`가 있는지 확인 |

## 파일

- [`clean.py`](clean.py): 오늘의 따라 하기 코드(영상과 같음)
- [`pair.py`](pair.py): 튜플 만들기·꺼내기·언패킹
- [`oops.py`](oops.py): 튜플 값을 바꾸려다 나는 에러(실행하면 에러가 나는 게 정상)
- [`unique.py`](unique.py): 집합으로 종류 세기, `in`, `sorted()`
- [`tidy.py`](tidy.py): `strip()` · `lower()` · `split()`
- [`comp.py`](comp.py): `for` + `append`와 컴프리헨션 비교, `if`로 걸러 내기
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day10_slides.pdf`](day10_slides.pdf): 영상 슬라이드 20장(PDF)

## 내일 · Day 11

코드를 묶어 이름을 붙이는 **함수**를 배워요. 가짜 운세를 돌려주는 함수를 만들어요. 열흘 완주, 축하해요!
