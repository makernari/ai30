# Day 19 · 환경 변수와 .env: API 키 숨기기

**2부 데이터와 협업** 넷째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **Gemini 무료 키를 받아 `.env`로 읽는 프로그램** `load.py`예요. 곧 운세 프로그램이 Gemini에게 질문을 보낼 때 함께 실려 가는 것이 API 키, 나만 쓰는 비밀 열쇠예요. 이 열쇠를 코드에 쓰지 않고 숨겨 두는 법을 배워요.

> 이 폴더와 영상에 나오는 키는 전부 연습용 **가짜 키** `AIzaSy-FAKE-0000-DEMO-KEY-1234`예요. 여러분의 진짜 키는 내 컴퓨터의 `.env`에만 넣고, 이 저장소·댓글·캡처 어디에도 올리지 마세요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day19
```

## 2. 환경 변수 — env.py

환경 변수는 프로그램 바깥, **컴퓨터가 들고 있는 이름표 붙은 쪽지**예요. 어떤 프로그램이든 와서 읽을 수 있어요.

```python
import os

print("SHELL:", os.environ.get("SHELL"))
print("GEMINI_API_KEY:", os.environ.get("GEMINI_API_KEY"))
```

```
SHELL: /bin/zsh
GEMINI_API_KEY: None
```

- `os.environ`은 환경(environment)이라는 뜻이고, `.get()`은 Day 9 딕셔너리에서 쓰던 그 `get`이에요. 없는 이름이어도 에러 대신 `None`을 돌려줘요.
- `SHELL`에는 macOS 터미널 프로그램(zsh)이 있는 경로가 들어 있어요. Windows에서는 `None`이 나올 수 있어요.

### 쪽지 직접 붙이기 — export

```
export GEMINI_API_KEY=AIzaSy-FAKE-0000-DEMO-KEY-1234
python day19/env.py
```

```
SHELL: /bin/zsh
GEMINI_API_KEY: AIzaSy-FAKE-0000-DEMO-KEY-1234
```

- 이 쪽지는 **지금 그 터미널 창에서만** 살아 있어요. 창을 닫거나 새 터미널을 열면 사라지고, 다시 실행하면 또 `None`이에요.
- Windows PowerShell에서는 `$env:GEMINI_API_KEY="..."`처럼 써요.
- 시연이 끝나면 `unset GEMINI_API_KEY`로 쪽지를 떼어 둬요.

## 3. 나쁜 예 — bad.py

매번 `export`하기 귀찮다고 코드에 키를 바로 쓰면 안 돼요. [`bad.py`](bad.py)는 그 나쁜 예예요(가짜 키라 괜찮아요).

```python
API_KEY = "AIzaSy-FAKE-0000-DEMO-KEY-1234"
print("이렇게 코드에 키를 쓰면 안 돼요:", API_KEY[:6] + "...")
```

```
이렇게 코드에 키를 쓰면 안 돼요: AIzaSy...
```

실행은 잘 돼요. 문제는 나중이에요.

1. 이 파일을 GitHub에 올리면 **전 세계 누구나** 키를 볼 수 있어요.
2. 키를 노리는 프로그램이 공개 저장소를 늘 뒤지고 있어서, 남이 내 키로 AI를 마구 부르고 **요금은 내게** 올 수 있어요.
3. 한번 올라간 파일은 지워도 **기록이 남을 수** 있어요.

## 4. Gemini API 키 받기

1. 브라우저에서 **Google AI Studio**의 API 키 페이지(`aistudio.google.com/app/apikey`)를 열고 구글 계정으로 로그인해요.
2. **Create API key**(키 만들기) 버튼을 눌러요.
3. 만들어진 키를 복사해서, 곧 만들 `.env`에 붙여 넣어요.

- 무료 등급으로 받을 수 있어요. 다만 **무료 등급에 넣은 내용은 서비스 개선에 쓰일 수 있으니** 개인정보는 넣지 마세요.
- 버튼 이름은 바뀔 수 있어요. 비슷한 이름을 찾으면 돼요. 키를 아직 못 받았다면 가짜 키로 연습해도 괜찮아요.

## 5. python-dotenv 설치

`(.venv)`가 켜진 터미널에서 설치해요. 꺼져 있으면 엉뚱한 곳에 설치되니 먼저 확인하세요.

```
pip install python-dotenv
```

```
Collecting python-dotenv
  Using cached python_dotenv-1.2.4-py3-none-any.whl.metadata (29 kB)
