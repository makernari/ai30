# Day 29 · 미니 프로젝트 ②: 안티그래비티로 웹 화면 만들기

**4부 미니 프로젝트** 둘째 날이에요. 어제 만든 AI 오늘의 운세에 **별명과 생일을 넣는 웹 화면**을 달아요. **기획서 · API 명세 · 디자인 시안** 세 장을 먼저 준비하고, 그림까지 만든 다음 Google의 AI 개발 도구 **안티그래비티**에게 제작을 맡겨요. 서버는 FastAPI로 우리가 만들고, 결과도 **우리가 직접 점검**해요. 오늘도 실습 폴더 `AI-Dev-30`의 `fortune` 폴더에서 이어 가요(`day29` 폴더는 따로 만들지 않아요).

> 진짜 키는 내 컴퓨터의 `.env`에만 두세요. 이 저장소 · 댓글 · 캡처 · 화면 파일 어디에도 적지 마세요.

## 0. 그림으로 먼저: 가게에 길가 쪽 창문을

| 운세 가게 | 우리 프로젝트 |
|---|---|
| ① 코비가 목수에게 주문서를 건네요 | 부탁하는 글([`프롬프트.md`](프롬프트.md)) |
| ② 목수가 창문을 달아요 | 안티그래비티가 `web/index.html`을 만들어요 |
| ③ 코비가 손님이 되어 두드려 봐요 | 우리가 직접 점검해요 |

웹 화면의 재료는 셋이에요. **HTML은 뼈대, CSS는 옷, JavaScript는 움직임.** 외우지 말고 이름만 알아 두세요.

## 1. 키는 언제나 서버 쪽에만

```
화면(브라우저)  →  서버(app.py, 키는 여기)  →  Gemini
```

화면 파일은 손님의 브라우저로 통째로 넘어가서 누구나 볼 수 있어요. 그래서 화면은 별자리만 서버로 보내고, 서버가 키를 들고 Gemini에 다녀와요. **별명과 생일은 화면에서만** 쓰고 서버로 보내지 않아요.

## 2. 만들기 전에 종이 세 장

| 종이 | 무엇을 적나 | 어떻게 만드나 | 저장할 곳 |
|---|---|---|---|
| ① 기획서(PRD) | 무엇을, 누구를 위해, 어디까지 | Gemini에게 부탁하고 읽고 고치기 | `fortune/docs/prd.md` |
| ② API 명세 | 화면과 서버가 주고받을 주소와 칸 | FastAPI가 우리 코드를 읽고 만들어 줘요 | `fortune/docs/openapi.json` |
| ③ 디자인 시안 | 배치와 색을 그림 한 장으로 | Gemini에게 그림으로 부탁 | `fortune/docs/design.png` |

