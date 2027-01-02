# Day 2 · 개발 환경 만들기: Python과 VS Code 설치

오늘은 내 컴퓨터에 **Python · Git · VS Code**를 설치하고, 첫 Python 파일 `hello.py`를 ▶ 버튼으로 실행해요.
설치는 오늘 한 번만 하면 남은 날 동안 계속 써요. 설치 순서는 꼭 **Python → Git → VS Code → Python 확장**으로 해요.

| | 하는 일 | 비유 |
|---|---|---|
| 편집기 (VS Code) | 코드를 쓰고 고치고 저장하는 곳 | 책상 |
| 인터프리터 (Python) | 코드를 한 줄씩 읽고 실행해 주는 것 | 목수 |

## 1. 설치 — 내 운영체제 쪽만 따라 해요

### Windows

1. **Python**: 주소창에 `python.org/downloads` → 맨 위 **Download Python install manager** → 받은 파일 더블클릭 → **Install**
   (Microsoft Store에서 `Python install manager`를 찾아 설치해도 같아요)
2. 설치가 끝나면 검은 창이 열리고 영어 질문이 세 가지 나와요. **세 번 모두 `y`를 입력하고 Enter**를 눌러요

   | 질문 | 뜻 |
   |---|---|
   | `Add commands directory to your PATH now? [y/N]` | PATH에 추가할까요? **이 질문은 꼭** `y`예요. 그냥 Enter를 누르면 추가되지 않아요 |
   | `Install CPython now? [Y/n]` | Python 본체를 설치할까요? |
   | `View online help? [y/N]` | 인터넷 도움말을 볼까요? 브라우저에 도움말이 열리면 닫아도 돼요 |

   Python이 잘 깔렸는지는 나중에 VS Code에서 한꺼번에 확인해요
3. **Git**: `git-scm.com` → Windows 설치 페이지에서 **64-bit Git for Windows Setup** → 처음 골라진 그대로 **Next**를 누르되, **한 화면만 바꿔요**
   - `Adjusting the name of the initial branch in new repositories` 화면에서 **Override the default branch name for new repositories**를 고르고, 칸에 `main`이 적혀 있는지 확인한 뒤 **Next**
   - 나머지는 그대로 **Next** … **Install** → **Finish**
