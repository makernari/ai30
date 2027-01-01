# Day 17 · JSON: AI API가 쓰는 공용어

**2부 데이터와 협업** 둘째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 어제는 파일에 글자 줄을 쓰고 읽었어요. 오늘은 딕셔너리와 리스트를 **그 모양 그대로** 저장하고 꺼내 쓰는 공용 글자, **JSON**을 배워요. 오늘 만들 것은 **실행할 때마다 운세 기록이 하나씩 쌓이는** `history.py`예요. 마지막에 완성할 AI 오늘의 운세에서 AI가 JSON으로 보낸 답을 **풀고**, 날마다 JSON 파일에 **쌓는** 두 부품이에요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day17
```

## 2. JSON 생김새

JSON(제이슨)은 **데이터를 글자로 적는 약속**이에요. Day 9에 딕셔너리의 리스트가 AI 응답과 같은 모양이고, 그 글자 모양을 JSON이라고 부른다고 했죠. 오늘이 그 약속의 날이에요.

| 쓰는 모양 | 뜻 |
|---|---|
| `{ "이름": 값 }` | 중괄호 · 딕셔너리처럼 이름과 값 |
| `[ 값, 값 ]` | 대괄호 · 리스트처럼 순서 있는 값 |
| `"큰따옴표"` | 글자 값과 이름은 **반드시 큰따옴표**. 작은따옴표는 안 돼요 |
| `7` · `true` · `false` · `null` | 숫자 · 참거짓 · 없음은 따옴표 없이 |

AI API의 질문과 답, 앱 설정 파일, 날씨 정보도 대부분 JSON이에요.

## 3. 딕셔너리 → JSON 글자 — dumps.py

```python
import json

card = {"sign": "물병자리", "lucky_number": 7, "ok": True, "warning": None}
print(json.dumps(card))
print(json.dumps(card, ensure_ascii=False))
print(json.dumps(card, ensure_ascii=False, indent=2))
```

```
python day17/dumps.py
```

```
{"sign": "\ubb3c\ubcd1\uc790\ub9ac", "lucky_number": 7, "ok": true, "warning": null}
{"sign": "물병자리", "lucky_number": 7, "ok": true, "warning": null}
{
  "sign": "물병자리",
  "lucky_number": 7,
  "ok": true,
  "warning": null
}
```

- `import json`: 파이썬에 들어 있는 JSON 도구를 불러와요(설치 필요 없음).
- 첫 줄의 `\ubb3c…`는 한글을 영어 기호로만 적은 **유니코드 이스케이프**예요. 망가진 건 아니지만 사람이 읽을 수 없어요.
- `True`는 `true`로, `None`은 `null`로 바뀌어요. JSON에서는 그렇게 쓰기로 약속했어요.

| 쓴 것 | 뜻 |
|---|---|
| `ensure_ascii=False` | 영어 기호로만 적으라는 설정을 꺼요. **한글이 그대로** 보여요 |
| `indent=2` | 키마다 줄을 바꾸고 두 칸씩 들여 써요. 사람이 열어 볼 파일에 좋아요 |

컴퓨터끼리 주고받을 땐 한 줄이면 충분하고, 사람이 볼 파일에는 `indent`를 넣어요.

## 4. JSON 글자 → 딕셔너리 — loads.py

```python
import json

text = '{"sign": "물병자리", "lucky_number": 7}'
data = json.loads(text)
print(type(text), type(data))
print(data["lucky_number"] + 1)
```

```
python day17/loads.py
```

```
<class 'str'> <class 'dict'>
8
```

`text`는 작은따옴표로 감싼 **문자열**이고, 그 안에 큰따옴표로 쓴 JSON이 들어 있어요. `json.loads()`에 넣으면 **딕셔너리**로 돌아와요. 겉모습은 비슷해도 `text`는 엽서에 그려진 카드, `data`는 손에 쥔 진짜 카드예요. 그래서 `data["lucky_number"]`처럼 키로 꺼내 계산할 수 있어요. AI가 보낸 답도 먼저 `loads`로 풀어야 써먹을 수 있어요.

## 5. 일부러 틀려 보기 — oops.py

바깥을 큰따옴표, 안쪽을 작은따옴표로 쓴 글자를 `loads`에 넣어요. 파이썬 딕셔너리라면 괜찮은 모양이지만, JSON으로는 틀렸어요. 실행하면 에러가 나는 게 정상이에요.

```python
import json

