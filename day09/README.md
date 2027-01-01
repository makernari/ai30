# Day 9 · 딕셔너리: 이름으로 찾는 데이터

**1부 Python 기초** 여섯째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **운세 한 장을 딕셔너리로 담는 프로그램** `fortune.py`예요. 키 이름은 마지막에 완성할 AI 오늘의 운세가 AI에게 받을 응답과 똑같이 지어요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요. 오늘 파일은 모두 이 안에 만들어요.

```
mkdir day09
```

폴더는 한 번만 만들면 돼요. `already exists`나 `File exists`가 나오면 이미 있다는 뜻이니 그대로 써요.

## 2. 딕셔너리 만들기 — card.py

어제 리스트는 **번호**로 값을 꺼냈어요. 행운의 숫자가 몇 번 칸이었는지 기억해야 했죠. 딕셔너리는 번호 대신 **이름**으로 찾아요. 서랍마다 이름표가 붙은 서랍장을 떠올리면 돼요. 이름표가 **키**, 서랍 안의 내용이 **값**이에요.

```python
card = {"sign": "물병자리", "message": "작은 도전이 큰 기쁨이 돼요",
        "color": "파랑", "number": 7}
print(card)
print(card["sign"])
print(card["number"] + 1)
```

```
{'sign': '물병자리', 'message': '작은 도전이 큰 기쁨이 돼요', 'color': '파랑', 'number': 7}
물병자리
8
```

| 쓴 것 | 뜻 |
|---|---|
| `{ 키: 값, 키: 값 }` | 중괄호 안에 `키: 값`을 쉼표로 이어요. 키는 보통 따옴표로 감싼 영어 단어로 지어요 |
| `card["sign"]` | 리스트처럼 대괄호를 쓰되, 번호 대신 **키**를 넣어요 |
| `card["number"] + 1` | 값이 정수라서 계산도 그대로 돼요 → `8` |

딕셔너리가 길어서 한 줄에 다 안 들어가면, 쉼표 뒤에서 줄을 나눠도 돼요. 중괄호가 닫힐 때까지 Python은 한 문장으로 읽어요.

## 3. 바꾸기 · 더하기 — change.py

```python
card = {"sign": "물병자리", "color": "파랑", "number": 7}
card["color"] = "초록"
card["date"] = "2027-01-09"
print(card)
print(len(card))
print("sign" in card)
```

```
{'sign': '물병자리', 'color': '초록', 'number': 7, 'date': '2027-01-09'}
4
True
```

| 쓴 것 | 뜻 |
|---|---|
| `card["color"] = "초록"` | **있는 키**에 넣으면 바꾸기. 파랑이 초록으로 바뀌어요 |
| `card["date"] = "2027-01-09"` | **없는 키**에 넣으면 더하기. 새 서랍이 맨 끝에 생겨요 |
| `len(card)` | 키와 값 **쌍의 개수** → `4` |
| `"sign" in card` | 그 **키**가 있는지 물어요 → `True` |

같은 키는 두 번 들어갈 수 없어요. 같은 키에 다시 넣으면 앞의 값이 바뀔 뿐이에요.

## 4. 일부러 틀려 보기 — oops.py

실행하면 에러가 나는 게 정상이에요. [`oops.py`](oops.py)는 카드에 없는 키 `lucky`를 대괄호로 꺼내요.

```python
card = {"sign": "물병자리", "color": "파랑", "number": 7}
print(card["lucky"])
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day09/oops.py", line 2, in <module>
    print(card["lucky"])
          ~~~~^^^^^^^^^
KeyError: 'lucky'
```

맨 아랫줄 `KeyError: 'lucky'`는 "그런 이름표가 붙은 서랍은 없어요"라는 뜻이에요. 문제의 키 이름이 따옴표 안에 그대로 보여요. 어제 리스트의 `IndexError`와 비슷하죠.

- 먼저 **철자**를 확인해요. 대문자와 소문자, 밑줄 하나까지 정확히 같아야 해요(`"Sign"`, `"lucky color"`는 다른 키).
- 정말로 없을 수도 있는 키라면, 다음 절의 `get`을 써요.

## 5. 에러 없이 꺼내기 — get.py

```python
card = {"sign": "물병자리", "color": "파랑", "number": 7}
print(card.get("color"))
print(card.get("lucky"))
print(card.get("lucky", "없음"))
```

```
파랑
None
없음
```

| 쓴 것 | 결과 | 뜻 |
|---|---|---|
| `card.get("color")` | `파랑` | 있는 키는 대괄호와 똑같이 꺼내요 |
| `card.get("lucky")` | `None` | 없는 키는 에러 대신 `None`(값이 없다는 뜻의 특별한 값) |
| `card.get("lucky", "없음")` | `없음` | 두 번째 값을 주면, 키가 없을 때 그 값을 대신 돌려줘요(기본값) |