Using cached python_dotenv-1.2.4-py3-none-any.whl (23 kB)
Installing collected packages: python-dotenv
Successfully installed python-dotenv-1.2.4
```

설치할 때 이름은 가운데에 대시가 들어간 `python-dotenv`, 코드에서 불러올 때 이름은 `dotenv`예요. Day 12에 pip으로 패키지를 설치했던 것과 같은 방법이에요. 처음부터 설치했다면 `Downloading …`처럼 줄이 조금 다를 수 있어요.

## 6. 비밀 서랍 .env와 견본 .env.example

두 파일 모두 `day19` 폴더 **밖, 실습 폴더 맨 위**(`AI-Dev-30`)에 만들어요.

```
AI-Dev-30/
├── .env            ← 진짜 키 · 나만
├── .env.example    ← 이름만 · 누구나
├── requirements.txt
└── day19/
    └── load.py
```

**`.env`** (화면의 키는 가짜예요. 여러분은 받은 진짜 키를 넣어요)

```
GEMINI_API_KEY=AIzaSy-FAKE-0000-DEMO-KEY-1234
```

- `=` 양옆에 **띄어쓰기 없이**, **따옴표 없이** 한 줄로 써요.
- macOS 파인더에서는 점(`.`)으로 시작하는 파일이 숨겨져요. VS Code에서 만드는 게 편해요.
- 진짜 키를 넣을 때는 화면 녹화나 캡처에 찍히지 않게 조심하세요.

**`.env.example`** ([이 폴더의 견본](.env.example))

```
GEMINI_API_KEY=여기에_내_키를_넣으세요
```

견본에는 비밀이 없으니 공유해도 돼요. 친구가 내 프로젝트를 받으면 견본을 보고 어떤 이름의 키가 필요한지 알고, 견본을 복사해 자기 `.env`를 만들어 자기 키를 채우면 돼요.

| 파일 | 안에 든 것 | 공유 |
|---|---|---|
| `.env` | 진짜 키 | **절대 나만** |
| `.env.example` | 이름과 빈 자리 | 누구나 |
| `requirements.txt` | 설치한 패키지 목록 | 누구나 |

## 7. 따라 하기 — load.py

`.env`는 파일이고, 환경 변수는 컴퓨터가 들고 있는 쪽지예요. 둘은 **저절로 이어지지 않아요**. `load_dotenv()`가 서랍(`.env`)에서 쪽지를 꺼내 환경 변수 게시판에 붙여 주고, `os.getenv()`가 게시판에서 값을 읽어요.

`day19` 폴더에 `load.py`를 만들어요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise SystemExit("GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.")
print("키를 읽었어요:", key[:6] + "..." + key[-4:], f"({len(key)}자)")
```

```
python day19/load.py
```

```
키를 읽었어요: AIzaSy...1234 (30자)
```

| 줄 | 하는 일 |
|---|---|
| `load_dotenv()` | 맨 먼저 실행해 `.env`의 줄을 환경 변수로 올려요. `day19`에서 시작해 위 폴더로 올라가며 `.env`를 찾아요 |
| `os.getenv("GEMINI_API_KEY")` | 환경 변수에서 키를 꺼내요. 없으면 `None` |
| `raise SystemExit(...)` | 키가 없으면 친절한 한 줄을 남기고 멈춰요 |
| `key[:6] + "..." + key[-4:]` | 앞 6글자와 끝 4글자만 보여 줘요. **키를 통째로 출력하지 않기** |

진짜 키를 넣었다면 앞 여섯 글자와 끝 네 글자, 길이는 여러분 키에 따라 달라요.

### 일부러 틀려 보기 — .env가 없으면

`.env` 이름을 잠깐 `.env.bak`으로 바꾸고 다시 실행해요.

```
GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.
```

`SystemExit`은 긴 Traceback 없이 우리가 쓴 말만 보여 줘요. 이 한 줄이 곧 할 일이에요. 확인했으면 **이름을 다시 `.env`로** 되돌려 두세요.

### 장바구니 목록 고치기