text = "{'sign': '물병자리'}"
json.loads(text)
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day17/oops.py", line 4, in <module>
    json.loads(text)
    ~~~~~~~~~~^^^^^^
  (… json 도구 안쪽 줄 세 칸은 실행 기록 run_log.txt에 그대로 있어요 …)
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

맨 아랫줄부터 읽어요. **키 이름을 큰따옴표로 감싸야 한다**는 뜻이에요. `line 1 column 2`는 첫 줄 두 번째 글자, 바로 그 작은따옴표 자리예요. 위쪽 `json/__init__.py`·`decoder.py` 줄들은 JSON 도구 안쪽 이야기라 넘어가도 돼요.

## 6. 파일로 저장 — save.py

```python
import json
from pathlib import Path

cards = [
    {"sign": "양자리", "message": "새 출발에 좋은 날", "lucky_color": "빨강", "lucky_number": 3},
    {"sign": "물병자리", "message": "작은 도전이 큰 기쁨이 돼요", "lucky_color": "파랑", "lucky_number": 7},
]
path = Path(__file__).parent / "fortunes.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(cards, f, ensure_ascii=False, indent=2)
print("저장:", path.name)
```

```
python day17/save.py
```

```
저장: fortunes.json
```

- 경로는 어제처럼 **이 파일이 있는 폴더** 기준(`Path(__file__).parent`)이에요.
- `s`가 빠진 `json.dump(값, f, ...)`는 JSON 글자로 바꿔 **파일에 바로** 써 줘요.
- `encoding="utf-8"`은 어제처럼 **늘 적어요**. 운영 체제나 Python 버전이 달라도 같은 결과를 보려는 약속이에요. Python 3.15부터는 기본이 UTF-8이지만, 3.14 이하의 Windows에서는 빼면 한글이 깨져요(Day 16 README의 버전 표 참고).

편집기에서 `day17/fortunes.json`을 열면 이렇게 보여요.

```json
[
  {
    "sign": "양자리",
    "message": "새 출발에 좋은 날",
    "lucky_color": "빨강",
    "lucky_number": 3
  },
  {
    "sign": "물병자리",
    "message": "작은 도전이 큰 기쁨이 돼요",
    "lucky_color": "파랑",
    "lucky_number": 7
  }
]
```

리스트 안의 딕셔너리 두 개가 그대로 글자가 됐어요. 이름과 글자 값은 큰따옴표, 숫자 3과 7은 따옴표 없이 적혀 있어요. 직접 고쳐도 되지만, **쉼표 하나, 따옴표 하나만 틀려도** 5번처럼 디코드 에러가 나니 조심해요.

## 7. 파일에서 다시 읽기 — load.py

```python
import json
from pathlib import Path

path = Path(__file__).parent / "fortunes.json"
with open(path, encoding="utf-8") as f:
    cards = json.load(f)
print(type(cards), len(cards))
for card in cards:
    print(f"{card['sign']}: {card['message']} ({card['lucky_number']})")
```

```
python day17/load.py
```

```
<class 'list'> 2
양자리: 새 출발에 좋은 날 (3)
물병자리: 작은 도전이 큰 기쁨이 돼요 (7)
```

`s`가 없는 `json.load(f)`는 파일 안의 JSON 글자를 읽어 파이썬 값으로 돌려줘요. 저장한 카드 두 장이 **리스트 그대로** 돌아왔어요. 프로그램을 껐다 켜도 데이터가 남아 있는 거예요.

