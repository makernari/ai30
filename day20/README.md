# Day 20 · Git 시작: 변경을 기록하는 세 단계 · 중간 점검 ②

**2부 데이터와 협업** 다섯째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 만들 것은 **운세 프로젝트 실습 폴더 전체를 Git 저장소로** 바꾸는 거예요. Day 1에 "Git은 작업 일기장"이라고 했죠. 오늘 드디어 그 일기장을 펼쳐요. 그리고 오늘은 Day 11~19를 되짚는 **중간 점검 ②** 날이에요(맨 아래 점검표).

> 화면과 기록의 이름·이메일 `kobi`, `kobi@example.com`은 **예시**예요. 여러분은 꼭 내 이름과 이메일로 설정하세요.

## 0. 그림으로 먼저 — 운세 가게 사진관

| 사진관 | Git | 하는 일 |
|---|---|---|
| 작업대 | **작업 폴더** | 운세 쪽지와 부적을 마음대로 만들고 고쳐요 |
| 촬영대 | **스테이징 영역** | 기록해 둘 것만 골라 올려요 → `git add` |
| 셔터 · 앨범 | **커밋** | 날짜와 메모를 붙여 앨범에 꽂아요 → `git commit` |
| 앨범 넘겨 보기 | **로그** | 언제 무엇이 바뀌었는지 봐요 → `git log` |

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day20
```

## 2. 처음 한 번만 — git --version · git config

Day 2에 설치를 확인했던 그 명령으로 Git 버전을 봐요.

```
git --version
```

```
git version 2.53.0
```

다음은 **이 컴퓨터에서 처음 한 번만** 하는 설정이에요. 이름과 이메일은 사진 뒷면의 서명처럼 **모든 커밋에 남아요**. 따옴표 안을 내 것으로 바꿔 입력하세요.

```
git config --global user.name "kobi"
git config --global user.email "kobi@example.com"
git config --global init.defaultBranch main
git config --global --list
```

```
user.name=kobi
user.email=kobi@example.com
init.defaultbranch=main
```

마지막 줄은 기본 브랜치 이름을 `main`으로 정해요. 브랜치는 Day 21에 배워요.

## 3. 저장소 만들기 — git init

`day20` 폴더가 아니라 **`AI-Dev-30` 맨 위 폴더**에서 입력해요. 터미널 프롬프트가 `AI-Dev-30 %`(Windows는 `AI-Dev-30>`)로 끝나는지 먼저 보세요.

```
git init
```

```
.../AI-Dev-30/.git/ 안의 빈 깃 저장소를 다시 초기화했습니다
```

- 처음 만들 때도 "다시"가 붙는데, Git 한국어 번역 문구라서 그래요. 영어 설정이면 `Initialized empty Git repository in ...`으로 나와요.
- 이때 숨은 폴더 `.git`이 생겨요. 앨범을 넣어 두는 서랍이에요. **손으로 고치거나 지우지 마세요.** 앨범이 통째로 사라져요.
- 저장소는 기록을 함께 보관하는 폴더예요. 이 운세 프로젝트도, GitHub의 남의 프로젝트도 모두 저장소예요.

## 4. 커밋 전에 꼭 — .gitignore

`AI-Dev-30` 맨 위에 `.gitignore` 파일을 만들고 세 줄을 써요. 이 폴더의 [`gitignore.txt`](gitignore.txt)와 같아요(파일 이름은 점으로 시작하는 `.gitignore`로).

```
.venv/
.env
__pycache__/
```

| 줄 | 무엇 | 왜 빼나 |
|---|---|---|
| `.venv/` | 가상 환경 폴더 | 큰 도구 상자 · 언제든 다시 만들 수 있어요 |
| `.env` | 어제 만든 키 파일 | 숨긴 열쇠 · **앨범에 찍히면 안 돼요** |
| `__pycache__/` | 파이썬이 혼자 만드는 임시 파일 | 기록할 필요가 없어요 |

여기 적은 것은 Git이 못 본 척해요. 자세한 규칙은 Day 22에 배워요.

## 5. 지금 상태 묻기 — git status

가장 많이 칠 명령이에요.

```
git status
```

```
현재 브랜치 main

아직 커밋이 없습니다

추적하지 않는 파일:
  (커밋할 사항에 포함하려면 "git add <파일>..."을 사용하십시오)
	.env.example
	.gitignore
	day02/
	day03/
	...
	day19/
	requirements.txt