[Gemini](https://gemini.google.com)를 열고 [`프롬프트.md`](프롬프트.md)의 **1 기획서**를 붙여 넣어요. 답이 나오면 꼭 읽고 고친 뒤 `fortune` 폴더 안에 `docs` 폴더를 만들어 `prd.md`로 저장해요.

- [ ] 태어난 해는 묻지 않는다고 적혀 있는가
- [ ] 별명과 생일은 서버로 보내지 않는다고 적혀 있는가
- [ ] 색과 분위기가 내 마음에 드는가 (저는 Gemini가 권한 보라색을 크림색과 주황색으로 바꿨어요)

Gemini를 쓸 수 없다면 이 폴더의 [`fortune/docs/`](fortune/docs/)를 복사해서 따라오세요.

그다음 서버에 쓸 패키지를 설치해요. `(.venv)`가 켜진 터미널에서 큰따옴표까지 그대로 입력해요.

```
pip install "fastapi[standard]"
```

## 3. 서버 만들기: `fortune/app.py`

[`fortune/app.py`](fortune/app.py)

```python
import json
import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

from client import ask_fortune
from models import SIGNS, Fortune

load_dotenv()
app = FastAPI()
HERE = Path(__file__).parent

def get_answer(sign):
    if os.getenv("FORTUNE_OFFLINE"):
        with open(HERE / "fixtures" / "fortune_sample.json", encoding="utf-8") as f:
            return json.load(f)
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(500, "서버에 GEMINI_API_KEY가 없어요")
    with httpx.Client(timeout=30) as client:
        return ask_fortune(client, key, sign)

@app.get("/api/fortune")
def fortune(sign: str) -> Fortune:
    if sign not in SIGNS:
        raise HTTPException(400, "없는 별자리예요")
    try:
        card = Fortune.model_validate(get_answer(sign))
    except httpx.HTTPError:
        raise HTTPException(503, "AI에게 답을 받지 못했어요")
    except ValueError:
        raise HTTPException(502, "AI의 답이 약속한 모양과 달라요")
    return card

app.frontend("/", directory=HERE / "web")
```

| 이럴 때 | 상태 코드 | 안내 문장 |
|---|---|---|
| 잘 됐어요 | `200` | 운세 JSON |
| 없는 별자리 | `400` | 없는 별자리예요 |
| 키가 없어요 | `500` | 서버에 GEMINI_API_KEY가 없어요 |
| Gemini에게 답을 못 받음(키 틀림, 한도, 연결) | `503` | AI에게 답을 받지 못했어요 |
| 답의 모양이 달라요 | `502` | AI의 답이 약속한 모양과 달라요 |

함수 끝의 `-> Fortune`은 답의 모양이에요. 이걸 적어야 5번의 명세에 답의 칸까지 나와요.

`app.frontend`는 새로 나온 기능이라 옛 FastAPI에는 없어요. 이 강의는 FastAPI 0.168.5로 확인했어요.

## 4. 서버부터 켜서 확인

1. 실습 폴더 맨 위의 `.env`에 `FORTUNE_OFFLINE=1` 한 줄을 더해요. 견본 답만 쓰는 연습 스위치예요.
2. `AI-Dev-30` 폴더에서 서버를 켜요.

   ```
   fastapi dev fortune/app.py
   ```

3. 브라우저에 두 주소를 넣어 봐요. `127.0.0.1`은 내 컴퓨터 자신이라 아직 나만 열 수 있어요.
   - `http://127.0.0.1:8000/api/fortune?sign=물병자리` → 운세 JSON
   - `http://127.0.0.1:8000/api/fortune?sign=고양이자리` → `{"detail":"없는 별자리예요"}`

아직 화면 파일이 없어서 `http://127.0.0.1:8000`만 열면 `Internal Server Error`가 나와요. 8번에서 화면을 만들면 서버를 다시 켜지 않아도 바로 나와요.

## 5. 명세 저장, 시안과 그림 만들기

**② API 명세** 서버를 켠 채 `http://127.0.0.1:8000/docs`를 열면 우리 서버의 명세가 보여요. 주소 끝을 `/openapi.json`으로 바꾸고 그 페이지를 `fortune/docs/openapi.json`으로 저장해요.

**③ 디자인 시안** 기획서를 쓴 Gemini의 같은 대화에 프롬프트 **2**를 붙여 넣고, 그림을 `fortune/docs/design.png`로 저장해요. 그림은 만들 수 있는 양에 한도가 있으니 한 장씩 부탁해요. 그림 속 운세는 예시예요.

**그림 두 장** 프롬프트 **3**으로 무엇을 그릴지 글로 먼저 정하고, **4 → 4-1**로 대표 이미지, **5**로 별자리 그림 열두 개를 한 장에 받아요. `fortune/docs`에 `cover.png`와 `zodiac.png`로 저장해요.

받은 그림은 무거워서 크기를 줄여요. [`fortune/shrink.py`](fortune/shrink.py)를 내 `fortune` 폴더에 복사한 뒤 실행해요.

```
pip install pillow
python fortune/shrink.py
```

`fortune/web/img`에 `cover.jpg`와 `zodiac.jpg`가 생겨요. 제 대표 이미지는 3.4MB에서 54KB로 줄었어요.

> 별자리 그림은 가로 4칸, 세로 3칸 순서가 맞는지 꼭 보세요. 양 · 황소 · 쌍둥이 · 게 / 사자 · 처녀 · 천칭 · 전갈 / 궁수 · 염소 · 물병 · 물고기.

## 6. 안티그래비티 CLI 설치

- 개인 Google 계정이면 무료로 쓸 수 있고, 한 주에 쓸 수 있는 양이 정해져 있어요.
- **만 18세가 안 됐다면 쓸 수 없어요.** 6~8번을 건너뛰고 이 폴더의 [`fortune/web/`](fortune/web/)을 통째로 내 `fortune` 폴더에 복사해서 따라오세요.

설치 명령은 인터넷의 파일을 받아 바로 실행해요. 주소가 `antigravity.google`이 맞는지 꼭 보세요([공식 설치 문서](https://antigravity.google/docs/install/?tab=cli)).

| 내 컴퓨터 | 명령 |
|---|---|
| Mac | `curl -fsSL https://antigravity.google/cli/install.sh \| bash` |
| Windows PowerShell | `irm https://antigravity.google/cli/install.ps1 \| iex` |

**새 터미널**을 열고 `agy --version`을 입력해 숫자가 나오면 성공이에요.

### `agy`를 찾을 수 없다고 나오면

먼저 VS Code의 터미널을 모두 닫고 새로 열어 보세요. 그래도 안 되면 아래 한 줄을 실행하고 새 터미널을 여세요.

Mac:

```
echo 'export PATH="$HOME/.local/bin:$PATH"' | tee -a ~/.zshrc
```

Windows PowerShell(실행한 뒤 VS Code를 껐다가 다시 켜기):

```
[Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path","User") + ";$env:LOCALAPPDATA\agy\bin", "User")
```

[공식 문제 해결 문서](https://antigravity.google/docs/cli/troubleshooting/)도 함께 보세요.

## 7. 로그인하고 처음 켜기

서버는 켜 둔 채 터미널을 하나 더 열어요.

```
agy login
cd fortune
agy
```

처음 한 번은 색 고르기 → 약관 → 폴더 믿기 차례로 물어요.

- **약관 화면에서 잠깐 멈추세요.** 주고받은 내용을 구글이 모아서 써도 된다는 칸이 처음부터 체크돼 있어요. 원하지 않으면 Enter로 끄고 Done을 고르세요.
- 오른쪽 아래에 `auto`가 보이면 `Shift + Tab`을 두 번 눌러 모델 이름만 남겨요. 하나하나 물어보는 기본 모드예요.
- 실습 폴더가 아니라 **`fortune` 폴더 안**에서 켜는 까닭은 키가 든 `.env`가 그 바깥에 있기 때문이에요.

## 8. 제작 부탁하기

[`프롬프트.md`](프롬프트.md)의 **6 제작**을 그대로 붙여 넣어요. 종이 세 장과 그림 두 장을 먼저 보라고 하고, 지킬 것을 덧붙인 글이에요.

| 건네는 것 | 맡기는 것 |
|---|---|
| `docs/prd.md` | 무엇을 만들지 |
| `docs/openapi.json` | 주소와 칸 이름 |
| `docs/design.png` | 배치와 색 |
| `web/img/cover.jpg` | 화면 맨 위 그림 |
| `web/img/zodiac.jpg` | 내 별자리 칸 하나만 동그랗게 |

폴더를 둘러봐도 되는지 물으면, `ls`는 목록만 보는 명령이니 허락해요. 모르는 명령이면 취소하고 무엇인지 물어보세요.

**허락하기 전에 세 가지**

- [ ] 파일이 `web/index.html` 하나인가
- [ ] `f`로 전체를 열고 `/`로 `api`를 찾으면 약속한 주소가 나오는가
- [ ] 키가 적혀 있지 않은가

**화면이 나온 뒤에 다섯 가지** (`http://127.0.0.1:8000`)

- [ ] 빈칸이면 막아 주는가
- [ ] 2월 30일을 고를 수 없는가
- [ ] 내 생일의 별자리와 그림이 맞는가
- [ ] 운세와 색과 숫자가 다 나오는가
- [ ] 창을 좁혀도 글자와 그림이 잘리지 않는가

화면 모양은 저마다 달라요. 모양 말고 이 다섯 칸을 보세요. 별자리 날짜는 자료마다 하루쯤 다를 수 있어요.

## 9. 일부러 틀려 보기

서버 터미널에서 `Ctrl + C`로 서버를 끄고 화면의 버튼을 눌러요. `서버에 연결하지 못했어요`가 나오면 성공이에요. 아무 일도 없다면 안티그래비티에게 연결 실패 안내를 넣어 달라고 하세요.

## 10. 고쳐 달라고 말하기

| 아쉬운 부탁 | 좋은 부탁 |
|---|---|
| 더 예쁘게 해 줘 | 맨 위 대표 이미지에서 봉투의 위아래가 잘려 보여. 봉투 전체가 보이게 해 줘. 다른 곳은 그대로 둬 |

어디가, 어떻게, 어디까지. 한 번에 하나씩이에요. 제 화면에서는 `object-fit: cover`(칸을 꽉 채우기)가 `contain`(그림 전체 보여 주기)으로 바뀐 한 줄이었어요.

## 11. 진짜 Gemini에게 묻기

[`fortune/client.py`](fortune/client.py)에서 두 줄을 바꿔 세 문장 운세를 받아요.

```python
        "message": {"type": "string", "description": "오늘의 운세 세 문장"},
```

```python
        "input": f"{sign}의 오늘 운세를 한국어 세 문장으로 알려 줘. 첫째는 오늘의 흐름, 둘째는 사람 관계, 셋째는 오늘 해 볼 일이야. 재미로 보는 가벼운 운세니까 다정한 해요체로 써 줘.",
```

`.env`에서 `FORTUNE_OFFLINE` 줄을 지우고 저장한 뒤 서버를 껐다가 다시 켜요. 답은 누를 때마다 달라요. 연습을 더 할 때는 그 줄을 다시 넣어 무료 한도를 아끼세요.

## 12. 커밋하고 푸시

```
git status --short
```

새로 생긴 것은 `app.py` · `shrink.py` · `docs/` · `web/`, 고친 것은 `client.py` 하나예요. 다른 이름과 `.env`가 없으면 올려요.

```
git add fortune
git commit -m "Day 29: 운세 웹 화면"
git push
```

## 오늘의 미션

1. 서버를 켜고 물병자리와 고양이자리, 두 주소 확인하기
2. 안티그래비티로 화면을 만들고 점검표 다섯 칸 채우기
3. 마음에 안 드는 곳을 하나 골라 고쳐 달라고 한 뒤 커밋 · 푸시하기. 영상 댓글에 `Day 29 완료`와 고쳐 달라고 한 한 문장 남기기(키는 절대 쓰지 않기)

예시 답: 완성한 [`fortune/`](fortune/) 폴더, 고쳐 달라는 문장은 `맨 위 대표 이미지에서 봉투의 위아래가 잘려 보여. 봉투 전체가 보이게 해 줘. 다른 곳은 그대로 둬.`

## 퀴즈

AI가 만든 화면 파일에 내 Gemini 키가 적혀 있어요. 어떻게 할까요? ① 그대로 둔다 ② 키를 빼고 서버를 거치게 고친다 ③ 글자를 아주 작게 만든다

<details><summary>정답 보기</summary>

**②** 화면 파일은 누구나 볼 수 있어요. 벌써 인터넷에 올렸다면 새 키부터 만드세요.

</details>

## 막히면

| 증상 | 고치기 |
|---|---|
| `To use the fastapi command, please install "fastapi[standard]"` | 큰따옴표까지 넣어 `pip install "fastapi[standard]"` |
| `zsh: no matches found: fastapi[standard]` | 큰따옴표가 빠졌어요 |
| 화면에 `서버에 연결하지 못했어요` | 서버 터미널이 켜져 있는지, 맨 아래 줄에 에러가 없는지 |
| `서버에 GEMINI_API_KEY가 없어요` | `.env`가 `AI-Dev-30` 맨 위에 있는지 보고 서버를 다시 켜기 |
| `AI에게 답을 받지 못했어요` | 키가 맞는지, 무료 한도를 다 쓰지 않았는지 |
| `ModuleNotFoundError: No module named 'PIL'` | `(.venv)`를 켜고 `pip install pillow` |
| 별자리와 그림이 달라요 | `zodiac.png`의 그림 순서가 5번과 같은지 |
| `.env`를 고쳤는데 그대로예요 | 서버를 껐다가 다시 켜기 |

## 파일

- [`fortune/`](fortune/): 오늘 끝난 모습. `docs/`는 종이 세 장과 내려받은 그림, `web/`은 안티그래비티가 만든 예시 화면과 줄인 그림. 그림은 Gemini로 만들었어요
- [`프롬프트.md`](프롬프트.md) · [`.env.example`](.env.example) · [`run_log.txt`](run_log.txt): 실제 실행 기록
- [`day29_slides.pdf`](day29_slides.pdf): 영상 슬라이드 30장(PDF)

## 내일 · Day 30

운세 가게를 **Vercel**로 인터넷에 공개해서 친구의 휴대폰에서도 열리게 하고, 30일을 돌아봐요.