## 8. 헷갈리는 이름 네 개

이름 끝의 **`s`는 string(글자)**이라는 뜻이에요.

| 함수 | 하는 일 | 기억하기 |
|---|---|---|
| `json.dumps(값)` | 파이썬 값 → JSON **글자** | s 있음 · 글자 |
| `json.loads(글자)` | JSON **글자** → 파이썬 값 | s 있음 · 글자 |
| `json.dump(값, f)` | 파이썬 값 → **파일** | 쏟아 넣기 |
| `json.load(f)` | **파일** → 파이썬 값 | 실어 오기 |

AI와 글자로 주고받을 땐 `s`가 붙은 쪽, 내 컴퓨터 파일을 다룰 땐 `s`가 없는 쪽이에요.

## 9. 따라 하기 — history.py

`day17` 폴더에 `history.py`를 만들고 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
import json
from datetime import date
from pathlib import Path

path = Path(__file__).parent / "history.json"
if path.exists():
    with open(path, encoding="utf-8") as f:
        history = json.load(f)
else:
    history = []

sign = input("별자리: ")
history.append({"date": str(date.today()), "sign": sign, "lucky_number": len(sign) + 3})
with open(path, "w", encoding="utf-8") as f:
    json.dump(history, f, ensure_ascii=False, indent=2)
print(f"기록 {len(history)}개, 마지막: {history[-1]}")
```

| 단계 | 줄 | 하는 일 |
|---|---|---|
| ① 읽기 | `if path.exists():` … `else: history = []` | 기록 파일이 **있으면** `json.load`로 읽고, **없으면** 빈 리스트로 시작(처음 실행할 땐 파일이 없어요) |
| ② 붙이기 | `history.append({...})` | 오늘 날짜 · 별자리 · 행운의 숫자를 담은 딕셔너리 하나. 행운의 숫자는 **별자리 글자 수 + 3**인 가짜 값이에요 |
| ③ 다시 저장 | `json.dump(history, f, ...)` | 리스트 **전체를 통째로** 다시 써요(`"w"`) |

**두 번** 실행해요. 처음엔 `물병자리`, 두 번째는 `양자리`를 넣어요.

```
python day17/history.py
```

```
별자리: 물병자리
기록 1개, 마지막: {'date': '2026-12-25', 'sign': '물병자리', 'lucky_number': 7}
```

```
별자리: 양자리
기록 2개, 마지막: {'date': '2026-12-25', 'sign': '양자리', 'lucky_number': 6}
```

물병자리는 네 글자라 4 + 3 = 7, 양자리는 3 + 3 = 6이에요. 날짜는 실행한 날이라 여러분 화면에는 **오늘 날짜**가 나와요. 터미널 출력은 파이썬 딕셔너리라 **작은따옴표**, `day17/history.json` 안은 JSON이라 **큰따옴표**예요. 통째로 읽고, 하나 붙여, 다시 쓰니까 JSON 모양이 깨지지 않아요.

해 볼 것 세 가지:

1. **세 번 이상** 실행해 기록 개수가 하나씩 느는지 확인하기
2. `day17/history.json`을 편집기로 열어 **한글이 그대로** 보이는지 확인하기
3. `ensure_ascii=False`를 지우고 한 번 더 실행한 뒤 `history.json`이 어떻게 바뀌는지 비교하기. 확인했으면 **다시 넣어 두기**

## 10. 퀴즈

아래 코드의 결과는 무엇일까요? ([`quiz.py`](quiz.py))

```python
import json

