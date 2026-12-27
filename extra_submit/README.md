# [추가] README 쓰고 남도 다시 실행할 수 있게 만들기

> 30일을 마친 뒤 더 해 보고 싶은 분을 위한 **추가 자료**예요. [`extra_tests`](../extra_tests/)까지 한 운세 CLI에 이어서 해요. 아래에서 "어제"는 `extra_tests`를 뜻해요.

프로그램은 어제 완성했어요. 오늘 쓰는 새 파일은 설명서 **`README.md` 하나**뿐이에요. 브랜치에서 써서 Pull Request로 병합하고, **새 폴더에 내려받아 정말 다시 돌아가는지** 확인해요. 오늘도 실습 폴더 `AI-Dev-30`에서 이어 가요.

> 화면과 기록의 계정 이름 `kobi`는 **예시**예요. 주소의 `kobi` 자리에는 꼭 내 GitHub 아이디를 쓰세요. 진짜 키는 내 컴퓨터의 `.env`에만 두고, 저장소 · 댓글 · 캡처 어디에도 올리지 마세요.

## 0. 그림으로 먼저 — 서른 층 댐 옆에 안내판을

| 그림 | 우리 프로젝트 | 하는 일 |
|---|---|---|
| 통나무 서른 층으로 완성한 댐 | **AI 오늘의 운세 CLI** | 하루 한 층씩 쌓은 결과 |
| ① 댐 옆에 세운 안내판 | **README.md** | 처음 보는 사람에게 순서 알려 주기 |
| ② 안내판에 붙인 재료 목록 | **requirements.txt** | 필요한 패키지와 버전 |
| ③ 마을 보관소 | **GitHub** | 여기에 내면 다른 비버도 똑같은 댐을 지을 수 있어요 |

### "다시 실행 가능하다"는 뜻

| 일부러 올리지 않은 것 | 빈자리를 채워 주는 것 |
|---|---|
| `.venv/` 가상 환경 | `README.md` 채우는 순서 |
| `.env` 내 키 | `requirements.txt` 패키지와 버전 |
| `fortune/data/` 내 운세 기록 | `.env.example` 필요한 키 이름 |
| | `pytest fortune -q` 잘 됐는지 확인 |

저장소를 받은 사람은 **가상 환경도 키도 없이** 시작해요. 그래도 끝까지 갈 수 있으면 다시 실행 가능한 제출이에요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
3. `git status`로 어제 작업이 커밋돼 있는지 봐요.

## 2. 제출 전 점검 네 가지

| 순서 | 명령 | 이래야 정상 |
|---|---|---|
| ① 작업 폴더가 깨끗한가 | `git status` | `커밋할 사항 없음, 작업 폴더 깨끗함` |
| ② 테스트가 통과하는가 | `pytest fortune -q` | `10 passed` |
| ③ 재료 목록이 최신인가 | `pip freeze > requirements.txt` 뒤에 `git status --short` | 아무것도 안 나옴 |
| ④ 견본에 진짜 키가 없는가 | `cat .env.example` | `GEMINI_API_KEY=여기에_내_키를_넣으세요` |

- ②의 걸린 시간은 실행할 때마다 달라요(제 화면은 `10 passed in 0.06s`).
- ③에서 `M requirements.txt`가 나오면 목록이 바뀐 거예요. `git add requirements.txt`로 담아 커밋하고 이어 가요.
- ④는 VS Code에서 `.env.example`을 열어 봐도 돼요.

## 3. README.md에 쓸 것

README는 **미래의 나와 처음 보는 사람에게 쓰는 사용 설명서**예요. 맨 위에 제목과 무엇을 하는 프로그램인지 한 문장, 그 아래에 큰 제목 다섯 개를 써요.

| 큰 제목 | 쓰는 내용 |
|---|---|
| 준비 | 가상 환경 만들기 → 패키지 설치 → `.env`에 내 키 넣기 |
| 실행 | 명령 두 줄(그냥 실행, `--offline` 실행) |
| 테스트 | `pytest fortune -q` |
| 종료 코드 | `0` 성공 · `1` 실행 실패 · `2` 입력 오류 |
| 알아 둘 것 | 만들고 확인한 Python 버전, 별명은 내 컴퓨터에만 저장한다는 약속 |

전체 글은 [`README_example.md`](README_example.md)에 있어요. **내 폴더에는 `README.md`라는 이름으로** 만들어요(Day 21에 만든 파일을 새로 고쳐 써요).