AI가 준 응답에는 기대한 키가 빠져 있을 때가 있어요. 그럴 때 `get`과 기본값이 프로그램을 지켜 줘요.

## 6. 딕셔너리 반복 — loop.py

```python
card = {"sign": "물병자리", "color": "파랑", "number": 7}
for key in card:
    print(key)
for key, value in card.items():
    print(f"{key} → {value}")
```

```
sign
color
number
sign → 물병자리
color → 파랑
number → 7
```

- `for key in card:`는 **키**를 하나씩 꺼내요.
- `for key, value in card.items():`는 한 바퀴에 **키와 값을 한 쌍씩** 꺼내 두 이름표에 나눠 붙여요.
- 출력이 **넣은 순서 그대로**예요. 딕셔너리가 넣은 순서를 지키는 건 지금 Python의 언어 규칙이라 믿고 써도 돼요.

## 7. 리스트와 딕셔너리를 함께 — cards.py · nested.py

**딕셔너리의 리스트** [`cards.py`](cards.py): 운세 카드 딕셔너리 세 장을 리스트에 담았어요.

```python
cards = [
    {"sign": "양자리", "color": "빨강", "number": 3},
    {"sign": "물병자리", "color": "파랑", "number": 7},
    {"sign": "사자자리", "color": "노랑", "number": 1},
]
print(len(cards))
print(cards[1]["sign"])
for card in cards:
    print(f"{card['sign']}: 행운의 색 {card['color']}, 숫자 {card['number']}")
```

```
3
물병자리
양자리: 행운의 색 빨강, 숫자 3
물병자리: 행운의 색 파랑, 숫자 7
사자자리: 행운의 색 노랑, 숫자 1
```

`cards[1]["sign"]`은 **번호로 카드를 고르고, 이름으로 서랍을 여는** 거예요. f-string 바깥이 큰따옴표라서, 안쪽 키는 작은따옴표 `'sign'`으로 감쌌어요.

**딕셔너리 안의 리스트** [`nested.py`](nested.py): 행운의 색을 두 개 주고 싶어서 `colors` 키의 값으로 리스트를 넣었어요.

```python
card = {"sign": "물병자리", "colors": ["파랑", "하양"], "number": 7}
print(card["colors"])
print(card["colors"][0])
card["colors"].append("은색")
print(len(card["colors"]))
print(list(card.keys()))
print(list(card.values()))
```

```
['파랑', '하양']
파랑
3
['sign', 'colors', 'number']
['물병자리', ['파랑', '하양', '은색'], 7]
```

`card["colors"][0]`은 반대로 **이름으로 서랍을 열고, 번호로 칸을 고르는** 거예요. `.keys()`는 키만, `.values()`는 값만 모아 주고, `list( )`로 감싸면 보기 좋은 리스트로 출력돼요.

### 왜 이 모양이 중요할까

AI API는 대부분 아래 같은 모양으로 답을 돌려줘요. 마지막 주에 Gemini에게 받을 운세 응답의 **모양**이에요(실제 응답이 아니라 모양만 보여 주는 예, 값은 오늘 `fortune.py`와 같게 적었어요). 마지막 주에 AI가 주는 것은 `message`, `lucky_color`, `lucky_number` 세 개이고, `sign`은 내 코드가 더해요.

```
{
  "sign": "물병자리",
  "message": "작은 도전이 큰 기쁨이 돼요",
  "lucky_color": "파랑",
  "lucky_number": 7
}
```

중괄호 · 키 · 값이 오늘 만든 딕셔너리와 똑같죠. 이 글자 모양을 **JSON**이라고 부르고, Day 17에 자세히 배워요. 여러 날의 운세를 모으면 바로 **딕셔너리의 리스트**가 돼요.

## 8. 따라 하기 — fortune.py

