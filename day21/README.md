# Day 21 · GitHub에 올리기: 브랜치와 Pull Request

**2부 데이터와 협업** 여섯째 날이자 **셋째 주 완주** 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 어제 만든 앨범(Git 저장소)은 아직 내 컴퓨터에만 있어요. 오늘 만들 것은 **GitHub의 내 저장소**예요. 거기서 Pull Request도 한 번 해 봐요.

> 화면과 기록의 계정 이름 `kobi`는 **예시**예요. 주소의 `kobi` 자리에는 꼭 내 GitHub 아이디를 쓰세요.

## 0. 그림으로 먼저 — 마을 광장의 앨범 보관소

| 그림 | Git · GitHub | 하는 일 |
|---|---|---|
| 가게 앨범 | **내 컴퓨터의 저장소** | 어제 만든 앨범 |
| 광장의 앨범 보관소 | **GitHub의 원격 저장소** | 인터넷에 있는 같은 앨범 |
| 새 사진을 보관소로 보내기 | **push** | 내 커밋을 GitHub로 |
| 얇은 시안 앨범 | **브랜치** | 본 앨범(`main`)을 건드리지 않고 따로 꽂아 보기 |
| 시안 앨범에 붙인 요청 쪽지 | **Pull Request** | "이 시안을 본 앨범에 넣어 주세요" |
| 본 앨범에 합치기 | **병합**(머지, merge) | 살펴본 뒤 `main`에 합치기 |
| 보관소의 새 사진 가져오기 | **pull** | GitHub의 새 커밋을 내 컴퓨터로 |

## 1. 시작 순서 — 오늘은 day21 폴더를 만들지 않아요

오늘 쓸 파일은 맨 위 폴더의 `README.md`와 어제의 `day20/notes.md`뿐이에요.

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이는지 확인해요.
3. 작업 폴더가 깨끗한지 봐요.

```
git status
```

```
현재 브랜치 main
커밋할 사항 없음, 작업 폴더 깨끗함
```

깨끗하지 않다면 어제 배운 대로 `git add` · `git commit`부터 하고 오세요.

## 2. GitHub에 새 저장소 만들기

