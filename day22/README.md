# Day 22 · 충돌 해결과 키 유출 대응

**2부 데이터와 협업**의 마지막 날이자 넷째 주 첫날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘은 Git을 쓰다 보면 꼭 만나는 두 가지 사고를 **미리 겪어 봐요**. 같은 줄을 서로 다르게 고쳐 생기는 **충돌**, 그리고 API 키가 커밋에 들어가는 **키 유출**이에요.

> ⚠ **진짜 키는 `.env` 말고 어떤 파일에도 적지 마세요.** 오늘 키 유출 연습은 **아무 글자나 적은 파일**로, **연습 브랜치에서만**, **push 없이** 해요. `.env`를 복사해서 쓰지도 마세요. 화면과 기록에 보이는 `AIzaSy-FAKE-0000-DEMO-KEY-1234`는 연습용 **가짜 키**예요.

## 0. 그림으로 먼저 — 다시, 운세 가게 사진관

| 사진관 | Git | 뜻 |
|---|---|---|
| 코비와 조수가 같은 간판 글귀를 서로 다르게 고쳐 옴 | **충돌** | 고장이 아니라 "어느 쪽으로 할지 정해 주세요"라는 질문 |
| 금고 열쇠가 찍힌 사진이 앨범에 꽂힘 | **키 유출** | 비밀 값이 커밋에 들어감 |
| 사진을 치우기 전에 자물쇠부터 바꿈 | **폐기가 먼저** | 사진을 빼도 앨범의 옛 장과 보관소의 사본에는 남으니까 |

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 누르고, 프롬프트 앞에 `(.venv)`가 보이는지 확인해요.
3. 오늘 폴더를 만들어요.

```
mkdir day22
```

시작하기 전에 `git status`가 깨끗한지, 지금 브랜치가 `main`인지 보면 더 좋아요.

## 2. .gitignore의 빈틈 — .env.bak

Day 20에 쓴 세 줄이 그대로예요. 어느 규칙 때문에 빠지는지는 `git check-ignore -v`로 물어봐요.

```
cat .gitignore
git check-ignore -v .env
```

```
.venv/
.env
__pycache__/
```

```
.gitignore:2:.env	.env
```

`.gitignore`의 **둘째 줄** 규칙 `.env` 때문에 빠진다는 뜻이에요.

이제 `.env`를 백업한다며 이름이 조금 다른 파일을 만들었다고 해 봐요. VS Code 탐색기에서 `AI-Dev-30` 맨 위에 **빈 파일** `.env.bak`을 만들어요. 진짜 키는 넣지 않아요.

```
git status
```

```
추적하지 않는 파일:
  (커밋할 사항에 포함하려면 "git add <파일>..."을 사용하십시오)
	.env.bak
```

이름이 조금만 달라도 Git은 처음 보는 파일로 여겨요. 이대로 `git add .`을 하면 키가 든 복사본이 커밋에 들어가요.

## 3. 두 줄 더하기 — .gitignore 다섯 줄

`.gitignore`를 열어 셋째 줄과 넷째 줄을 더해요. 이 폴더의 [`gitignore.txt`](gitignore.txt)와 같은 모양이에요.

```
.venv/
.env
.env.*
!.env.example
__pycache__/
```

| 기호 | 읽는 법 | 예 |
|---|---|---|
| 끝의 `/` | 폴더 | `.venv/` |
| `*` | 아무 글자나(`/`는 빼고) | `.env.*` → `.env.`으로 시작하는 파일 모두 |
| `!` | 예외. 앞에서 뺀 것을 다시 넣기 | `!.env.example` → 견본은 남에게 보여 줘야 하니까 |

예외 줄은 **빼는 줄 아래에** 써요.

## 4. 잘 막는지 확인하고 커밋

```
git check-ignore -v .env.bak
git check-ignore -v --no-index .env.example
```

```
.gitignore:3:.env.*	.env.bak
.gitignore:4:!.env.example	.env.example
```

읽는 순서는 **파일 이름 : 줄 번호 : 걸린 규칙 → 걸린 파일**이에요. `.env.example`은 `!` 규칙에 걸렸으니 **예외로 살아남은** 거예요. 이 파일은 이미 커밋돼 있어서 `--no-index`를 붙여야 보여요(안 붙이면 아무것도 안 나와요).

```
rm .env.bak
git add .gitignore
git commit -m ".gitignore: .env 로 시작하는 파일 모두 빼기"
```

```
[main f3a7f58] .gitignore: .env 로 시작하는 파일 모두 빼기
 1 file changed, 2 insertions(+)
```

> `cat`과 `rm`은 Windows PowerShell에서도 같은 이름으로 쓸 수 있어요. `f3a7f58` 같은 해시는 사람마다 달라요.