커밋할 사항을 추가하지 않았지만 추적하지 않는 파일이 있습니다 (추적하려면 "git
add"를 사용하십시오)
```

(가운데 `day04/` ~ `day18/`은 줄였어요. 전체는 [`run_log.txt`](run_log.txt))

- **추적하지 않는 파일** = 아직 앨범에 찍힌 적이 없는 파일이에요.
- 목록에 **`.env`와 `.venv/`가 없죠.** `.gitignore`가 제대로 일한다는 증거예요. 보이면 커밋하지 말고 `.gitignore` 철자부터 살펴보세요.

## 6. 촬영대에 올리기 — git add

첫 사진에는 `.gitignore` 하나만 담아요.

```
git add .gitignore
git status
```

```
현재 브랜치 main

아직 커밋이 없습니다

커밋할 변경 사항:
  (스테이지 해제하려면 "git rm --cached <파일>..."을 사용하십시오)
	새 파일:       .gitignore

추적하지 않는 파일:
  (커밋할 사항에 포함하려면 "git add <파일>..."을 사용하십시오)
	.env.example
	day02/
	...
```

**커밋할 변경 사항**(초록) = 촬영대 위, **추적하지 않는 파일**(빨강) = 아직 작업대예요. 사진 한 장에 이야기 하나만 담아야 나중에 앨범을 보기 쉬워요.

## 7. 셔터 누르기 — git commit -m

```
git commit -m "첫 커밋: .gitignore 추가"
```

```
[main (최상위-커밋) 3a746da] 첫 커밋: .gitignore 추가
 1 file changed, 3 insertions(+)
 create mode 100644 .gitignore
```

- `-m`은 메시지라는 뜻이에요. 따옴표 안에 써요.
- `3a746da` 같은 일곱 글자가 **해시**, 사진마다 붙는 고유 번호예요. **실행할 때마다 달라요**(영상 화면과도 달라요).
- 메시지는 미래의 내가 읽을 메모예요. `운세 함수 추가`, `별자리 입력 오류 수정`처럼 짧고 분명하게. `수정` 한 단어는 나중에 도움이 안 돼요.

## 8. 나머지 한꺼번에 — git add . · git log

```
git add .
git commit -m "Day 2~19 실습 코드"
git log --oneline
```

```
[main 9556a55] Day 2~19 실습 코드
 123 files changed, 876 insertions(+)
 create mode 100644 .env.example
 create mode 100644 day02/hello.py
 ...
 create mode 100644 requirements.txt
```

```
9556a55 Day 2~19 실습 코드
3a746da 첫 커밋: .gitignore 추가
```

- `git add .`의 점은 **지금 폴더 아래 바뀐 것 모두**예요.
- 파일 개수(`123 files`)는 여러분 실습 폴더에 따라 달라요.
- `git log --oneline`은 커밋을 한 줄에 하나씩, **맨 위가 가장 최근**이에요.
- Windows에서는 줄바꿈(LF/CRLF) 경고가 보일 수 있는데 괜찮아요.

## 9. 매일 할 한 바퀴 — day20/notes.md

`day20` 폴더에 `notes.md`를 만들고 두 줄을 써요. `.md`는 간단한 문서 형식이에요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```markdown
# AI 오늘의 운세 만들기 기록

- Day 20: Git 저장소 시작
```

```
git status
git add day20/notes.md
git commit -m "Day 20 기록 시작"
```

```
현재 브랜치 main
추적하지 않는 파일:
  (커밋할 사항에 포함하려면 "git add <파일>..."을 사용하십시오)
	day20/
...
[main 84dfc54] Day 20 기록 시작
 1 file changed, 3 insertions(+)
 create mode 100644 day20/notes.md
```

**고치기 → status로 보기 → add로 고르기 → commit으로 찍기.** 이 네 박자가 매일 반복돼요.

## 10. 일부러 틀려 보기 — add를 빼먹으면?

`notes.md`에 한 줄을 더 쓰고 **저장만** 해요([`notes2.md`](notes2.md)와 같은 모양).

```markdown
- 다음: GitHub에 올리기(Day 21)
```

```
git status
```

```
현재 브랜치 main
커밋하도록 정하지 않은 변경 사항:
  (무엇을 커밋할지 바꾸려면 "git add <파일>..."을 사용하십시오)
  (use "git restore <file>..." to discard changes in working directory)
	수정함:        day20/notes.md

커밋할 변경 사항을 추가하지 않았습니다 ("git add" 및/또는 "git commit -a"를
사용하십시오)
```

맨 아래 줄부터 읽어요. **커밋할 변경 사항을 아직 추가하지 않았다**는 안내예요. 여기서 `add`를 빼먹고 커밋하면 이 한 줄은 사진에 찍히지 않아요. 에러가 없어서 더 헷갈려요.

무엇이 바뀌었는지는 `git diff`로 봐요.

```
git diff
```

```
diff --git a/day20/notes.md b/day20/notes.md
index f122797..f9b0c6f 100644
--- a/day20/notes.md
+++ b/day20/notes.md
@@ -1,3 +1,4 @@
 # AI 오늘의 운세 만들기 기록
 
 - Day 20: Git 저장소 시작
+- 다음: GitHub에 올리기(Day 21)
```

| 명령 | 알려 주는 것 |
|---|---|
| `git status` | **어느 파일**이 바뀌었나 (`수정함: day20/notes.md`) |
| `git diff` | **어느 줄**이 바뀌었나 (초록 `+` 새로 쓴 줄 · 빨강 `-` 지운 줄) |

## 11. 같은 정보, 다른 화면 — VS Code 소스 제어

왼쪽 막대의 **갈래 모양 아이콘**(소스 제어)을 누르면 `notes.md` 옆에 수정됐다는 **M**이 보여요. 파일을 누르면 전과 후를 나란히 보여 줘요. 파일 옆 **+** 버튼이 `add`, 메시지 칸과 **Commit** 버튼이 `commit`이에요. 이 강의는 터미널 명령을 기본으로 해요.

```
git add .
git commit -m "다음 할 일 추가"
git log --oneline
```

```
[main ffda254] 다음 할 일 추가
 1 file changed, 1 insertion(+)
```

```
ffda254 다음 할 일 추가
84dfc54 Day 20 기록 시작
9556a55 Day 2~19 실습 코드
3a746da 첫 커밋: .gitignore 추가
```

커밋이 네 줄로 늘었어요. 오늘 만든 저장소가 마지막에 완성할 **AI 오늘의 운세 CLI의 앨범**이에요. 앞으로 부품을 만들 때마다 커밋으로 남기면, 코드가 망가져도 어제의 사진으로 돌아갈 수 있어요.

## 12. 퀴즈

`notes.md`를 고치고 `git add`까지만 했어요. 고친 내용은 지금 어디에 있을까요?

1. 작업 폴더에만
2. 스테이징 영역
3. 커밋(앨범)

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번, 스테이징 영역**이에요. 촬영대에 올렸지만 셔터는 안 누른 상태예요. `add` 뒤에 `git status`를 보면 **커밋할 변경 사항** 칸에 나와요.

```
현재 브랜치 main
커밋할 변경 사항:
  (use "git restore --staged <file>..." to unstage)
	수정함:        day20/notes.md
```

커밋을 해야 `git log`에 한 줄이 생겨요.

</details>

## 13. 오늘의 미션

1. **내 이름과 이메일로** `git config`를 설정하고, **`.gitignore`를 먼저 커밋**한 뒤 실습 폴더 전체를 커밋하기
2. `notes.md`에 오늘 배운 것 한 줄을 쓰고, **`git status` · `git diff`로 확인**한 뒤 `add`하고 `commit`하기
3. **`git log --oneline`**으로 내 앨범을 확인하기. 영상 댓글에 **`Day 20 완료`**와 함께, 아래 점검표에서 막힌 줄이 있었다면 그 번호도 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

- `.gitignore` 세 줄: [`gitignore.txt`](gitignore.txt)
- 첫 커밋 뒤 `notes.md`: [`notes.md`](notes.md) · 한 줄 더한 뒤: [`notes2.md`](notes2.md)
- 명령과 실제 출력 전체: [`run_log.txt`](run_log.txt)

```
git config --global user.name "내 이름"
git config --global user.email "내 이메일"
git init
git add .gitignore
git commit -m "첫 커밋: .gitignore 추가"
git add .
git commit -m "Day 2~19 실습 코드"
git status
git diff
git add day20/notes.md
git commit -m "Day 20 기록 시작"
git log --oneline
```

마지막 `git log --oneline`에 커밋이 두 줄 이상 보이고, `git status`에 `.env`가 한 번도 안 보였으면 성공이에요. 해시와 파일 개수는 여러분 것과 달라도 괜찮아요.

</details>

## 14. 중간 점검 ② — 여기까지 꼭 되는 것

Day 1에 "Day 10과 Day 20에는 중간 점검"이라고 약속했죠. 오늘로 서른 날 중 스무 날, **3분의 2 지점**이에요. Day 23부터 HTTP와 API 호출로 넘어가면, 지난 열흘의 함수 · 예외 처리 · 검증 · 파일 저장이 모두 함께 쓰여요. 열 줄을 하나씩 읽으면서 **바로 할 수 있으면 체크**하세요.

**점검표 ① Day 11~15**

- [ ] 1. `def`로 함수 만들고 `return`으로 돌려받기 — [Day 11](../day11/)
- [ ] 2. 내 모듈 `import` · `pip install` · `requirements.txt` — [Day 12](../day12/)
- [ ] 3. 에러 맨 아래 줄부터 읽기 · `try` · `except` · `raise` — [Day 13](../day13/)
- [ ] 4. 클래스 · `__init__` · `@dataclass` — [Day 14](../day14/)
- [ ] 5. Pydantic 모델로 바깥 데이터 검증 — [Day 15](../day15/)

**점검표 ② Day 16~20**

- [ ] 6. `pathlib` `Path` · `with open` · `encoding="utf-8"` — [Day 16](../day16/)
- [ ] 7. `json.dumps` · `json.loads` · 파일 저장 — [Day 17](../day17/)
- [ ] 8. csv 한 행씩 검증 · 잘못된 행 따로 모으기 — [Day 18](../day18/)
- [ ] 9. `.env`에서 키 읽기 · `.env.example` — [Day 19](../day19/)
- [ ] 10. `git status` · `add` · `commit` · `log` — 오늘

**막혔을 때 따라잡기 세 가지**

1. **그 날 영상 다시 보기**: 설명란 목차를 누르면 필요한 장면으로 바로 가요.
2. **이 저장소의 그 날 폴더**(`dayNN`)를 열어, 정답 코드와 실제 실행 기록(`run_log.txt`)을 내 결과와 한 줄씩 비교해요.
3. **Day 20 영상의 고정 댓글**에 `Day N 어디서 막힘`을 남겨요. 미리 만든 강의라 바로 고칠 수는 없지만, 모인 의견은 보충 영상으로 답할게요. 같은 곳에서 막힌 분 댓글에 먼저 답을 달아 주시면 더 좋아요.

따라잡은 코드는 이제 **커밋으로 남기세요**. 오늘부터는 그게 내 앨범의 한 장이 돼요.

## 막히면

Git 메시지는 에러가 아니어도 **맨 아랫줄**에 다음 할 일을 알려 줘요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `git: command not found` (Windows는 `git`을 인식할 수 없다는 메시지) | Git이 설치되지 않았거나 터미널이 옛날 창이에요 | Day 2 설치를 다시 확인하고 VS Code를 다시 열기 |
| `fatal: not a git repository` | `git init`을 안 했거나, 저장소 밖 폴더에서 실행했어요 | 터미널이 `AI-Dev-30` 맨 위인지 확인하고 `git init` |
| `Author identity unknown` · `Please tell me who you are` | 이름·이메일 설정을 안 했어요 | 2장의 `git config --global user.name` · `user.email` |
| `status`에 `.env`나 `.venv/`가 보여요 | `.gitignore` 철자·위치가 틀렸어요 | 파일 이름이 정확히 `.gitignore`인지(`.txt`가 붙지 않았는지), `AI-Dev-30` 맨 위에 있는지 확인. **커밋하기 전에** 고치기 |
| `커밋할 변경 사항을 추가하지 않았습니다` · `수정함:` | 고쳤지만 `add`를 안 했어요 | `git add 파일` 뒤 커밋 |
| `nothing to commit, working tree clean` (한국어 설정이면 같은 뜻의 한국어 문장) | 바뀐 게 없거나 이미 커밋했어요(정상) | `git log --oneline`으로 확인 |
| `git log` 화면에서 안 빠져나와요 | 길어서 페이지 보기(`:` 또는 `(END)`)가 열렸어요 | `q`를 누르기 |
| `LF will be replaced by CRLF` (Windows) | 줄바꿈 모양을 알려 주는 경고예요 | 그대로 두어도 괜찮아요 |
| 해시가 영상과 달라요 | 해시는 커밋마다 새로 만들어져요(정상) | 메시지와 순서가 같으면 성공 |

## 파일

- [`gitignore.txt`](gitignore.txt): `.gitignore` 세 줄(실습 폴더 맨 위에 `.gitignore`라는 이름으로 만들어요)
- [`notes.md`](notes.md): 오늘의 따라 하기 기록 파일(첫 커밋 때 모양)
- [`notes2.md`](notes2.md): 한 줄을 더한 뒤 모양(일부러 틀려 보기 · `git diff`)
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록(미션 정답 예시를 겸해요)
- [`day20_slides.pdf`](day20_slides.pdf): 영상 슬라이드 22장(PDF)

## 내일 · Day 21

오늘 만든 앨범을 **GitHub에 올려요**. 내 저장소를 만들고, 브랜치와 Pull Request를 한 번 해 봐요. 3분의 2 완주, 축하해요!