4. **VS Code**: `code.visualstudio.com` → **Download for Windows** → 동의 → 추가 작업 선택에서 **PATH에 추가**가 체크돼 있는지 확인 → 설치 → 마침
   - GitHub Copilot CLI 화면이 나오면 **추가하지 않음**(Don't add the copilot command)을 골라요. 이 강의에는 필요 없어요

### macOS

1. **Python**: 주소창에 `python.org/downloads` → 노란 **Download** 버튼 → 받은 파일 더블클릭 → 계속 → 동의 → 설치(맥 암호 입력)
2. 설치가 끝나면 열리는 `응용 프로그램/Python 3.15` 폴더에서 **Install Certificates.command**를 더블클릭해 한 번 실행
3. **Git**: ⌘ + Space → "터미널" → `git --version` 입력. Git이 없으면 개발자 도구 설치 창이 떠요 → **Install** → 몇 분 뒤 같은 명령을 다시 입력해 `git version 2.`으로 시작하는 줄이 나오면 성공
4. **VS Code**: `code.visualstudio.com` → **Download for Mac** → 받은 앱을 **응용 프로그램** 폴더로 끌어 놓기 → 처음 열 때 묻는 창에서 **열기**

## 2. 공통 — VS Code 안에서

1. VS Code를 처음 열면 시작 화면이 차례로 나올 수 있어요
   - 로그인 창(Sign in to use GitHub Copilot): 오른쪽 아래 **Continue without Signing In**. 로그인은 하지 않아도 돼요
   - 색 테마(Color Theme): 마음에 드는 것을 고르고 **Get Started**
   - 오른쪽에 **Chat** 창이 열려 있으면 닫아요
   - 메뉴를 한국어로 바꾸라고 권해도 **영어 그대로** 둬요. 그래야 영상과 메뉴 이름이 같아요
2. 왼쪽 막대의 **확장(Extensions)** 아이콘 → `Python` 검색 → 만든 곳이 **Microsoft**인 Python 확장 → **Install**
3. **문서** 폴더 안에 새 폴더 `AI-Dev-30`을 만들어요(AI 대문자, Dev 첫 글자만 대문자, 30은 숫자). 마지막 날까지 이 폴더를 써요
4. VS Code에서 **File › Open Folder…** → `AI-Dev-30` 선택 → 작성자를 믿느냐고 물으면 **Yes, I trust the authors**
5. **Terminal › New Terminal** → 버전 확인. 내 컴퓨터에 맞는 두 줄만 입력해요

**Windows**

```
python --version
git --version
```

**Mac**

```
python3 --version
git --version
```

이렇게 두 줄이 나오면 설치 성공이에요. 끝자리 숫자는 설치한 날에 따라 달라도 괜찮아요.

```
Python 3.15.2
git version 2.53.0
```

Python이 3.15보다 작은 숫자로 나오면 아래 [막히면](#막히면)의 "예전 Python"을 봐요.

## 3. 따라 하기 — hello.py

탐색기에서 새 폴더 `day02`를 만들고, 그 안에 새 파일 `hello.py`를 만들어 두 줄을 입력해요.

```python
print("안녕, 코비!")
print("내 컴퓨터에서 Python이 돌아가요.")
```

**저장**(맥 ⌘S, Windows Ctrl+S)하고 탭 이름 옆의 ● 가 사라졌는지 본 뒤, 편집기 오른쪽 위의 ▶ (Run Python File)를 눌러요.
아래 터미널에 긴 명령 한 줄이 먼저 지나가고, 그 아래에 두 줄이 나오면 성공이에요.

```
안녕, 코비!
내 컴퓨터에서 Python이 돌아가요.
```

긴 명령은 VS Code가 Python에게 "이 파일을 실행해 줘"라고 대신 입력해 준 거예요. 저장하지 않고 실행하면 고치기 전 코드가 돌아가니, 실행 전에는 늘 저장해요.

긴 줄의 앞부분(Python이 있는 곳)과 VS Code 오른쪽 아래의 Python 표시는 설치한 방법에 따라 영상과 달라도 괜찮아요.

## 4. 일부러 틀려 보기 — command not found

맥 터미널에 `python`(3 없이)으로 실행하면 이렇게 나와요. Windows는 `python3` / `python` 둘 다 가능해서 이 에러가 나지 않아요. 읽는 법만 봐 두세요.

```
% python day02/hello.py
zsh: command not found: python
```

| 부분 | 뜻 |
|---|---|
| `command not found` | **무엇이**: 명령을 찾지 못했어요 |
| `python` | **무엇을**: 이 이름의 명령 |
| 고치는 법 | **어떻게**: 맥은 `python3 day02/hello.py`. Windows는 `python3` / `python` 둘 다 가능 |

이 강의에서 Windows 명령은 `python`으로 적어요. Day 3에 가상 환경을 만들면 그때부터는 맥과 Windows 모두 `python`을 써요.

## 5. 오늘의 미션

1. `hello.py`에 **내 이름이 들어간 인사**를 셋째 줄로 추가하고(별명도 좋아요), ▶ 실행으로 세 줄이 나오게 하기
2. 터미널에서 **Python과 Git 버전** 확인하기
3. 영상 댓글에 `Day 2 완료`와 내 Python 버전 한 줄 남기기 (Windows인지 Mac인지도 함께)

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

```python
print("안녕, 코비!")
print("내 컴퓨터에서 Python이 돌아가요.")
print("안녕, 나는 하나야!")
```

```
안녕, 코비!
내 컴퓨터에서 Python이 돌아가요.
안녕, 나는 하나야!
```

`"하나"` 자리에 내 이름을 넣으면 돼요. 댓글 예) `Day 2 완료 · Python 3.15.2 · Mac`

</details>

## 막히면

| 증상 | 해 볼 것 |
|---|---|
| Windows에서 `python`을 쳐도 아무 반응이 없거나 Microsoft Store가 열려요 | install manager 설치(1단계)를 먼저 했는지 확인하고, 터미널을 닫았다가 다시 열어요 |
| Windows에서 `python --version`이 3.15보다 작아요 (**예전 Python**이 있던 컴퓨터) | `where.exe python`으로 어느 Python이 먼저 잡히는지 봐요. `pymanager list`에 3.15가 없으면 `pymanager install 3.15`로 설치해요. `pymanager`를 찾을 수 없다고 나오면 위 Windows 설치 1번부터 해요. 예전 Python은 지우지 않아도 돼요. VS Code에서 `Ctrl+Shift+P` → `Python: Select Interpreter` → **3.15 또는 더 큰 숫자**의 줄을 고르고 ▶로 실행해요. Day 3에 가상 환경을 만들 때도 같은 줄을 골라요 |
| Windows에서 Python을 설치할 때 검은 창의 질문을 놓쳤어요 | 시작 메뉴에서 **PowerShell**을 열고 `py install --configure`를 입력하면 설치 질문이 다시 나와요. 모두 `y`로 답하고 창을 새로 열어요 |
| Windows에서 Git을 `main` 선택 없이 설치했어요 | 다시 설치하지 않아도 돼요. PowerShell을 새로 열고 `git config --global init.defaultBranch main`을 한 번 입력해요 |
| VS Code 터미널에서 빨간 글씨 / 명령을 못 찾아요 | 설치 뒤에 VS Code를 완전히 껐다 켜고 다시 해 봐요(새로 설치한 프로그램은 다시 열어야 보여요) |
| 맥에서 `command not found: python` | 맥은 `python3`로 입력해요 |
| 맥에서 `git --version`을 쳤더니 설치 창이 떠요 | 정상이에요. Install을 누르고 끝난 뒤 다시 입력해요 |
| ▶ 버튼이 안 보여요 | Python 확장을 설치했는지, 열린 파일 이름이 `.py`로 끝나는지 확인해요 |
| 고쳤는데 결과가 그대로예요 | 저장을 안 했을 수 있어요. 탭의 ● 가 사라졌는지 봐요 |
| 회사 컴퓨터라 설치가 막혀요 | 관리자에게 **Python · Git · VS Code · Python 확장(Microsoft)** 설치를 한 번에 부탁해요 |

어디서 막혔는지(영상 목차 시각) 댓글로 남겨 주면 같은 운영체제를 쓰는 분들과 함께 풀 수 있어요.

## 파일

- [`hello.py`](hello.py): 따라 하기 두 줄 코드
- [`run_log.txt`](run_log.txt): 강의를 만들 때 macOS 터미널에서 실제로 실행한 기록

## 내일 · Day 3

터미널과 친해지고, `AI-Dev-30` 폴더만 쓰는 가상 환경(.venv)을 만들어요. 앞으로 매일 쓸 작업 자리가 완성돼요.