## 5. 일부러 충돌 만들기

`day22/slogan.txt`를 만들고 한 줄을 써요.

```
AI 오늘의 운세: 재미로 보는 한 줄 운세
```

```
git add day22/slogan.txt
git commit -m "슬로건 추가"
git switch -c lab-kobi
```

연습 브랜치 `lab-kobi`에서 **같은 줄**을 고치고 저장해요.

```
AI 오늘의 운세: 코비가 뽑아 주는 한 줄 운세
```

```
git commit -am "슬로건: 코비가 뽑아 주는"
git switch main
```

`-am`의 `a`는 **이미 추적 중인 파일**의 수정을 `add`까지 한 번에 해 줘요(새 파일은 안 돼요). `main`으로 돌아오면 `slogan.txt`는 아직 처음 그대로예요. 이번엔 `main`에서 **같은 줄**을 다르게 고쳐요.

```
AI 오늘의 운세: 별자리로 보는 한 줄 운세
```

```
git commit -am "슬로건: 별자리로 보는"
git merge lab-kobi
```

```
자동 병합: day22/slogan.txt
충돌 (내용): day22/slogan.txt에 병합 충돌
자동 병합이 실패했습니다. 충돌을 바로잡고 결과물을 커밋하십시오.
```

**맨 아래 줄부터** 읽어요. 자동 병합이 실패했으니 바로잡고 커밋하라는 말이고, 그 윗줄은 **어느 파일인지** 알려 줘요. 이 메시지가 나왔으면 성공이에요.

## 6. 충돌 표시 읽기

```
git status
```

```
병합하지 않은 경로:
  (해결했다고 표시하려면 "git add <파일>..."을 사용하십시오)
	양쪽에서 수정:  day22/slogan.txt
```

`slogan.txt`를 열면 한 줄이 다섯 줄이 돼 있어요.

```
<<<<<<< HEAD
AI 오늘의 운세: 별자리로 보는 한 줄 운세
=======
AI 오늘의 운세: 코비가 뽑아 주는 한 줄 운세
>>>>>>> lab-kobi
```

| 표시 | 뜻 |
|---|---|
| `<<<<<<< HEAD` | 이 아래가 **지금 내가 있는 브랜치**(`main`)의 줄 |
| `=======` | 칸막이 |
| `>>>>>>> lab-kobi` | 이 위가 **가져오려던 브랜치**(`lab-kobi`)의 줄 |

## 7. 정하고, 고치고, 커밋하기

어느 쪽을 살릴지 **내가 정해요**. 오늘은 두 뜻을 합쳐 한 줄로 만들고, **표시 세 줄을 모두 지워요**([`slogan.txt`](slogan.txt)).

```
AI 오늘의 운세: 코비가 별자리로 뽑아 주는 한 줄 운세
```

VS Code에서는 충돌 자리 위에 버튼이 보여요.

| 영어 화면 | 한국어 화면 | 남는 것 |
|---|---|---|
| Accept Current Change | 현재 변경 사항 수락 | `main` 쪽만 |
| Accept Incoming Change | 수신 변경 사항 수락 | 가져오는 쪽만 |
| Accept Both Changes | 두 변경 사항 모두 수락 | 두 줄 다(위아래로) |

그만두고 싶으면 `git merge --abort`로 병합 전으로 돌아가요. 병합을 시작하기 전에 커밋해 두면 안심이에요.

```
git add day22/slogan.txt
git status
git commit -m "슬로건 충돌 해결: 두 뜻을 합침"
git log --oneline --graph -5
```

```
모든 충돌을 바로잡았지만 아직 병합하는 중입니다.
  (병합을 마무리하려면 "git commit"을 사용하십시오)
```

```
*   0eebfda (HEAD -> main) 슬로건 충돌 해결: 두 뜻을 합침
|\
| * aab0d44 (lab-kobi) 슬로건: 코비가 뽑아 주는
* | f3abfdc 슬로건: 별자리로 보는
|/
* 30effde 슬로건 추가
* f3a7f58 .gitignore: .env 로 시작하는 파일 모두 빼기
```

`슬로건 추가`에서 두 갈래로 갈라진 선이 맨 위 커밋에서 다시 만나요. 두 수정이 모두 앨범에 남았어요.

```
git branch -d lab-kobi
```

**표시 읽기 → 고치기 → add → commit.** 충돌 해결의 네 박자예요.

## 8. 키 유출 연습 — 가짜 글자로, 연습 브랜치에서만

> ⚠ 이 연습에서 **진짜 키를 적지 마세요.** 아무 글자나 적으면 돼요. 그리고 `lab-leak` 브랜치는 **push하지 않아요.**

```
git switch -c lab-leak
```