새 도구를 설치했으니 `requirements.txt`도 다시 써 둬요.

```
pip freeze > requirements.txt
```

파일을 열면 `python-dotenv==1.2.4` 줄이 새로 들어와 있어요.

## 8. 퀴즈

아래 코드([`quiz.py`](quiz.py))의 결과는 무엇일까요?

```python
import os

print(os.getenv("NO_SUCH_KEY", "없음"))
```

1. `None`
2. `없음`
3. `KeyError`

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. 둘째 값은 찾는 이름이 없을 때 대신 돌려줄 **기본값**이에요. Day 9 딕셔너리의 `get`과 기본값이 똑같이 움직였죠.

```
없음
```

</details>

## 9. 오늘의 미션

1. **`mission.py`**를 만들어 이름 두 개(`GEMINI_API_KEY`, `FORTUNE_NICKNAME`)를 차례로 찾아 **있음 · 없음**을 알려 주기
2. `.env`에 **`FORTUNE_NICKNAME`** 줄을 더해 내 별명을 넣고, 다시 실행해 **있음**으로 바꾸기
3. **`.env.example`**에도 같은 이름 자리를 더하기. 영상 댓글에 **`Day 19 완료`** 남기기(**키는 절대 댓글에 쓰지 마세요**)

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py)

```python
import os
from dotenv import load_dotenv

load_dotenv()
for name in ["GEMINI_API_KEY", "FORTUNE_NICKNAME"]:
    value = os.getenv(name)
    print(name, "있음" if value else "없음")
```

`FORTUNE_NICKNAME` 줄을 넣기 전:

```
GEMINI_API_KEY 있음
FORTUNE_NICKNAME 없음
```

`.env`에 `FORTUNE_NICKNAME=내별명` 한 줄을 더하고 다시 실행하면 둘째 줄이 `있음`으로 바뀌어요. `.env.example`에는 `FORTUNE_NICKNAME=` 처럼 이름과 빈 자리만 더해요.

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `ModuleNotFoundError: No module named 'dotenv'` | `(.venv)`가 꺼진 터미널이거나 python-dotenv를 설치하지 않았어요 | 새 터미널에서 `(.venv)` 확인 후 `pip install python-dotenv` |
| `GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.` | `.env`가 없거나, 이름이 다르거나, `day19` 안에 만들었어요 | 실습 폴더 맨 위에 `.env`가 있는지, 이름 철자가 같은지 확인 |
| 키 값에 따옴표나 빈칸이 붙어 나와요 | `.env`에 `=` 양옆 띄어쓰기나 따옴표를 넣었어요 | `GEMINI_API_KEY=키` 한 줄로, 띄어쓰기·따옴표 없이 |
| `export` 했는데 다시 `None`이에요 | 새 터미널 창을 열었어요(정상) | 쪽지는 그 창에서만 살아요. 계속 쓸 값은 `.env`에 |
| 파인더에서 `.env`가 안 보여요 | 점으로 시작하는 파일은 숨김이에요(정상) | VS Code 탐색기에서 보기 · 만들기 |
| 실수로 키를 커밋·업로드했어요 | 키가 공개됐을 수 있어요 | 그 키는 AI Studio에서 바로 지우고 새로 받기. 자세한 대응은 Day 22 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day19/load.py`가 있는지 확인 |

## 파일

- [`load.py`](load.py): 오늘의 따라 하기 코드(영상과 같음)
- [`env.py`](env.py): `os.environ.get()`으로 환경 변수 읽기
- [`bad.py`](bad.py): 코드에 키를 직접 쓴 나쁜 예(가짜 키)
- [`.env.example`](.env.example): 공유해도 되는 견본(실습 폴더 맨 위에 복사해 써요)
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day19_slides.pdf`](day19_slides.pdf): 영상 슬라이드 19장(PDF)
- `.env`는 이 저장소에 **없어요**. 각자 내 컴퓨터에만 만들어요.

## 내일 · Day 20

**Git**을 시작해요. 변경을 기록하는 세 단계를 배우고 운세 프로젝트를 Git 저장소로 만들어요. `.env`가 저장소에 올라가지 않게 막는 `.gitignore`도 넣고, **중간 점검 ②**(Day 11~19 되짚기)도 해요.
