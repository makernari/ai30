# Day 18 · CSV를 검증하고 JSON으로 바꾸기

**2부 데이터와 협업** 셋째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 기록이 늘 JSON으로만 오지는 않아요. 오늘은 엑셀 같은 표를 글자로 저장한 **CSV** 파일을 쓰고 읽은 다음, **한 줄씩 검사**해서 좋은 줄은 JSON으로, 잘못된 줄은 이유와 함께 따로 모아요. 오늘 만들 것은 **운세 기록 CSV를 검증해서 JSON으로 바꾸는 프로그램** `convert.py`예요. 마지막에 완성할 AI 오늘의 운세에서 **검증 · 저장** 칸을 맡을 부품이에요.

Pydantic은 [Day 12](../day12/)에 `pip`로 이미 설치했어요. 오늘은 따로 설치할 것이 없어요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day18
```

## 2. CSV란?

CSV(Comma-Separated Values)는 **쉼표로 나눈 값**이에요. 표를 글자로 적는 가장 단순한 방법이에요.

| 표(엑셀로 열면) | 글자(편집기로 열면) |
|---|---|
| 표의 한 행 | 파일의 한 줄 |
| 칸과 칸 사이 | 쉼표 `,` |
| 맨 위 열 이름 | 첫 줄 = **헤더** |

은행 앱에서 가계부를 내보낼 때, 출석부를 내려받을 때 자주 만나는 파일이에요.

## 3. CSV 만들기 — make_csv.py

```python
import csv
from pathlib import Path