`day22/key_backup.txt`를 만들고 아무 글자나 한 줄 적어요(예: `연습용 가짜 글자`). 습관대로 `git add .`을 하면 그대로 커밋에 들어가요.

```
git add .
git commit -m "Day 22 연습"
```

```
[lab-leak 264534e] Day 22 연습
 1 file changed, 1 insertion(+)
 create mode 100644 day22/key_backup.txt
```

이름이 `.env`로 시작하지 않아서 `.gitignore`가 못 막았어요. 그래서 키를 따로 적어 두는 파일은 **처음부터 만들지 않는 것**이 가장 좋아요.

## 9. 진짜로 키가 올라갔다면 — 할 일 세 가지, 이 순서로

| 순서 | 할 일 | 자세히 |
|---|---|---|
| **1** | **키부터 바꾸기(폐기)** | Google AI Studio에서 새 키 만들기 → `.env`를 새 키로 → 잘 되는지 확인 → 옛 키 끄거나 지우기 |
| 2 | 사용량 확인 | 내가 쓰지 않은 요청이 있는지 보기 |
| 3 | 저장소에서 파일 빼기 | `git rm --cached` → `commit` |

옛 키를 끄거나 지우는 일은 Google 문서에 Google Cloud 콘솔에서 하는 것으로 안내돼 있어요. 새 키가 잘 되는지 먼저 확인한 뒤에 해요.

**폐기**는 그 키를 더는 못 쓰게 만드는 거예요. 잃어버린 카드를 정지하는 것과 같아요. 파일을 먼저 치우는 동안에도 옛 키는 살아 있으니, 키부터예요.

## 10. 저장소에서 빼기, 그래도 옛 커밋에는 남는다

연습 브랜치에서 3번만 해 봐요.

```
git rm --cached day22/key_backup.txt
rm day22/key_backup.txt
git commit -m "키 백업 파일을 저장소에서 뺌"
git ls-files day22
```

```
day22/slogan.txt
```

- 이미 커밋된 파일은 `.gitignore`에 적어도 **계속 추적돼요.** 그래서 `git rm --cached`가 필요해요.
- `--cached`는 추적에서만 빼고 **내 폴더의 파일은 남긴다**는 뜻이에요. 쓸모없는 복사본이라 파일도 `rm`으로 지웠어요.
- `git ls-files`는 추적 중인 파일 목록이에요.

이제 안전할까요? 바로 앞 커밋(`HEAD~1`)의 그 파일을 열어 봐요.

```
git show HEAD~1:day22/key_backup.txt
```

```
GEMINI_API_KEY=AIzaSy-FAKE-0000-DEMO-KEY-1234
```

그대로 나와요(강의에서는 가짜 키를 적었어요). 빼는 커밋은 **다음 사진부터** 뺄 뿐, 옛 사진은 앨범에 남아요. push까지 했다면 남이 받아 간 사본과 GitHub의 옛 화면에도 남을 수 있어요. GitHub 문서도 비밀 값은 **먼저 폐기하거나 교체**하라고 하고, 그러고 나면 보통 이력을 다시 쓸 필요는 없다고 해요. Google이 유출된 키를 미리 막기도 하지만, 믿고 기다리지 마세요.

> **[추가]** 이력 다시 쓰기는 오늘 다루지 않아요. 키가 아니라 폐기할 수 없는 자료(개인정보 등)가 올라갔을 때 필요한 방법이에요. 궁금하면 GitHub 문서 [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)를 보세요.

## 11. 일부러 틀려 보기 — 연습 브랜치 버리기

```
git switch main
git branch -d lab-leak
```

```
error: the branch 'lab-leak' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D lab-leak'
hint: Disable this message with "git config set advice.forceDeleteBranch false"
```

맨 아래 줄은 이 안내를 끄는 법이라 넘어가고, **그 윗줄이 힌트**예요.

| 옵션 | 뜻 |
|---|---|
| `-d` | **병합된** 브랜치만 지워요(안전장치) |
| `-D` | 병합 여부와 상관없이 지워요 |

버릴 브랜치가 맞으니 `-D`로 지우고, `main`만 push해요.

```
git branch -D lab-leak
git push
git status
```

```
커밋할 사항 없음, 작업 폴더 깨끗함
```

`lab-leak`은 push한 적이 없으니 연습 파일은 GitHub에 가지 않았어요.

## 12. 퀴즈

`.env` 복사본을 실수로 커밋하고 **push까지** 했어요. 가장 먼저 할 일은 무엇일까요?