`day09` 폴더에 `fortune.py`를 만들고 열세 줄을 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
nickname = input("별명: ")
sign = input("별자리: ")
fortune = {
    "sign": sign,
    "message": "작은 도전이 큰 기쁨이 돼요",
    "lucky_color": "파랑",
    "lucky_number": 7,
}
print(f"{nickname}님의 오늘 운세 ({fortune['sign']})")
print(fortune["message"])
print(f"행운의 색: {fortune['lucky_color']}")
print(f"행운의 숫자: {fortune['lucky_number']}")
print(fortune.get("warning", "재미로 보는 운세예요"))
```

터미널에서 실행해요.

```
python day09/fortune.py
```

`코비` · `물병자리`를 넣었을 때예요. 내 별명과 별자리를 넣으면 첫 줄 글자가 달라져요. 운세 세 줄과 `재미로 보는 운세예요`가 나오면 성공이에요.

```
별명: 코비
별자리: 물병자리
코비님의 오늘 운세 (물병자리)
작은 도전이 큰 기쁨이 돼요
행운의 색: 파랑
행운의 숫자: 7
재미로 보는 운세예요
```

- `"sign": sign`: 키 `"sign"`의 값으로 입력받은 별자리(변수 `sign`)를 넣어요.
- 메시지·행운의 색·행운의 숫자는 지금은 직접 적었지만, 마지막 주에는 이 자리를 AI가 채워요. 키 이름도 그때 쓸 이름과 똑같이 지었어요.
- 딕셔너리가 길면 이렇게 **한 줄에 한 쌍씩** 써도 돼요. 마지막 쌍 뒤의 쉼표는 있어도 괜찮아요.
- 마지막 줄은 없는 키 `warning`을 `get`으로 꺼내서 기본 문장을 보여 줘요.

더 해 보기: `fortune`에 오늘 날짜를 담은 새 키를 하나 더하고, `for key, value in fortune.items():`로 전체를 출력해 보세요. 키 이름에 일부러 오타를 내서 `KeyError`도 한 번 만나 보면 좋아요.

### 리스트와 딕셔너리, 언제 무엇을

| | 리스트 `[ ]` | 딕셔너리 `{ }` |
|---|---|---|
| 담는 것 | 같은 종류의 값을 **순서대로** | 한 대상의 여러 성질을 **이름으로** |
| 예 | 열두 별자리, 행운의 색 목록 | 운세 한 장(별자리 · 메시지 · 숫자) |
| 찾는 법 | 번호 `[0]` | 키 `["sign"]` |

같은 모양의 대상이 여러 개면 둘을 합쳐 **딕셔너리의 리스트**로 만들어요. 고민될 때는 "번호로 찾을까, 이름으로 찾을까?"를 물어보세요.

## 9. 퀴즈

```python
card = {"sign": "양자리", "number": 3}
print(card.get("color", "없음"))
```

결과는 무엇일까요?

1. `KeyError`
2. `None`
3. `없음`

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**3번**이에요. `color` 키가 없지만 `get`은 에러를 내지 않고, 두 번째로 준 기본값 `없음`을 돌려줘요.

```
없음
```

기본값을 주지 않았다면 `None`이 나왔을 거예요. 대괄호 `card["color"]`로 꺼냈다면 `KeyError`였고요.

</details>

## 10. 오늘의 미션

1. 내 별자리로 **운세 카드 딕셔너리** 만들기: `sign` · `message` · `lucky_color` · `lucky_number` 네 키
2. 오늘 날짜를 담은 **`date` 키를 더하고**, **`items()`로 카드 전체**를 키와 값으로 출력하기
3. **`get`으로 없는 키**를 꺼내 기본값이 나오게 하기 + 영상 댓글에 **`Day 9 완료`**와 내 운세 메시지 한 줄 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
card = {"sign": "사자자리", "message": "웃는 얼굴이 행운을 불러요",
        "lucky_color": "노랑", "lucky_number": 1}
card["date"] = "2027-01-09"
for key, value in card.items():
    print(f"{key}: {value}")
print(card.get("mood", "기분 정보 없음"))
```

```
sign: 사자자리
message: 웃는 얼굴이 행운을 불러요
lucky_color: 노랑
lucky_number: 1
date: 2027-01-09
기분 정보 없음
```

별자리와 메시지는 여러분 것이면 돼요. `date`가 맨 끝에 나오고, 마지막 줄에 기본값이 나오면 성공이에요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `KeyError: 'lucky'` | 딕셔너리에 없는 키를 대괄호로 꺼냈어요 ([`oops.py`](oops.py)) | 키 철자(대소문자·밑줄) 확인. 없을 수도 있는 키는 `get(키, 기본값)` |
| 딕셔너리 줄에서 `SyntaxError` | 여는 중괄호 `{`를 닫지 않았거나, 쌍 사이 쉼표·키 뒤 콜론을 빠뜨렸어요 | `{"sign": "물병자리", "number": 7}`처럼 `키: 값`을 쉼표로 잇고 `}`로 닫기 |
| `None`이 찍혀요 | `get`으로 없는 키를 꺼냈어요 | 기본값을 두 번째로 주기 `get("lucky", "없음")` |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day09/fortune.py`가 있는지 확인 |

## 파일

- [`fortune.py`](fortune.py): 오늘의 따라 하기 코드(영상과 같음)
- [`card.py`](card.py): 딕셔너리 만들고 키로 꺼내기
- [`change.py`](change.py): 바꾸기 · 더하기 · `len` · `in`
- [`oops.py`](oops.py): 일부러 `KeyError`를 내는 예(실행하면 에러가 나는 게 정상)
- [`get.py`](get.py): `get`과 기본값
- [`loop.py`](loop.py): `for`와 `items()`로 돌기
- [`cards.py`](cards.py) · [`nested.py`](nested.py): 딕셔너리의 리스트, 딕셔너리 안의 리스트
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록

## 내일 · Day 10

튜플과 집합, 지저분한 입력을 다듬는 문자열 도구, 리스트를 한 줄로 만드는 컴프리헨션을 배워요. 첫 열흘을 되짚는 중간 점검도 해요.
