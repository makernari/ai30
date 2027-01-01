# Day 16 · 파일 경로와 읽고 쓰기

오늘부터 **2부 데이터와 협업**(Day 16~22)이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 지금까지 만든 프로그램은 끝나는 순간 모든 값을 잊어버렸어요. 오늘 만들 것은 **실행할 때마다 오늘 운세가 한 줄씩 쌓이는 기록장** `save.py`예요. 마지막에 완성할 AI 오늘의 운세에서 받은 운세를 잊지 않고 남기는 **저장** 칸의 첫 부품이에요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day16
```

## 2. 경로 두 가지 — where.py

경로는 **파일의 주소**예요. 주소를 말하는 방법은 두 가지예요.

| 경로 | 뜻 | 예 |
|---|---|---|
| 절대 경로 | 맨 꼭대기(`/`)부터 빠짐없이 적은 전체 주소 | `/.../Documents/AI-Dev-30/day16/today.txt` |
| 상대 경로 | **지금 서 있는 곳(터미널 위치, 작업 폴더)**부터 적은 짧은 주소 | `day16/today.txt` |

[`where.py`](where.py)로 직접 확인해요. `pathlib`의 `Path`는 경로를 다루는 표준 도구예요.

```python
from pathlib import Path

print("지금 터미널 위치(작업 폴더):")
print(Path.cwd())
print("이 파일이 있는 폴더:")
print(Path(__file__).parent)
print("상대 경로 day16/today.txt의 절대 경로:")
print(Path("day16/today.txt").resolve())
```

```
python day16/where.py
```

```
지금 터미널 위치(작업 폴더):
.../AI-Dev-30
이 파일이 있는 폴더:
.../AI-Dev-30/day16
상대 경로 day16/today.txt의 절대 경로:
.../AI-Dev-30/day16/today.txt
```

`...` 부분은 줄여 적었어요. 실제로는 맨 꼭대기 `/`부터 여러분 컴퓨터의 사용자 폴더까지 전체 경로가 나와요(Windows는 `C:\`부터).

| 쓴 것 | 뜻 |
|---|---|
| `Path.cwd()` | 지금 터미널 위치(작업 폴더) |
| `Path(__file__).parent` | 이 파이썬 파일이 들어 있는 폴더. `__file__`(던더 파일)은 지금 실행 중인 파일의 경로 |
| `.resolve()` | 상대 경로를 절대 경로로 풀어 줘요. 작업 폴더 뒤에 `day16/today.txt`가 이어 붙었죠? **상대 경로는 늘 작업 폴더에서 출발**해요 |

## 3. 파일에 쓰기 — write.py

```python
from pathlib import Path

path = Path("day16") / "today.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write("물병자리: 작은 도전이 큰 기쁨이 돼요\n")
print("저장했어요:", path)
```

```
python day16/write.py
```

```
저장했어요: day16/today.txt
```

- `Path("day16") / "today.txt"`: `Path`에서 **슬래시 `/`는 나누기가 아니라 경로를 이어 주는** 역할이에요.
- `with open(경로, "w", encoding="utf-8") as f:` 파일을 열고 `f`라는 이름을 붙여요. `"w"`는 쓰기 모드예요.
- 들여 쓴 줄에서 `f.write()`로 한 줄을 적어요. 끝의 `\n`은 줄바꿈이에요.
- 들여쓰기가 끝나면 `with`가 **파일을 저절로 닫아** 줘요.

탐색기에서 `day16/today.txt`를 열면 운세 한 줄이 그대로 들어 있어요.

**인코딩**은 글자를 컴퓨터가 저장하는 숫자로 바꾸는 약속이에요. 같은 약속으로 쓰고 읽어야 한글이 제대로 보여요. 그래서 오늘 모든 `open()`에 `encoding="utf-8"`을 적어요. 

| Python 버전 | `encoding`을 빼면 |
|---|---|
| 3.15 이상 (이 강의) | 모든 운영 체제에서 기본이 UTF-8이라 한글이 그대로 보여요 |
| 3.14 이하 | Windows는 기본 약속(한국어 Windows는 cp949)이 달라 한글이 깨질 수 있어요 |

근거: Python 공식 문서 `open()` "Changed in version 3.15: UTF-8 is now the default encoding"(PEP 686). 어떤 버전에서 실행해도 같은 결과를 보려면 **늘 적어 두세요**.

## 4. 파일 모드 세 가지

| 모드 | 뜻 | 비유 |
|---|---|---|
| `"r"` | 읽기 (기본값이라 생략 가능) | 공책 읽기 |
| `"w"` | 쓰기. 파일이 없으면 새로 만들고, **있으면 예전 내용을 모두 지우고** 처음부터 | 새 공책에 처음부터 |
| `"a"` | 추가. 마지막 줄 아래에 이어 써요. 예전 기록은 그대로 | 어제 쓴 다음 줄에 이어 쓰기 |

운세를 매일 쌓으려면 `"a"`예요. `"w"`로 쌓으면 매번 오늘 것만 남고 어제 기록이 사라져요.

## 5. 파일 읽기 — read.py

```python
from pathlib import Path