1. 계정이 없다면 [github.com](https://github.com)에서 **Sign up**(가입)을 누르고 이메일, 비밀번호, 사용자 이름을 정해요. 이 사용자 이름이 내 아이디예요.
2. 로그인한 뒤 오른쪽 위 **+** 아이콘 → **New repository**(새 저장소)를 눌러요.
3. 아래처럼 정하고 **Create repository**(저장소 만들기)를 눌러요.

| 칸 | 고를 것 | 왜 |
|---|---|---|
| Repository name | `ai-dev-30` | 영문자 · 숫자 · `.` `-` `_`만 쓸 수 있어요 |
| Choose visibility | **Private** (나만 보기) | 비공개로 둬도 Day 30에 서비스를 공개하는 데 문제없어요 |
| Add README | **Off** | 내 컴퓨터에 기록이 이미 있어서 비워 둬요 |
| Add .gitignore | **No .gitignore** | 어제 만든 것이 이미 있어요 |
| Add license | **No license** | 비워 둬요 |
| Choose hash algorithm | 기본값(SHA-1) 그대로 | 처음 보는 칸은 그대로 두면 돼요 |

GitHub 문서도 이미 있는 코드를 올릴 때는 오류를 피하려면 README · license · gitignore를 넣지 말라고 안내해요. 화면의 버튼 이름과 위치는 바뀔 수 있어요.

## 3. 보관소 주소 알려 주기 — git remote

빈 저장소 화면에서 주소(HTTPS)를 복사해 붙여 넣어요.

```
git remote add origin https://github.com/kobi/ai-dev-30.git
git remote -v
```

```
origin	https://github.com/kobi/ai-dev-30.git (fetch)
origin	https://github.com/kobi/ai-dev-30.git (push)
```

- `remote`는 원격(인터넷에 있는), `origin`은 이 주소에 붙이는 **별명**이에요.
- 주소는 `github.com` / 내 아이디 / 저장소 이름`.git`이에요. **`kobi` 자리에 내 아이디**를 쓰세요.
- `(fetch)`는 가져올 주소, `(push)`는 보낼 주소예요.

## 4. 첫 push — git push -u origin main

```
git push -u origin main
```

```
...
To https://github.com/kobi/ai-dev-30.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

(가운데 진행 줄은 줄였어요. 전체는 [`run_log.txt`](run_log.txt))

- `origin`의 `main` 브랜치로 내 커밋을 보내라는 뜻이에요.
- `-u`는 **이 브랜치의 짝을 정해 두는** 옵션이에요. 다음부터는 `git push`만 써도 돼요.
- VS Code 터미널에서 처음 push하면 로그인하라고 물어요. 브라우저에서 GitHub 로그인을 한 번 하고 돌아오세요. Windows는 Git과 함께 설치된 도구가 로그인 창을 띄워요.
- `* [new branch] main -> main`이 나오면 성공이에요. GitHub 페이지를 새로 고치면 폴더와 커밋이 보여요.

> **꼭 확인하세요.** GitHub 페이지의 파일 목록에 **`.env`가 없어야** 해요. `.env.example`은 있어도 괜찮아요. `.env`가 보인다면 파일을 지우는 것보다 **키를 폐기하고 새로 받는 것이 먼저**예요. 자세한 연습은 Day 22에 해요.

## 5. 커밋과 push는 달라요

`day20/notes.md`에 한 줄을 더하고([`notes.md`](notes.md)와 같은 모양) 커밋까지만 해 봐요.

```markdown
- Day 21: GitHub에 올리고 첫 Pull Request
```

```
git add day20/notes.md
git commit -m "Day 21 기록 추가"
git status
```

```
현재 브랜치 main
브랜치가 'origin/main'보다 1개 커밋만큼 앞에 있습니다.
  (로컬에 있는 커밋을 제출하려면 "git push"를 사용하십시오)

커밋할 사항 없음, 작업 폴더 깨끗함
```

새 사진이 **가게 앨범에만** 있고 보관소에는 아직 없다는 뜻이에요. 이번에는 `git push`만 입력해요.

```
git push
git status
```

```
현재 브랜치 main
브랜치가 'origin/main'에 맞게 업데이트된 상태입니다.

커밋할 사항 없음, 작업 폴더 깨끗함
```

## 6. 브랜치 만들기 — git switch -c

```
git branch
git switch -c day21-readme
git branch
```

```
* main
새로 만든 'day21-readme' 브랜치로 전환합니다
* day21-readme
  main
```

- 별표 `*`는 **지금 내가 있는 브랜치**예요.
- `-c`는 **새로 만들고 그리로 옮겨 가라**는 뜻이에요.
- README를 써 보는 브랜치, 새 기능을 시험하는 브랜치처럼 **일마다 하나씩** 만들어요.

## 7. README.md 쓰고 커밋

`AI-Dev-30` **맨 위 폴더**에 `README.md`를 만들어요. 저장소가 무엇인지 알려 주는 소개 글이에요. 예시는 [`README_example.md`](README_example.md)에 있어요(내 폴더에는 `README.md`라는 이름으로 만들어요). Day 21까지 만든 중간 단계의 소개라서, 생일을 넣는 웹 화면을 만드는 Day 29·30에 새 소개로 바꿔요.

```markdown
# AI 오늘의 운세

별명과 별자리를 넣으면 오늘의 운세 한 줄을 알려 주는 프로그램을 만드는 중입니다.

- 30일 AI 개발 기초 실습 저장소
- 재미로 보는 운세예요
```

```
git status
git add README.md
git commit -m "README 추가: 프로젝트 소개"
```

```
[day21-readme 77a6248] README 추가: 프로젝트 소개
 1 file changed, 6 insertions(+)
 create mode 100644 README.md
```

대괄호 안이 `main`이 아니라 **새 브랜치 이름**이에요. 이 사진은 시안 앨범에만 꽂혔어요. 해시(`77a6248`)는 사람마다 달라요.

## 8. 일부러 틀려 보기 — 새 브랜치에서 그냥 git push

```
git push
```

```
fatal: The current branch day21-readme has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin day21-readme

To have this happen automatically for branches without a tracking
upstream, see 'push.autoSetupRemote' in 'git help config'.
```

맨 아래부터 읽어요.

| 줄 | 뜻 |
|---|---|
| 마지막 두 줄 | 자동 설정 안내예요. 지금은 넘어가요 |
| 가운데 `git push --set-upstream ...` | **고칠 명령**을 Git이 통째로 적어 줬어요 |
| 맨 위 `no upstream branch` | **원인**. 이 브랜치에는 보관소 쪽 짝이 아직 없어요 |

`--set-upstream`을 줄인 것이 `-u`예요. **브랜치마다 처음 한 번만** 써요.

```
git push -u origin day21-readme
```

```
...
 * [new branch]      day21-readme -> day21-readme
branch 'day21-readme' set up to track 'origin/day21-readme'.
```

## 9. Pull Request 만들고 병합하기 (GitHub 화면)

**만들기**

1. 저장소 페이지 위쪽 노란 띠에서 **Compare & pull request**를 눌러요.
2. **base: main ← compare: day21-readme**인지 확인해요. base는 합쳐질 곳, compare는 내 변경이 있는 곳이에요.
3. 제목과 설명에 **무엇을 왜 바꿨는지** 써요. 예) `README 추가: 프로젝트 소개` / `저장소 첫 화면에 보일 소개 글을 추가했어요.`
4. **Create pull request**를 눌러요.
5. **Files changed** 탭에서 바뀐 줄을 살펴봐요.

**병합하기**

1. 아래쪽의 **Merge pull request**를 눌러요.
2. **Confirm merge**를 눌러요. 이제 GitHub의 `main`에 README가 들어갔어요.
3. **Delete branch**로 다 쓴 브랜치를 치워요(GitHub 쪽 브랜치만 지워져요).

혼자 할 때는 내가 요청하고 내가 살펴보지만, 팀에서는 동료가 살펴본 뒤에 합쳐요.

## 10. 병합했는데 README가 없다? — git pull

```
git switch main
ls
```

목록에 `README.md`가 **없어요**. 병합은 보관소(GitHub)에서 일어났고, 내 앨범은 아직 모르니까요.

```
git pull
ls
```

```
...
업데이트 중 e9867e5..2dcc3ed
Fast-forward
 README.md | 6 ++++++
 1 file changed, 6 insertions(+)
 create mode 100644 README.md
```

이제 `README.md`가 생겼어요. 커밋이 갈라졌다 다시 만난 모습은 이렇게 봐요.

```
git log --oneline --graph -4
```

```
*   2dcc3ed (HEAD -> main, origin/main, origin/HEAD) Merge pull request #1 from kobi/day21-readme
|\
| * 77a6248 (origin/day21-readme) README 추가: 프로젝트 소개
|/
* e9867e5 Day 21 기록 추가
* 4767c01 다음 할 일 추가
```

맨 위가 **병합 커밋**이에요.

> **commit**은 내 앨범에 찍기, **push · pull**은 보관소와 맞추기예요.

## 11. 마무리 — 브랜치 지우기와 VS Code

```
git branch -d day21-readme
```

```
day21-readme 브랜치 삭제 (과거 77a6248).
```

- `-d`는 **이미 병합된 브랜치만** 지워 줘서 안심이에요.
- VS Code **왼쪽 아래**에 지금 브랜치 이름이 늘 보여요. 커밋하기 전에 한 번씩 확인하세요.
- 소스 제어 화면의 **Sync Changes**(변경 내용 동기화) 버튼은 pull과 push를 이어서 해 줘요. 올릴 커밋이 있을 때 보여요.

**혼자인데 왜 브랜치를 쓸까요?** `main`을 늘 돌아가는 상태로 두려는 거예요. 시안이 마음에 안 들면 버리면 돼요.

## 12. 퀴즈

커밋까지만 하고 `push`는 안 했어요. GitHub 페이지에 새 커밋이 보일까요?

1. 바로 보인다
2. 안 보인다
3. 조금 기다리면 보인다

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번, 안 보인다**예요. 커밋은 내 앨범에만 찍혀요. 기다려도 저절로 올라가지 않아요. 커밋 뒤에 `git status`를 보면 이렇게 나와요.

```
브랜치가 'origin/main'보다 1개 커밋만큼 앞에 있습니다.
```

`git push`를 해야 보관소에도 보여요.

</details>

## 13. 오늘의 미션

1. GitHub에 **내 저장소 `ai-dev-30`**을 만들고 `main`을 push하기
2. **새 브랜치**에서 `README.md`를 쓰고, **Pull Request를 만들어 병합**하기
3. `main`에서 **`git pull`** 한 뒤 `git log --oneline --graph`로 병합 커밋을 확인하고, 영상 댓글에 **`Day 21 완료`** 남기기(저장소 주소는 적지 않아도 돼요)

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

- README 예시: [`README_example.md`](README_example.md) · 한 줄 더한 기록 파일: [`notes.md`](notes.md)
- 명령과 실제 출력 전체: [`run_log.txt`](run_log.txt)

```
git remote add origin https://github.com/내아이디/ai-dev-30.git
git push -u origin main
git switch -c day21-readme
git add README.md
git commit -m "README 추가: 프로젝트 소개"
git push -u origin day21-readme
```

GitHub에서 Pull Request를 만들고 병합한 뒤,

```
git switch main
git pull
git log --oneline --graph
git branch -d day21-readme
```

**스스로 확인하기**

- [ ] GitHub 페이지에 `.env`가 안 보여요
- [ ] Pull Request가 **Merged**(병합됨)로 보여요
- [ ] `git pull` 뒤에 내 폴더에 `README.md`가 생겼어요

</details>

## 막히면

에러는 **맨 아래 줄부터** 읽어요. Git이 고칠 명령을 적어 줄 때가 많아요.

| 메시지 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `has no upstream branch` | 새 브랜치의 첫 push에 `-u`를 안 썼어요 | `git push -u origin 브랜치이름` |
| `remote origin already exists` | `origin`을 이미 등록했어요 | 주소가 틀렸다면 `git remote set-url origin 새주소`, 맞다면 그대로 진행 |
| `Repository not found` | 주소의 아이디·저장소 이름이 틀렸거나, 다른 계정으로 로그인했어요 | `git remote -v`로 주소 확인. `kobi`를 그대로 쓰지 않았는지 보기 |
| `src refspec main does not match any` | 커밋이 없거나 브랜치 이름이 `main`이 아니에요 | `git branch`로 이름 확인. `master`라면 `git branch -M main` |
| 첫 push가 `[rejected]` · `fetch first` | 저장소를 만들 때 README 등을 함께 넣어 GitHub에만 있는 커밋이 있어요 | 방금 만든 빈 연습 저장소라면 README 없이 새로 만드는 것이 쉬워요 |
| 비밀번호를 넣어도 로그인이 안 돼요 | GitHub는 Git에서 계정 비밀번호를 받지 않아요 | VS Code 터미널에서 push하고 **브라우저 로그인**으로 하기 |
| 노란 띠(Compare & pull request)가 안 보여요 | 시간이 지나면 사라져요 | **Pull requests** 탭 → **New pull request** → base `main`, compare `day21-readme` |
| 병합했는데 README가 내 폴더에 없어요 | 아직 pull을 안 했거나 다른 브랜치에 있어요 | `git switch main` 뒤 `git pull` |
| `git branch -d`가 안 지워져요 | 지금 그 브랜치에 있거나, `main`에서 아직 pull을 안 했어요 | `git switch main` → `git pull` → 다시 |
| `git log` 화면에서 안 빠져나와요 | 페이지 보기가 열렸어요 | `q`를 누르기 |
| 해시·오브젝트 개수가 영상과 달라요 | 사람마다 달라요(정상) | 메시지와 순서가 같으면 성공 |

## 파일

- [`README_example.md`](README_example.md): 오늘 쓴 프로젝트 소개 글(내 실습 폴더 맨 위에 `README.md`라는 이름으로 만들어요)
- [`notes.md`](notes.md): 한 줄을 더한 `day20/notes.md`
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록(미션 정답 예시를 겸해요)
- `day21_slides.pdf`: 영상 슬라이드 20장(PDF)

## 내일 · Day 22

두 사람이 같은 줄을 다르게 고치면 어떻게 될까요? **충돌 해결**을 배우고, `.env`가 올라갔을 때 **키 폐기부터** 하는 연습을 해요. 오늘로 셋째 주 완주, 축하해요!
