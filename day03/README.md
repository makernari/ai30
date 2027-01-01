# Day 3 · 터미널, 작업 폴더, 가상 환경 첫걸음

오늘은 앞으로 매일 쓸 작업 자리를 완성해요. 설치할 것은 없어요. Day 2에서 만든 실습 폴더 `AI-Dev-30`을 VS Code로 열고 시작해요.
오늘부터는 Windows와 Mac이 같은 화면으로 따라 해요. 다른 점은 그 자리에 "Windows는 …"로 적어 두었어요.

## 1. 터미널 열기

VS Code 위쪽 메뉴에서 **Terminal › New Terminal**을 눌러요. 아래에 터미널이 열리고, 맨 앞에 프롬프트가 보여요.
Windows에서 `PS`로 시작하지 않으면 터미널 오른쪽 위 `+` 옆의 **∨**를 눌러 **PowerShell**을 골라요.

| | 프롬프트 모양 |
|---|---|
| Mac | `AI-Dev-30 %` (폴더 이름 뒤에 `%`) |
| Windows | `PS C:\Users\…\AI-Dev-30>` (`PS`로 시작하는 경로 뒤에 `>`) |

프롬프트 뒤에 명령을 입력하고 엔터를 누르면 결과가 바로 아래에 나와요.

## 2. 위치 보기와 폴더 다루기

```
pwd
ls
mkdir day03
cd day03
pwd
cd ..
```

| 명령 | 원래 말 | 하는 일 |
|---|---|---|
| `pwd` | print working directory | 지금 서 있는 폴더의 주소 보기. 끝이 `AI-Dev-30`이면 제자리 |
| `ls` | list | 지금 폴더 안의 목록 보기 (왼쪽 탐색기와 같은 목록) |
| `mkdir day03` | make directory | `day03` 폴더 만들기 |
| `cd day03` | change directory | `day03` 안으로 들어가기 |
| `cd ..` | | 한 칸 위 폴더로 나오기 (점 두 개 = 위 폴더) |

- 이 과목은 터미널을 늘 `AI-Dev-30`에서 시작해요. 그래야 영상의 명령을 그대로 쳐도 같은 결과가 나와요.
- Windows에서도 `pwd`, `ls`, `mkdir`, `cd`가 돼요. `pwd` 결과는 `Path` 표 모양으로 나와요.
- **↑ 키**: 방금 쓴 명령을 다시 불러와요. **Tab 키**: 이름 앞 몇 글자만 치고 누르면 나머지를 채워 줘요. Tab은 이미 있는 파일만 채워 주니, 아래 3번에서 파일을 만든 뒤에 `day03/ch`까지 치고 눌러 보세요.

## 3. 확인 파일 만들고 실행하기

탐색기에서 `day03` 폴더 안에 `check_env.py`를 만들고 세 줄을 입력한 뒤 저장해요. ([`check_env.py`](check_env.py))

```python
import sys

print("Python 버전:", sys.version.split()[0])
print("가상 환경 켜짐:", sys.prefix != sys.base_prefix)
```

`AI-Dev-30`에서 실행해요. 내 컴퓨터에 맞는 명령만 입력해요.

**Windows**

```
python day03/check_env.py
```

**Mac**

```
python3 day03/check_env.py
```

결과는 이렇게 나와요.

```
Python 버전: 3.15.2
가상 환경 켜짐: False
```

아직 가상 환경이 없으니 `False`가 맞아요. 버전 숫자는 설치한 Python에 따라 조금 다를 수 있어요(3.15 또는 더 큰 숫자면 돼요).

## 4. 가상 환경(.venv) 만들기

가상 환경(virtual environment, venv)은 폴더마다 패키지를 따로 담는 공구함이에요. VS Code가 만들어 줘요.

1. Mac은 `Cmd+Shift+P`, Windows는 `Ctrl+Shift+P` → 위쪽에 명령 팔레트가 열려요
2. `Python: Create Environment` 입력 → 엔터
3. 종류는 첫 번째 **Venv** (아래 Conda는 이 과목에서 쓰지 않아요)
4. Python은 **Day 2에서 확인한 버전의 줄** (3.15 또는 더 큰 숫자)
5. 잠시 뒤 탐색기에 `.venv` 폴더가 생겨요. 안은 열어서 고치지 않아요
6. 터미널 오른쪽 위 휴지통 아이콘으로 터미널을 닫고, 다시 **Terminal › New Terminal**
7. 프롬프트 맨 앞에 **`(.venv)`**가 붙으면 성공이에요. 오른쪽 아래 상태 막대에도 `.venv`가 보여요