path = Path("day16") / "today.txt"
with open(path, encoding="utf-8") as f:
    text = f.read()
print(text)
print(path.exists(), path.suffix, path.name)
```

```
python day16/read.py
```

```
물병자리: 작은 도전이 큰 기쁨이 돼요

True .txt today.txt
```

- 모드를 생략했으니 읽기 모드(`"r"`)예요. `f.read()`는 파일 내용 전체를 글자 하나로 돌려줘요.
- 운세 아래 **빈 줄**은 파일 끝의 줄바꿈에 `print`의 줄바꿈이 더해져서 생겨요(정상).
- `path.exists()`는 파일이 정말 있는지(`True`), `path.suffix`는 확장자(`.txt`), `path.name`은 파일 이름(`today.txt`)이에요. 파일을 열기 전에 `exists()`로 먼저 물어보면 안전해요.

## 6. 일부러 틀려 보기 — cd day16 안에서 write.py

터미널에서 `day16` 폴더 **안으로 들어가서** `write.py`를 실행해 봐요. 에러가 나는 게 정상이에요.

```
cd day16
python write.py
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day16/write.py", line 4, in <module>
    with open(path, "w", encoding="utf-8") as f:
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'day16/today.txt'
```

맨 아랫줄부터 읽어요. `day16/today.txt`라는 파일이나 폴더가 없다는 뜻이에요. 아까는 됐는데 왜일까요? **상대 경로는 터미널 위치에서 출발**해요. 지금은 이미 `day16` 안에 서 있으니, 그 안에서 `day16` 폴더를 또 찾은 거예요. 확인했으면 다시 나와요.

```
cd ..
```

**해결**: 기준을 터미널 위치가 아니라 **이 파이썬 파일이 있는 폴더**로 잡아요.

| 기준 | 결과 |
|---|---|
| `Path("day16")` (상대 경로) | 터미널 위치에 따라 달라져요 |
| `Path(__file__).parent` | 이 파일이 있는 폴더. **어디서 실행해도 같아요** |

## 7. 따라 하기 — save.py

`day16` 폴더에 `save.py`를 만들고 입력해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
from pathlib import Path
from datetime import date

here = Path(__file__).parent
log = here / "fortune_log.txt"
sign = input("별자리: ")
with open(log, "a", encoding="utf-8") as f:
    f.write(f"{date.today()} {sign} 작은 행운이 찾아와요\n")

with open(log, encoding="utf-8") as f:
    lines = f.readlines()
print(f"기록 {len(lines)}줄")
for line in lines:
    print(line.strip())
```

| 줄 | 하는 일 |
|---|---|
| `here = Path(__file__).parent` | 이 파일이 있는 폴더를 기준으로 |
| `log = here / "fortune_log.txt"` | 그 안의 기록장 파일 |
| `open(log, "a", ...)` | **추가 모드**로 열어 오늘 날짜 · 별자리 · 운세를 한 줄 적기. `date.today()`가 오늘 날짜를 줘요 |
| `f.readlines()` | 다시 읽기 모드로 열어 줄마다 나눠 리스트로 |
| `len(lines)` · `line.strip()` | 몇 줄인지 세고, 줄마다 줄바꿈을 떼고 출력 |

**두 번** 실행해요. 처음엔 `물병자리`, 두 번째는 `양자리`를 넣어요.

```
python day16/save.py
```

```
별자리: 물병자리
기록 1줄
2026-12-25 물병자리 작은 행운이 찾아와요
```

```
별자리: 양자리
기록 2줄
2026-12-25 물병자리 작은 행운이 찾아와요
2026-12-25 양자리 작은 행운이 찾아와요
```