print(json.dumps([True, None]))
```

1. `[True, None]`
2. `[true, null]`
3. `["True", "None"]`

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. JSON에서는 참을 소문자 `true`로, 값이 없음을 `null`로 써요.

```
[true, null]
```

이 글자를 `json.loads()`로 다시 읽으면 `[True, None]`으로 돌아와요.

</details>

## 11. 오늘의 미션

1. 내 **별명 · 별자리 · 행운의 색 · 행운의 숫자**를 담은 딕셔너리를 만들고, **`dumps(..., ensure_ascii=False)`**로 한글이 보이는 JSON 글자로 출력하기
2. 그 글자를 **`loads`로 되돌려**, 원래 딕셔너리와 **`==`로 비교**해 `True`가 나오는지 확인하기
3. `history.py`에 **행운의 색(`lucky_color`) 키**를 하나 더해 기록하기. 영상 댓글에 **`Day 17 완료`** 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py) (미션 1·2)

```python
import json

card = {"nickname": "코비", "sign": "물병자리", "lucky_color": "파랑", "lucky_number": 7}
text = json.dumps(card, ensure_ascii=False)
print(text)
back = json.loads(text)
print(back == card, back["nickname"])
```

```
python day17/mission_example.py
```

```
{"nickname": "코비", "sign": "물병자리", "lucky_color": "파랑", "lucky_number": 7}
True 코비
```

별명과 값은 여러분 것이면 돼요. 한글이 그대로 보이고 `True`가 나오면 성공이에요.
미션 3은 `history.append({...})` 안에 `"lucky_color": "파랑"`처럼 키 하나를 더하면 돼요. 그 전에 쌓인 기록에는 색이 없지만, 새로 붙는 기록부터 색이 들어가요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes` | JSON 글자에 작은따옴표를 썼어요([`oops.py`](oops.py)) | 이름과 글자 값은 모두 **큰따옴표** |
| `JSONDecodeError: Expecting ',' delimiter` · `Expecting value` | `history.json`을 직접 고치다 쉼표나 따옴표가 빠졌어요, 또는 파일이 비어 있어요 | 줄·칸 번호(`line … column …`) 자리를 고치거나, 파일을 지우고 다시 실행 |
| 한글이 `\ubb3c…`처럼 보여요 | `ensure_ascii=False`를 빼먹었어요 | `dumps`·`dump`에 `ensure_ascii=False` |
| `TypeError: the JSON object must be str, bytes or bytearray, not TextIOWrapper` | 파일을 `loads`에 넣었어요 | 파일은 `s` 없는 `json.load(f)` |
| `TypeError: dump() missing 1 required positional argument: 'fp'` | 글자로 바꾸려는데 `dump`를 썼어요 | 글자는 `json.dumps(값)`, 파일은 `json.dump(값, f)` |
| `TypeError: string indices must be integers, not 'str'` | `loads`로 풀기 전의 글자에서 키로 꺼내려 했어요 | 먼저 `data = json.loads(text)` |
| `FileNotFoundError` (`load.py`) | 아직 `fortunes.json`을 만들지 않았어요 | `save.py`를 먼저 실행, 또는 `path.exists()`로 먼저 확인 |
| 기록이 계속 1개예요 | 읽지 않고 빈 리스트부터 시작했어요 | `if path.exists():`로 먼저 `json.load` |

## 파일

- [`history.py`](history.py): 오늘의 따라 하기 코드(영상과 같음)
- [`dumps.py`](dumps.py): `json.dumps()` · `ensure_ascii=False` · `indent=2`
- [`loads.py`](loads.py): `json.loads()`, `str` → `dict`
- [`oops.py`](oops.py): 작은따옴표 JSON을 읽다 나는 에러(실행하면 에러가 나는 게 정상)
- [`save.py`](save.py): `json.dump()`로 `fortunes.json`에 저장
- [`load.py`](load.py): `json.load()`로 `fortunes.json` 읽기
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day17_slides.pdf`](day17_slides.pdf): 영상 슬라이드 19장(PDF)

실행하면 `day17` 폴더에 `fortunes.json` · `history.json`이 생겨요. 이 저장소에는 올리지 않았어요(여러분 컴퓨터에서 만들어지는 파일이에요).

## 내일 · Day 18

**CSV**를 배워요. 운세 기록 CSV를 한 줄씩 검증하고, 잘못된 행은 따로 모은 뒤 JSON으로 바꿔요.