이제 Mac도 Windows도 `python` 한 단어로 실행해요. `(.venv) $`는 프롬프트라서 입력하지 않아요. Windows에서는 `(.venv) PS C:\Users\…\AI-Dev-30>`처럼 보여요.
Windows에서 빨간 글씨가 나오고 `(.venv)`가 안 붙으면 아래 [Windows에서 가상 환경이 안 켜질 때](#windows에서-가상-환경이-안-켜질-때)를 봐요.

```
(.venv) $ python day03/check_env.py
Python 버전: 3.15.2
가상 환경 켜짐: True
(.venv) $ pip --version
pip 26.3.1 from ~/Documents/AI-Dev-30/.venv/lib/python3.15/site-packages/pip (python 3.15)
(.venv) $ pip list
Package Version
------- -------
pip     26.3.1
```

`pip --version` 결과 가운데의 `.venv`는 이 공구함의 pip이라는 뜻이에요. Windows에서는 가운데가 `.venv\Lib\site-packages\pip`로 나와요. 패키지 설치는 Day 12에 해요.

## 5. 에러 읽기: can't open file

폴더 이름을 `day3`로 잘못 치면 이렇게 나와요(앞부분 Python 위치는 컴퓨터마다 달라요).

```
(.venv) $ python day3/check_env.py
…/Python: can't open file '~/Documents/AI-Dev-30/day3/check_env.py': [Errno 2] No such file or directory
```

| 부분 | 뜻 |
|---|---|
| `can't open file` | 파일을 열 수 없어요 |
| `'…/day3/check_env.py'` | Python이 찾아간 주소. `day3` 폴더는 없죠 |
| `No such file or directory` | 그런 파일이나 폴더가 없어요 |

이럴 땐 `pwd`로 위치를, `ls`로 이름을 확인해요.

## 6. 오늘의 미션

1. `cd day03`으로 들어가서 `python check_env.py`를 **파일 이름만으로** 실행해 보고, `cd ..`로 다시 나오기
2. `pip list`로 공구함 안 확인하기
3. 영상 댓글에 **`Day 3 완료`**와 함께 `check_env.py` 결과 두 줄 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

```
(.venv) $ cd day03
(.venv) $ python check_env.py
Python 버전: 3.15.2
가상 환경 켜짐: True
(.venv) $ cd ..
(.venv) $ pip list
Package Version
------- -------
pip     26.3.1
```

댓글 예) `Day 3 완료 · Python 버전: 3.15.2 · 가상 환경 켜짐: True`

</details>

## 막히면

| 증상 | 해 볼 것 |
|---|---|
| 파일이 없다고 나와요 | `pwd`로 위치가 `AI-Dev-30`인지, `ls`로 `day03`·`check_env.py` 이름이 맞는지 확인 |
| 프롬프트 앞에 `(.venv)`가 없어요 | 휴지통으로 터미널을 닫고 새 터미널 열기. 그래도 없으면 오른쪽 아래 상태 막대에서 `.venv`를 고르기 |
| `가상 환경 켜짐: False`가 계속 나와요 | `(.venv)`가 붙은 새 터미널에서 `python3`이 아니라 `python`으로 실행했는지 확인 |
| 명령 팔레트에 `Python: Create Environment`가 없어요 | Day 2에서 Python 확장(Microsoft)을 설치했는지 확인 |
| 목록에 Python이 여러 줄 보여요 | Day 2에서 확인한 버전(3.15 또는 더 큰 숫자)의 줄을 고르면 돼요. 다른 줄은 원래 있던 Python일 수 있어요 |
| **Windows**: 새 터미널에 빨간 글씨(`Activate.ps1`을 로드할 수 없다, 스크립트를 실행할 수 없다) | PowerShell 실행 정책 때문이에요. 바로 아래 방법대로 하면 돼요 |

### Windows에서 가상 환경이 안 켜질 때

**방법 1. 설정을 바꾸지 않고 실행하기 (먼저 해 보세요)**

`.venv` 안의 Python을 직접 불러요. `(.venv)`가 안 보여도 같은 공구함을 써요. `AI-Dev-30`에서 입력해요.

```powershell
.\.venv\Scripts\python.exe day03/check_env.py
.\.venv\Scripts\python.exe -m pip list
```

첫 줄의 결과가 `가상 환경 켜짐: True`면 성공이에요. Day 4부터도 `python` 자리에 `.\.venv\Scripts\python.exe`를, `pip` 자리에 `.\.venv\Scripts\python.exe -m pip`를 쓰면 돼요. 예를 들어 Day 12의 `pip install pydantic`은 `.\.venv\Scripts\python.exe -m pip install pydantic`으로 입력해요.

**방법 2. 새 터미널마다 자동으로 켜지게 하기**

내 컴퓨터라면 아래 한 줄로 실행 정책을 바꿀 수 있어요(확인을 물으면 `Y`). 그다음 새 터미널을 열어요.

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

지금 사용자에게만 적용되고, 내 컴퓨터에 있는 스크립트를 실행할 수 있게 하는 설정이에요. 자세한 내용은 공식 문서를 보세요: [Python venv](https://docs.python.org/3/library/venv.html) · [PowerShell 실행 정책](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_execution_policies). 회사·학교 컴퓨터는 설정을 바꾸지 말고 방법 1을 쓰거나 관리자에게 물어보세요.

## 파일

- [`check_env.py`](check_env.py): 오늘의 확인 파일 (`day03/` 안에 두면 돼요)
- [`run_log.txt`](run_log.txt): 강의를 만들 때 macOS 터미널에서 실제로 실행한 기록
- [`day03_slides.pdf`](day03_slides.pdf): 영상 슬라이드 21장(PDF)

## 내일 · Day 4

드디어 Python 기초, 변수와 자료형을 배워요. 매일 이렇게 시작해요: VS Code로 `AI-Dev-30` 열기 → 새 터미널에서 `(.venv)` 확인 → 그날의 폴더(`day04`) 만들기.