물병자리 줄은 그대로 있고 아래에 양자리가 붙었어요. 날짜는 실행한 날이라 여러분 화면에는 **오늘 날짜**가 나와요. 편집기에서 `day16/fortune_log.txt`를 열어도 두 줄이에요. 프로그램이 끝나도 기록이 남아요.

더 해 볼 것:

- `"a"`를 `"w"`로 바꿔 한 번 실행해 보기 → 기록이 1줄로 줄어요(쓰기 모드는 지워요). 확인했으면 **`"a"`로 되돌리기**
- `cd day16`으로 들어가서 `python save.py` 실행해 보기 → 이번엔 에러 없이 돼요. `Path(__file__).parent` 기준이라서예요. 끝나면 `cd ..`

## 8. 퀴즈

아래 코드의 결과는 무엇일까요? ([`quiz.py`](quiz.py))

```python
from pathlib import Path

print(Path("day16") / "logs" / "today.txt")
```

1. `day16/logs/today.txt`
2. `day16logstoday.txt`
3. 에러

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**1번**이에요. `Path`의 슬래시는 몇 번이든 이어서 경로를 만들어요.

```
day16/logs/today.txt
```

Windows에서는 같은 코드가 `day16\logs\today.txt`처럼 역슬래시로 이어진 경로를 보여 줘요. `Path`가 운영 체제에 맞춰 알아서 바꿔 줘요.

</details>

## 9. 오늘의 미션

1. **`Path(__file__).parent`**로 이 파일 옆에 `notes.txt` 경로 만들기
2. **쓰기 모드 `"w"`와 `encoding="utf-8"`**로 파일을 열고, `for` 반복으로 좋아하는 별자리 세 개를 한 줄에 하나씩 쓰기
3. 다시 읽기 모드로 열어 `f.read()`에 **`.splitlines()`**를 붙여 리스트로 출력하기. 영상 댓글에 **`Day 16 완료`** 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
from pathlib import Path

here = Path(__file__).parent
notes = here / "notes.txt"
with open(notes, "w", encoding="utf-8") as f:
    for sign in ["양자리", "게자리", "물병자리"]:
        f.write(f"{sign}\n")
with open(notes, encoding="utf-8") as f:
    print(f.read().splitlines())
```

```
python day16/mission_example.py
```

```
['양자리', '게자리', '물병자리']
```

별자리는 여러분 것이면 돼요. 세 개가 담긴 리스트가 나오면 성공이에요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `FileNotFoundError: [Errno 2] No such file or directory: 'day16/today.txt'` | `day16` 안에서 상대 경로 `day16/...`를 썼어요(6번) | `cd ..`로 `AI-Dev-30`에 돌아오거나, `Path(__file__).parent` 기준으로 |
| `FileNotFoundError` (읽기 · `read.py`) | 아직 파일을 만들지 않았어요 | `write.py`를 먼저 실행, 또는 `path.exists()`로 먼저 확인 |
| 기록이 계속 1줄이에요 | `"a"` 대신 `"w"`로 열었어요 | `open(log, "a", encoding="utf-8")` |
| 한글이 이상한 기호로 깨져요 | 쓰고 읽을 때 인코딩 약속이 달라요 | 모든 `open()`에 `encoding="utf-8"` |
| 출력에 빈 줄이 하나 더 생겨요 | 파일 끝 줄바꿈 + `print`의 줄바꿈(정상) | 줄마다 볼 때는 `line.strip()` |
| `NameError: name 'date' is not defined` | `date`를 가져오지 않았어요 | 맨 위에 `from datetime import date` |
| `No such file or directory` (`python day16/...` 실행할 때) | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day16/save.py`가 있는지 확인 |

## 파일

- [`save.py`](save.py): 오늘의 따라 하기 코드(영상과 같음)
- [`where.py`](where.py): `Path.cwd()` · `Path(__file__).parent` · `resolve()`
- [`write.py`](write.py): `with open(..., "w", encoding="utf-8")`로 쓰기
- [`read.py`](read.py): 읽기, `exists()` · `suffix` · `name`
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day16_slides.pdf`](day16_slides.pdf): 영상 슬라이드 18장(PDF)

실행하면 `day16` 폴더에 `today.txt` · `fortune_log.txt` · `notes.txt`가 생겨요. 이 저장소에는 올리지 않았어요(여러분 컴퓨터에서 만들어지는 파일이에요).

## 내일 · Day 17

AI API가 쓰는 공용어 **JSON**을 배워요. Day 9에 예고했던 바로 그 JSON으로 운세 기록을 저장하고 읽어요.