rows = [
    ["date", "nickname", "sign", "lucky_number"],
    ["2026-12-21", "코비", "물병자리", "7"],
    ["2026-12-22", "모모", "사자자리", "1"],
    ["2026-12-23", "보리", "", "5"],
    ["2026-12-24", "코비", "물병자리", "칠"],
    ["2026-12-25", "하루", "양자리", "3"],
]
path = Path(__file__).parent / "history.csv"
with open(path, "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(rows)
print("만들었어요:", path.name, len(rows) - 1, "행")
```

```
python day18/make_csv.py
```

```
만들었어요: history.csv 5 행
```

| 쓴 것 | 뜻 |
|---|---|
| `rows` | 리스트의 리스트. 첫 리스트가 헤더, 나머지 다섯 개가 기록 |
| `newline=""` | CSV 파일을 열 때는 **꼭** 넣어요. 빼면 Windows에서 줄 끝에 `\r`이 하나 더 붙어 줄 사이에 빈 줄이 껴 보여요 |
| `csv.writer(f)` | 쉼표를 찍어 주는 일꾼 |
| `.writerows(rows)` | 모든 줄을 한 번에 써요 |

만든 `day18/history.csv`를 VS Code에서 열어 보세요. 문제를 **일부러 두 개** 숨겨 뒀어요.

```
date,nickname,sign,lucky_number
2026-12-21,코비,물병자리,7
2026-12-22,모모,사자자리,1
2026-12-23,보리,,5
2026-12-24,코비,물병자리,칠
2026-12-25,하루,양자리,3
```

- **4번째 줄** `보리,,5`: 쉼표 두 개가 붙어 있어요. 별자리 칸이 비어 있어요.
- **5번째 줄** `칠`: 숫자 자리에 한글이 들어 있어요.

## 4. CSV 읽기 — read.py

```python
import csv
from pathlib import Path

path = Path(__file__).parent / "history.csv"
with open(path, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row)
```

```
{'date': '2026-12-21', 'nickname': '코비', 'sign': '물병자리', 'lucky_number': '7'}
{'date': '2026-12-22', 'nickname': '모모', 'sign': '사자자리', 'lucky_number': '1'}
{'date': '2026-12-23', 'nickname': '보리', 'sign': '', 'lucky_number': '5'}
{'date': '2026-12-24', 'nickname': '코비', 'sign': '물병자리', 'lucky_number': '칠'}
{'date': '2026-12-25', 'nickname': '하루', 'sign': '양자리', 'lucky_number': '3'}
```

- `csv.DictReader`는 **헤더를 키**로 삼아 한 줄을 **딕셔너리 하나**로 바꿔 줘요. [Day 9](../day09/) 딕셔너리처럼 `row["sign"]`으로 꺼내요.
- 출력을 잘 보세요. `'7'`에도 따옴표가 붙어 있어요. **CSV에서 읽은 값은 모두 글자**예요. 빈칸은 빈 문자열 `''`, 한글 `'칠'`도 그냥 글자예요. 그래서 검사가 필요해요.

## 5. 검증하고 나누기 — convert.py

[`convert.py`](convert.py) 전체예요. 위에서부터 세 부분으로 나눠 볼게요.

```python
import csv
import json
from pathlib import Path
from pydantic import BaseModel, Field, ValidationError

class Record(BaseModel):
    date: str
    nickname: str
    sign: str = Field(min_length=1)
    lucky_number: int

here = Path(__file__).parent
good, bad = [], []
with open(here / "history.csv", encoding="utf-8", newline="") as f:
    for line_no, row in enumerate(csv.DictReader(f), start=2):
        try:
            good.append(Record.model_validate(row).model_dump())
        except ValidationError as e:
            bad.append({"line": line_no, **row, "error": e.errors()[0]["msg"]})

with open(here / "history.json", "w", encoding="utf-8") as f:
    json.dump(good, f, ensure_ascii=False, indent=2)
with open(here / "bad_rows.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["line", "date", "nickname", "sign", "lucky_number", "error"])
    writer.writeheader()
    writer.writerows(bad)
print(f"좋은 행 {len(good)}개 → history.json")
print(f"잘못된 행 {len(bad)}개 → bad_rows.csv")
for b in bad:
    print(f"  {b['line']}번째 줄: {b['error']}")
```

**① 검수 규칙 — Record 모델** ([Day 15](../day15/) Pydantic)

| 칸 | 규칙 |
|---|---|
| `date: str` · `nickname: str` | 글자 |
| `sign: str = Field(min_length=1)` | 최소 한 글자 = **빈칸 금지** |
| `lucky_number: int` | `'7'` 같은 숫자 글자는 진짜 숫자 `7`로 바꿔 주고, `'칠'`처럼 못 바꾸면 에러 |

규칙은 모델에 한 번만 적고, 줄마다 이 검수대를 통과시켜요.

**② 핵심 반복 — try → good · except → bad**

| 줄 | 하는 일 |
|---|---|
| `good, bad = [], []` | 좋은 줄, 잘못된 줄을 모을 빈 리스트 두 개 |
| `enumerate(…, start=2)` | 줄 번호를 함께 받아요. 1번 줄은 헤더라서 **첫 기록은 파일의 2번째 줄**이에요 |
| `try:` `Record.model_validate(row).model_dump()` | 검사하고, 통과하면 딕셔너리로 바꿔 `good`에 `append`([Day 8](../day08/)) |
| `except ValidationError as e:` | 걸리면 [Day 13](../day13/)처럼 멈추지 않고, 줄 번호 · 원래 값(`**row`) · 에러 이유를 묶어 `bad`에 `append` |

`e.errors()[0]["msg"]`는 Pydantic 에러 목록의 첫 항목에서 사람이 읽는 설명(`msg`)만 꺼낸 거예요.

**③ 두 파일로 저장**

- `good` → `json.dump(…, ensure_ascii=False, indent=2)`로 `history.json`([Day 17](../day17/)). 한글 그대로, 들여쓰기 2칸.
- `bad` → `csv.DictWriter`로 `bad_rows.csv`. `fieldnames`에 열 순서를 적고, `writeheader()`로 헤더, `writerows(bad)`로 잘못된 줄을 모두 써요. 원래 표와 같은 모양이라 사람이 엑셀로 열어 고치기 쉬워요.

## 6. 실행해 보기

```
python day18/convert.py
```

```
좋은 행 3개 → history.json
잘못된 행 2개 → bad_rows.csv
  4번째 줄: String should have at least 1 character
  5번째 줄: Input should be a valid integer, unable to parse string as an integer
```

3 + 2 = 5, **한 줄도 사라지지 않았어요**. 걸린 줄 번호는 일부러 숨긴 4번째 · 5번째 줄 그대로예요(`start=2` 덕분).

**일부러 틀려 보기 — 에러 메시지 읽기**

| 메시지 | 뜻 | 걸린 규칙 |
|---|---|---|
| `String should have at least 1 character` | 글자가 적어도 한 글자는 있어야 해요 | `Field(min_length=1)` · 별자리 빈칸 |
| `Input should be a valid integer, unable to parse string as an integer` | 올바른 정수여야 하는데 이 글자를 정수로 바꿀 수 없어요 | `int` · 한글 `칠` |

영어라도 겁먹지 말고, **어느 칸의 무슨 규칙**인지만 찾으면 돼요.

**빨간 바구니 — bad_rows.csv**

```
line,date,nickname,sign,lucky_number,error
4,2026-12-23,보리,,5,String should have at least 1 character
5,2026-12-24,코비,물병자리,칠,"Input should be a valid integer, unable to parse string as an integer"
```

5번째 줄 이유에는 쉼표가 들어 있어서 csv 모듈이 큰따옴표로 감쌌어요. 잘못된 줄을 버리지 않고 모으는 이유는 두 가지예요. ① 사람이 보고 고쳐서 다시 넣을 수 있고 ② 몇 개가 빠졌는지 알 수 있어요. 조용히 버리면 기록이 사라진 줄도 몰라요.

**상자 — history.json**

```json
[
  {
    "date": "2026-12-21",
    "nickname": "코비",
    "sign": "물병자리",
    "lucky_number": 7
  },
  {
    "date": "2026-12-22",
    "nickname": "모모",
    "sign": "사자자리",
    "lucky_number": 1
  },
  {
    "date": "2026-12-25",
    "nickname": "하루",
    "sign": "양자리",
    "lucky_number": 3
  }
]
```

`read.py`에서는 `'7'`(글자)이었던 `lucky_number`가 여기서는 따옴표 없는 `7`(숫자)이 됐어요. 검증은 걸러 내기만이 아니라, **값을 제자리 모양으로 다듬는 일**이기도 해요.

## 7. 한 파일에 모인 부품

| 날 | 부품 | convert.py에서 맡은 일 |
|---|---|---|
| [Day 8](../day08/) | `append` | 좋은 줄 · 잘못된 줄 모으기 |
| [Day 13](../day13/) | `try` / `except` | 한 줄이 걸려도 멈추지 않기 |
| [Day 15](../day15/) | Pydantic | 검수 규칙 |
| [Day 17](../day17/) | `json.dump` | 상자에 담기 |

마지막에 만들 AI 오늘의 운세도 AI가 가끔 빈칸을 주거나 숫자 자리에 글자를 줘요. 걸린 응답은 따로 모아 두고 좋은 것만 쌓는 지금 방식을 그대로 써요.

## 8. 따라 하기

1. `make_csv.py` → `read.py` → `convert.py` 세 파일을 차례로 입력하고 실행해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.
2. `convert.py` 결과가 **좋은 행 3개, 잘못된 행 2개**로 나오면 성공이에요. `bad_rows.csv`도 열어 이유를 직접 읽어 봐요.
3. `history.csv`를 열어 5번째 줄의 `칠`을 `7`로 고치고 저장한 뒤, `convert.py`를 다시 실행해 **좋은 행이 하나 늘어나는지** 확인해요.

> `make_csv.py`를 다시 실행하면 `history.csv`가 처음 모습으로 돌아가요(쓰기 모드 `"w"`).

## 9. 퀴즈

아래 코드의 결과는 무엇일까요? ([`quiz.py`](quiz.py))

```python
import csv
import io

row = next(csv.DictReader(io.StringIO("sign,lucky_number\n양자리,3\n")))
print(type(row["lucky_number"]))
```

1. `<class 'int'>`
2. `<class 'str'>`
3. `<class 'float'>`

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. `3`이 숫자처럼 보여도 **CSV에서 읽은 값은 모두 글자**예요.

```
<class 'str'>
```

`io.StringIO`는 글자를 파일처럼 읽게 해 주는 도구예요. 파일을 만들지 않고 CSV 한 줄을 바로 시험할 때 써요.

</details>

## 10. 오늘의 미션

1. `history.csv`에 **내 기록 한 줄**을 더하고, `convert.py`를 다시 실행해 좋은 행이 늘었는지 확인하기
2. `DictReader`로 읽어서 **기록이 몇 행인지, 별자리가 몇 종류인지** 세기. 빈칸은 빼고, [Day 10](../day10/)의 집합(`set`)을 써요
3. `Record` 모델에 **규칙 하나 더**(예: `nickname` 빈칸 금지) 넣고 일부러 틀린 줄이 걸리는지 보기. 영상 댓글에 **`Day 18 완료`** 남기기

<details>
<summary>정답 예시 — 미션 2 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
import csv
from pathlib import Path

here = Path(__file__).parent
with open(here / "history.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
signs = [row["sign"] for row in rows if row["sign"]]
print("기록", len(rows), "행, 별자리 종류", len(set(signs)))
```

```
기록 5 행, 별자리 종류 3
```

`make_csv.py`가 만든 처음 `history.csv` 기준이에요. 미션 1에서 기록을 더했다면 숫자가 달라져요. 미션 3은 `nickname: str = Field(min_length=1)`처럼 한 줄을 바꾸고, `history.csv`에 닉네임이 빈 줄을 넣어 보면 돼요.

</details>

## 막히면

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `FileNotFoundError: … history.csv` | `make_csv.py`를 아직 실행하지 않았어요 | `python day18/make_csv.py`부터 |
| `ModuleNotFoundError: No module named 'pydantic'` | `(.venv)`가 꺼진 터미널이거나 Pydantic을 설치하지 않았어요 | 새 터미널에서 `(.venv)` 확인, 그래도 안 되면 [Day 12](../day12/)처럼 `pip install pydantic` |
| 엑셀에서 줄 사이에 빈 줄이 껴요(Windows) | 파일을 열 때 `newline=""`을 빼먹었어요 | 쓰기·읽기 모두 `open(..., newline="")` |
| 줄 번호가 하나씩 작게 나와요(3번째 · 4번째) | `enumerate`에 `start=2`를 안 넣었거나 `start=1`로 썼어요 | 헤더가 1번 줄이니 `start=2` |
| `KeyError: 'sign'` | CSV 헤더 철자가 코드와 달라요(빈칸이 섞였거나 대소문자) | `history.csv` 첫 줄을 `date,nickname,sign,lucky_number`로 |
| `ValueError: dict contains fields not in fieldnames` | `bad`에 넣은 키가 `fieldnames` 목록에 없어요 | `fieldnames`에 `"line"` · `"error"`까지 여섯 개 모두 적기 |
| history.json에 한글이 `\ucf54\ube44`처럼 보여요 | `ensure_ascii=False`를 빼먹었어요 | `json.dump(good, f, ensure_ascii=False, indent=2)` |

## 파일

- [`convert.py`](convert.py): 오늘의 실습 — CSV를 검증해 좋은 행은 `history.json`, 잘못된 행은 `bad_rows.csv`로
- [`make_csv.py`](make_csv.py): `csv.writer`로 `history.csv` 만들기(문제 두 줄 포함)
- [`read.py`](read.py): `csv.DictReader`로 한 줄씩 딕셔너리로 읽기
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시(미션 2)
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록(결과 파일 두 개의 내용 포함)
- [`day18_slides.pdf`](day18_slides.pdf): 영상 슬라이드 20장(PDF)

실행하면 `day18` 폴더에 `history.csv` · `history.json` · `bad_rows.csv`가 생겨요. 이 저장소에는 올리지 않았어요(여러분 컴퓨터에서 만들어지는 파일이에요).

## 내일 · Day 19

**환경 변수와 `.env`**로 API 키를 숨기는 법을 배워요. Gemini 무료 키를 받아 `.env`에서 읽어 와요. 화면에는 가짜 키만 보여 드려요.