1. `.gitignore`에 적는다
2. 그 커밋을 지운다
3. 키를 폐기하고 새로 발급받는다

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**3번, 키를 폐기하고 새로 발급받는다**예요. `.gitignore`는 이미 커밋된 파일을 막지 못하고, 커밋을 지워도 사본은 남을 수 있어요. 10장에서 파일을 뺀 뒤에도 `git show`로 옛 커밋에서 한 줄이 그대로 나왔죠. 그래서 키부터예요.

</details>

## 13. 오늘의 미션

1. **`.gitignore`에 두 줄**(`.env.*`, `!.env.example`)을 더하고, `git check-ignore -v .env.bak`으로 걸리는지 확인하기
2. 연습 브랜치에서 **같은 줄을 다르게 고쳐 충돌을 내고**, 표시 세 줄을 읽고 해결하기
3. **내 키가 올라갔다면 할 일 세 가지**를 `day20/notes.md`에 내 말로 적고, 커밋한 뒤 push하기. 영상 댓글에 **`Day 22 완료`** 남기기

`notes.md`에는 **할 일만** 적어요. 키 값은 절대 적지 않아요.

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

- `.gitignore` 다섯 줄: [`gitignore.txt`](gitignore.txt)
- 충돌을 해결한 한 줄: [`slogan.txt`](slogan.txt)
- 할 일 세 가지를 적은 `day20/notes.md`: [`notes.md`](notes.md)
- 명령과 실제 출력 전체: [`run_log.txt`](run_log.txt)

```
git check-ignore -v .env.bak
git add .gitignore
git commit -m ".gitignore: .env 로 시작하는 파일 모두 빼기"
git add day20/notes.md
git commit -m "키가 올라갔을 때 할 일 정리"
git push
```

`.gitignore:3:.env.*`가 보이고, `git log --oneline --graph`에서 두 갈래가 다시 만나면 성공이에요. `check-ignore`는 `.env.bak` 파일이 실제로 없어도 이름만으로 확인할 수 있어요.

</details>

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `git merge`를 했는데 충돌 없이 `Fast-forward`가 나와요 | `main`에서는 같은 줄을 고쳐 커밋하지 않았어요 | 연습 브랜치와 `main` **양쪽에서 같은 줄**을 다르게 고쳐 커밋한 뒤 다시 merge |
| `이미 업데이트 상태입니다` (`Already up to date.`) | 연습 브랜치에서 커밋을 안 했거나 이미 병합했어요 | `git log --oneline --graph --all -5`로 확인 |
| `병합하지 않은 파일이 있으므로, 커밋할 수 없습니다` | 고쳤지만 `git add`를 안 했어요 | `git add day22/slogan.txt` 뒤 커밋 |
| `fatal: cannot switch branch while merging` | 병합 중에 브랜치를 옮기려고 했어요 | 충돌을 끝까지 해결해 커밋하거나 `git merge --abort` |
| 커밋했는데 파일에 `<<<<<<<`가 남아 있어요 | 표시를 지우지 않고 `add`했어요. Git은 막아 주지 않아요 | 표시 세 줄을 지우고 다시 add · commit. 커밋 전에 파일을 한 번 더 열어 보기 |
| `git check-ignore`가 아무것도 안 보여 줘요 | 걸리는 규칙이 없거나, 이미 커밋된 파일이에요 | 철자 확인. 이미 커밋된 파일은 `--no-index` 붙이기 |
| `.gitignore`에 적었는데 계속 추적돼요 | 이미 커밋된 파일이에요 | `git rm --cached 파일` 뒤 커밋 |
| `not fully merged` | 병합하지 않은 브랜치를 `-d`로 지우려고 했어요 | 정말 버릴 브랜치면 `-D` |
| 메시지가 영어예요 | Git 언어 설정이 달라요(정상) | `CONFLICT (content)` = 충돌 (내용), `both modified` = 양쪽에서 수정 |
| **진짜 키를 적어서 커밋했어요** | push를 했든 안 했든 | 9장 순서대로 **키부터 바꾸기** |

## 파일

- [`gitignore.txt`](gitignore.txt): `.gitignore` 다섯 줄(실습 폴더 맨 위의 `.gitignore`와 같은 내용)
- [`slogan.txt`](slogan.txt): 충돌을 해결한 뒤의 한 줄
- [`notes.md`](notes.md): 미션 ③ 예시(`day20/notes.md`에 이어 적은 모양)
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day22_slides.pdf`](day22_slides.pdf): 영상 슬라이드 21장(PDF)

`key_backup.txt`는 키를 적어 두는 나쁜 예라서 이 폴더에 넣지 않았어요.

## 내일 · Day 23

2부 **데이터와 협업**이 끝났어요. 내일부터 3부 **HTTP와 API**예요. 첫 시간은 요청과 응답으로 주고받는 편지, HTTP. 브라우저 개발자 도구로 요청을 직접 들여다봐요.