> **Python 버전을 적는 이유**: 버전마다 동작이 조금씩 달라요. 예를 들어 없는 별자리를 넣으면 Python 3.15는 `maybe you meant '양자리'?`처럼 비슷한 이름을 제안하지만, 3.14 이하는 기본 설정에서 이 제안이 없어요([argparse 문서](https://docs.python.org/3.15/library/argparse.html)).

## 4. 브랜치에서 쓰고 커밋

```
git switch -c day30-submit
```

`README.md`를 새로 쓰고 저장한 뒤에 이어 가요.

```
git diff --stat
git add README.md
git commit -m "README: 설치·실행·테스트 방법"
```

```
 README.md | 48 ++++++++++++++++++++++++++++++++++++++++++++----
 1 file changed, 44 insertions(+), 4 deletions(-)
[day30-submit e389a7f] README: 설치·실행·테스트 방법
```

`44`와 `4`는 제 README의 값이에요. 쓴 내용에 따라 달라요. 해시(`e389a7f`)도 사람마다 달라요.

## 5. push → Pull Request → 병합

```
git push -u origin day30-submit
```

```
 * [new branch]      day30-submit -> day30-submit
branch 'day30-submit' set up to track 'origin/day30-submit'.
```

새 브랜치의 첫 push라서 `-u`를 한 번 붙여요. 그다음은 GitHub 화면이에요.

1. 저장소 위쪽 노란 띠에서 **Compare & pull request**
2. 제목과 설명을 쓰고 **Create pull request**
3. **Files changed**에서 바뀐 내용 훑어보기
4. **Merge pull request** → **Confirm merge**
5. **Delete branch**로 GitHub 쪽 브랜치 정리

## 6. 내 컴퓨터도 최신으로

병합은 GitHub에서 일어났어요. 내 컴퓨터의 `main`은 아직 옛 모습이에요.

```
git switch main
git pull
git branch -d day30-submit
```

```
업데이트 중 33f1cc5..b5fb0cd
Fast-forward
 README.md | 48 ++++++++++++++++++++++++++++++++++++++----
 1 file changed, 44 insertions(+), 4 deletions(-)
day30-submit 브랜치 삭제 (과거 e389a7f).
```

**브랜치 → 커밋 → 푸시 → Pull Request → 병합 → 풀 → 브랜치 지우기.** 혼자 하는 프로젝트에서도 이 한 바퀴를 돌면 `main`은 늘 돌아가는 상태로 남아요.

## 7. 다시 실행 확인 — 처음 받는 사람처럼

### ① 내려받기 — git clone

`git clone`은 저장소를 **새 폴더에 통째로 한 벌** 받아 오는 명령이에요. 주소는 GitHub 저장소의 **Code** 버튼 → **HTTPS**에서 복사해요.

```
cd ..
git clone https://github.com/내아이디/ai-dev-30.git check-30
cd check-30
ls -a | grep env
```

```
.env.example
```

이름에 `env`가 든 것은 `.env.example` 하나뿐이에요. `.env`도 `.venv`도 `fortune/data`도 **따라오지 않은 게 정상**이에요. Windows는 VS Code 탐색기에서 확인하세요.

> 꼭 `cd ..`로 실습 폴더 **밖으로** 나간 뒤에 받으세요. 저장소 안에 저장소를 또 받으면 헷갈려요.

### ② 설치하고 테스트

1. VS Code에서 `check-30` 폴더를 **새 창**으로 열어요.
2. 명령 팔레트에서 **Python: Create Environment** → **Venv**를 골라요(Day 3).
3. `requirements.txt`를 설치할지 물으면 체크해요. 묻지 않으면 새 터미널에서 직접 설치해요.

```
pip install -r requirements.txt
pytest fortune -q
```

```
..........                                                             [100%]
10 passed in 0.19s
```

`pip list`로 보면 `httpx 0.29.0` · `pydantic 2.14.4` · `pytest 9.2.0` · `python-dotenv 1.2.4`, 내 것과 같은 버전이에요.

### ③ 실행 + 일부러 틀려 보기

```
python fortune/cli.py 코비 물병자리 --offline
```

```
[물병자리] 코비님의 오늘의 운세
작은 도전이 큰 기쁨이 돼요
행운의 색 파랑, 행운의 숫자 7
(재미로 보는 운세예요. 오늘 1번째 기록)
```

내 기록은 올리지 않았으니 새 폴더에서는 **1번째**부터 세요. 이번에는 `--offline`을 빼요.

```
python fortune/cli.py 코비 물병자리
```

```
GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.
```

키가 없으니 할 일을 알려 주는 한 줄이 나오고 종료 코드 `1`로 끝나요.

- [ ] 내려받기
- [ ] 설치
- [ ] `10 passed`
- [ ] `--offline` 실행 네 줄
- [ ] 키 안내 한 줄

**다섯 칸이 채워지면 다시 실행 가능한 제출이에요.** README만 보고 따라 하다 막히면, 그 줄을 고쳐서 다시 올리면 돼요. 확인이 끝난 `check-30` 폴더는 지워도 괜찮아요.

## 8. Private일까, Public일까

| | 볼 수 있는 사람 |
|---|---|
| **Private**(비공개) | 나와 내가 허락한 사람 |
| **Public**(공개) | 인터넷의 누구나 |

공개할지는 내가 정해요. **비공개로 둬도 완주예요.** 공개하고 싶다면 먼저 [어제의 키 점검 세 가지](../extra_tests/)를 한 번 더 하세요.

1. `git status --short`
2. `git ls-files | grep -i env` (PowerShell은 `git ls-files | findstr env`)
3. `git grep -n "내 키의 앞 몇 글자"`

이 세 가지는 **지금 파일**을 보는 점검이에요. 한 번이라도 진짜 키를 커밋한 적이 있다면 [Day 22](../day22/) 순서대로 **새 키부터** 만드세요. 파일에서 지워도 옛 커밋에는 남아 있어요.

바꾸는 곳은 저장소 **Settings** → 맨 아래 **Danger Zone** → **Change visibility**예요.

## 9. 최종 점검표

- [ ] 원격 저장소에 푸시하고 Pull Request로 병합 ([Day 21](../day21/))
- [ ] 충돌 고치기, 키가 올라가면 새 키부터 ([Day 22](../day22/))
- [ ] 요청과 응답의 칸 읽기 ([Day 23](../day23/))
- [ ] 메서드와 상태 코드 읽기 ([Day 24](../day24/))
- [ ] 파이썬으로 GET과 POST, Gemini에 질문 ([Day 25](../day25/))
- [ ] `await`와 `gather`로 함께 기다리기 ([Day 26](../day26/))
- [ ] 시간 제한 · 재시도 · pytest ([Day 27](../day27/))
- [ ] 호출 · 검증 · 저장으로 나눈 CLI ([Day 28](../day28/))
- [ ] 오류 표와 테스트 열 개 ([자동 테스트](../extra_tests/))
- [ ] README와 다시 실행 확인, 제출 (오늘)

망설여지는 줄은 그날 영상을 다시 보면 돼요. Day 1~10과 11~20의 점검표는 [Day 10](../day10/)과 [Day 20](../day20/)에 있어요.

내 커밋이 몇 개 쌓였는지도 세어 보세요.

```
git log --oneline | wc -l
```

제 저장소는 `21`이었어요. 수는 저마다 달라요. PowerShell에는 `wc`가 없으니 `git rev-list --count HEAD`를 쓰세요(macOS도 돼요).

## 10. [추가] 다른 AI로 바꾸고 싶다면

`cli.py`(창구) → `client.py`(배달) → `models.py`(검수대) → `storage.py`(장부)로 자리를 나눠 뒀어요. 그래서 OpenAI나 Claude 같은 다른 AI로 바꿀 때는 **AI를 부르는 `client.py`와 키**(`.env`, `cli.py`에서 키 이름을 읽는 줄)만 바꾸면 돼요. 검증과 저장은 그대로예요. 이 저장소에 바꾼 코드는 넣지 않았어요.

## 11. 퀴즈

내 저장소를 다른 컴퓨터에서 `git clone` 했어요. 패키지까지 설치하고 바로 실행하면, 가장 먼저 무엇이 없다고 할까요?

1. README
2. `.env`(키)
3. 테스트 파일

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번**이에요. README와 테스트 파일은 커밋했으니 함께 내려와요. `.env`는 `.gitignore`가 막아서 올라간 적이 없어요.

```
GEMINI_API_KEY가 없어요. .env 파일을 확인하세요.
```

</details>

## 12. 마지막 미션

1. **`README.md`를 쓰고** Pull Request로 `main`에 병합하기
2. **새 폴더에 `git clone`** 해서 `10 passed`와 `--offline` 실행 확인하기
3. 내 README를 처음 보는 사람처럼 한 번 더 읽어 보기

정답 예시는 [`README_example.md`](README_example.md)와 [`fortune/`](fortune/)이에요. 새로 쓰는 코드가 없어 `mission_example.py`는 없어요.

이 저장소의 완성본으로 다시 실행해 보려면, 이 저장소를 내려받아 가상 환경을 켠 뒤 `extra_submit` 폴더에서 실행해요.

```
cd extra_submit
pip install -r requirements.txt
pytest fortune -q
python fortune/cli.py 코비 물병자리 --offline
```

## 막히면

| 메시지 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `has no upstream branch` | 새 브랜치의 첫 push에 `-u`를 안 썼어요 | `git push -u origin day30-submit` |
| `a branch named 'day30-submit' already exists` | 브랜치를 이미 만들었어요 | `-c`를 빼고 `git switch day30-submit` |
| `cannot delete branch 'day30-submit' used by worktree` | 지금 그 브랜치에 있어요 | `git switch main` 뒤에 다시 |
| 병합했는데 README가 옛 모습이에요 | 아직 pull을 안 했어요 | `git switch main` → `git pull` |
| `대상 경로가('check-30') 이미 있고 빈 디렉터리가 아닙니다` | 같은 이름의 폴더가 이미 있어요 | 다른 이름(`check-30-2`)으로 받거나 옛 확인 폴더를 지우고 다시 |
| `Repository not found` | 주소의 아이디가 `kobi` 그대로이거나, 비공개 저장소인데 다른 계정으로 로그인했어요 | **Code** 버튼에서 주소를 다시 복사하고 VS Code 터미널에서 다시 |
| `command not found: pytest` · `No module named 'httpx'` | 새 폴더에 가상 환경이나 패키지가 아직 없어요 | `(.venv)`를 확인하고 `pip install -r requirements.txt` |
| `no tests ran`이나 `file or directory not found: fortune` | 터미널이 `check-30` 맨 위 폴더가 아니에요 | `check-30`을 VS Code로 열고 새 터미널에서 다시 |
| `GEMINI_API_KEY가 없어요.` | 새 폴더에는 `.env`가 없어요(정상) | 진짜로 물어보려면 `.env.example`을 `.env`로 복사하고 내 키 넣기. 연습은 `--offline` |
| GitHub 파일 목록에 `.env`가 보여요 | 키가 올라갔어요 | 파일을 지우기 전에 [Day 22](../day22/) 순서대로 **새 키부터** |

## 파일

- [`README_example.md`](README_example.md): 오늘 쓴 설명서 전체(내 실습 폴더 맨 위에 `README.md`라는 이름으로 만들어요)
- [`requirements.txt`](requirements.txt): 재료 목록(패키지와 버전)
- [`.env.example`](.env.example): 필요한 키 이름만 적은 견본. 진짜 키는 없어요
- [`fortune/`](fortune/): 완성한 운세 CLI 전체. 코드는 extra_tests와 같아요
  - [`cli.py`](fortune/cli.py) 창구 · [`client.py`](fortune/client.py) 배달 · [`models.py`](fortune/models.py) 검수대 · [`storage.py`](fortune/storage.py) 장부
  - [`test_cli.py`](fortune/test_cli.py) · [`test_client.py`](fortune/test_client.py) · [`test_models.py`](fortune/test_models.py): 테스트 열 개
  - [`fixtures/fortune_sample.json`](fortune/fixtures/fortune_sample.json): `--offline`으로 읽는 견본 답
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`extra_submit_slides.pdf`](extra_submit_slides.pdf): 영상 슬라이드 22장(PDF)
- `.env`와 기록 폴더 `fortune/data`는 이 저장소에 **없어요**. 각자 내 컴퓨터에만 만들어요.

## 30일 완주, 축하해요

첫째 날 브라우저에 인사 한 줄을 찍던 우리가, AI에게 **묻고, 검증하고, 저장하고, 테스트하는** 프로그램을 GitHub에 올렸어요. 다음 걸음은 대화를 이어 가고, 내 문서를 읽혀 답하게 하고, 도구를 쓰게 하는 거예요. 이 길은 다음 과정 **LLM API 실전**에서 이어져요. 서른 날 동안 함께해 주셔서 고맙습니다.
