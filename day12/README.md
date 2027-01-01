# Day 12 · 모듈과 패키지: 코드를 나눠 담고 라이브러리 설치하기

**1부 Python 기초** 아홉째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 오늘 할 일은 어제 만든 운세 함수를 **`fortune.py`라는 모듈로 따로 빼는 것**이에요. 함수가 여러 파일에 복사돼 있으면 고칠 때 모두 찾아 고쳐야 하지만, 한 서랍에 넣어 두면 필요한 곳에서 `import`로 꺼내 쓰기만 하면 돼요. 그리고 남이 만든 패키지 **파이댄틱(pydantic)**을 `pip`으로 설치하고, 설치 목록을 `requirements.txt`에 적어 둬요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요. **오늘은 특히 중요해요.** `(.venv)` 없이 `pip install`을 하면 이 프로젝트가 아닌 엉뚱한 곳에 설치돼요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day12
```

## 2. 내 서랍 만들기 — fortune.py

`day12` 폴더에 [`fortune.py`](fortune.py)를 만들어요. 맨 위에 별자리 열두 개, 그 아래는 어제와 같은 `make_fortune` 함수예요.

```python
SIGNS = ["양자리", "황소자리", "쌍둥이자리", "게자리", "사자자리", "처녀자리",
         "천칭자리", "전갈자리", "궁수자리", "염소자리", "물병자리", "물고기자리"]

def make_fortune(nickname, sign):
    return {
        "nickname": nickname,
        "sign": sign,
        "message": f"{sign}에게 작은 행운이 찾아와요",
        "lucky_color": "파랑",
        "lucky_number": len(sign) + 3,
    }

print("fortune.py의 __name__:", __name__)

if __name__ == "__main__":
    print(make_fortune("시험", "양자리"))
```

이렇게 함수와 목록을 담은 **파이썬 파일 하나가 곧 모듈**이에요. 직접 실행해 봐요.

```
python day12/fortune.py
```

```
fortune.py의 __name__: __main__
{'nickname': '시험', 'sign': '양자리', 'message': '양자리에게 작은 행운이 찾아와요', 'lucky_color': '파랑', 'lucky_number': 6}
```

행운의 숫자는 별자리 글자 수 + 3이에요. 양자리는 세 글자라 6이에요.

## 3. 서랍 열기 — main.py (import)

같은 `day12` 폴더에 [`main.py`](main.py)를 만들어요. `import` 뒤에는 `.py`를 빼고 **파일 이름만** 써요.

```python
import fortune

print(len(fortune.SIGNS), "개의 별자리")
card = fortune.make_fortune("코비", "물병자리")
print(card["message"])
```

```
python day12/main.py
```

```
fortune.py의 __name__: fortune
12 개의 별자리
물병자리에게 작은 행운이 찾아와요
```

- 모듈 이름 뒤에 점을 찍어 `fortune.SIGNS`, `fortune.make_fortune`처럼 안의 것을 꺼내요.
- 맨 위 한 줄은 `import`하는 순간 `fortune.py`가 위에서부터 **한 번 실행**돼서 나온 거예요.
- 그런데 이번엔 이름표가 `fortune`이고, 양자리 시험 운세는 나오지 않았어요. 다음 절에서 이유를 봐요.

## 4. 이름표 `__name__`

파이썬은 파일마다 `__name__`이라는 이름표를 붙여요.

| 어떻게 실행했나 | `__name__` | `if __name__ == "__main__":` 블록 |
|---|---|---|
| `python day12/fortune.py` (직접 실행) | `"__main__"` | 실행 |
| 다른 파일이 `import fortune` | `"fortune"` (파일 이름) | 건너뜀 |

그래서 **시험용 코드는 `if __name__ == "__main__":` 안에** 넣어 두면, 혼자 실행할 때만 돌고 다른 파일이 불러 쓸 때는 조용해요. 무대에 혼자 섰을 때만 시연하고, 다른 가게에 납품될 때는 서랍만 내주는 셈이에요.

## 5. 하나만 꺼내기 — main2.py (from … import · 표준 라이브러리)

```python
from fortune import make_fortune
from datetime import date

card = make_fortune("모모", "사자자리")
print(date.today(), card["message"])
```

```
fortune.py의 __name__: fortune
2026-12-25 사자자리에게 작은 행운이 찾아와요
```

- `from fortune import make_fortune`은 서랍장 통째가 아니라 **필요한 이름 하나만** 가져와요. 그래서 앞에 `fortune.`을 붙이지 않고 바로 불러요.
- `datetime`은 **표준 라이브러리**예요. 설치하지 않아도 파이썬에 처음부터 들어 있어요. `date.today()`는 오늘 날짜예요.
- 날짜는 강의를 녹화한 날(2026-12-25)이에요. 여러분 화면에는 **실행한 날짜**가 나와요.

## 6. 일부러 틀려 보기 — oops.py

[`oops.py`](oops.py)는 `fortune`의 끝 글자를 빼먹고 불러요. 에러가 나는 게 정상이에요.

```python
import fortun
```

```
Traceback (most recent call last):
  File ".../AI-Dev-30/day12/oops.py", line 1, in <module>
    import fortun
ModuleNotFoundError: No module named 'fortun'. Did you mean: 'fortune'?
```

맨 아랫줄부터 읽어요. 그런 이름의 모듈이 없다는 뜻이고, 파이썬이 `Did you mean: 'fortune'?`(혹시 fortune?) 하고 물어 줘요. 이 에러가 나면 세 가지를 봐요.

1. 이름에 **오타**가 없는지
2. 파일이 **같은 폴더**에 있는지
3. 설치해야 하는 패키지라면 **설치했는지** (다음 절)

## 7. 패키지 설치 — pip install pydantic

남이 만들어 공개한 코드 묶음을 **패키지**라고 해요. **`(.venv)`가 보이는 터미널**에서 입력해요. Windows도 같은 명령이에요.

```
pip install pydantic
```

```
Using cached pydantic_core-2.50.5-cp315-cp315-macosx_11_0_arm64.whl (2.1 MB)
Using cached annotated_types-0.8.0-py3-none-any.whl (13 kB)
Using cached typing_extensions-4.16.0-py3-none-any.whl (45 kB)
Using cached typing_inspection-0.4.5-py3-none-any.whl (14 kB)
Installing collected packages: typing-extensions, annotated-types, typing-inspection, pydantic-core, pydantic
Successfully installed annotated-types-0.8.0 pydantic-2.14.4 pydantic-core-2.50.5 typing-extensions-4.16.0 typing-inspection-0.4.5
```

마지막 줄에 `Successfully installed`가 나오면 성공이에요. 처음 설치하면 `Using cached` 대신 `Downloading`이 보이고, 버전 숫자는 설치하는 날에 따라 다를 수 있어요.

파이댄틱 하나만 설치했는데 이름이 **다섯 개**예요. 파이댄틱이 일하려면 나머지 네 개가 필요해서 pip이 함께 가져온 거예요. 이걸 **의존성**이라고 해요. 지금 설치된 목록은 `pip list`로 봐요.

```
pip list
```

```
Package           Version
----------------- -------
annotated-types   0.8.0
pip               26.3.1
pydantic          2.14.4
pydantic_core     2.50.5
typing_extensions 4.16.0
typing-inspection 0.4.5
```

## 8. 장보기 목록 — pip freeze > requirements.txt

```
pip freeze > requirements.txt
```

터미널에는 아무것도 안 나와요. `pip freeze`가 설치된 패키지를 `이름==버전`으로 적고, `>`가 그 내용을 화면 대신 파일로 보내요. **`AI-Dev-30` 맨 위 폴더**에 `requirements.txt`가 생겨요(`day12` 폴더 안이 아니에요). 열어 보면:

```
annotated-types==0.8.0
pydantic==2.14.4
pydantic_core==2.50.5
typing-inspection==0.4.5
typing_extensions==4.16.0
```

버전까지 적어 두면 다른 컴퓨터에서도 **같은 도구를 같은 버전으로** 다시 설치할 수 있어요.

## 9. 패키지도 import — check.py

```python
import pydantic

print("pydantic", pydantic.VERSION)
```

```
pydantic 2.14.4
```

`requirements.txt`에 적힌 버전과 같아요. 파이댄틱은 오늘 설치만 해 두고, **Day 15**에서 데이터 검사에 본격적으로 써요.

친구 컴퓨터에서 같은 환경을 만들 때는 이 한 줄이면 목록에 적힌 것을 한꺼번에 설치해요. **오늘은 실행하지 말고 기억만 해 두세요.**

```
pip install -r requirements.txt
```

## 10. 한 표로 정리 — 도구를 꺼내는 세 곳

| 어디서 왔나 | 오늘 예 | 쓰려면 |
|---|---|---|
| 내 모듈 | `fortune.py` | 같은 폴더에 두고 `import` |
| 표준 라이브러리 | `datetime` (나중에 `json` · `pathlib`도) | 설치 없이 `import` |
| 패키지 | `pydantic` | `pip install` 후 `import`, `requirements.txt`에 기록 |

불러오는 말은 셋 다 `import`예요. 다른 건 **어디서 왔느냐**뿐이에요. 마지막에 완성할 AI 오늘의 운세에서도 별자리 목록과 운세 함수는 `fortune.py` 서랍에 두고, 입구 파일이 그걸 불러 써요. Day 30에 인터넷에 공개할 때도 `requirements.txt`에 필요한 패키지를 적어요.

## 11. 따라 하기

1. `day12`에 `fortune.py`와 `main.py`를 위처럼 만들어요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.
2. `python day12/fortune.py` → 이름표가 `__main__`인지 확인
3. `python day12/main.py` → 이름표가 `fortune`인지 확인
4. `(.venv)`를 확인하고 `pip install pydantic` → `pip freeze > requirements.txt` → `requirements.txt`를 열어 `pydantic` 줄이 보이면 성공

## 12. 퀴즈

[`quiz.py`](quiz.py)에 아래 한 줄만 쓰고 실행하면 무엇이 나올까요?

```python
import fortune
```

1. 아무것도 안 나온다
2. `fortune.py의 __name__: __main__`
3. `fortune.py의 __name__: fortune`

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**3번**이에요. `import`하는 순간 `fortune.py`가 한 번 실행되니까 `print` 줄은 돌아요. 하지만 직접 실행한 게 아니라서 이름표는 `fortune`이고, `if` 블록의 시험 운세는 나오지 않아요.

```
python day12/quiz.py
```

```
fortune.py의 __name__: fortune
```

</details>

## 13. 오늘의 미션

1. **`from fortune import SIGNS, make_fortune`**으로 둘을 함께 불러와서, 앞의 별자리 세 개(`SIGNS[:3]`)의 행운의 숫자를 출력하기
2. `fortune.py`에 **행운의 색을 돌려주는 함수**를 하나 더 넣고, `main.py`에서 불러 보기
3. **`requirements.txt`를 열어 패키지가 몇 개인지** 세고, 왜 그 개수인지 한 문장으로 적기. 영상 댓글에 **`Day 12 완료`** 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

[`mission_example.py`](mission_example.py) (`fortune.py`와 같은 폴더에 두고 실행해요)

```python
from fortune import SIGNS, make_fortune

for sign in SIGNS[:3]:
    card = make_fortune("코비", sign)
    print(f"{sign}: 행운의 숫자 {card['lucky_number']}")
```

```
python day12/mission_example.py
```

```
fortune.py의 __name__: fortune
양자리: 행운의 숫자 6
황소자리: 행운의 숫자 7
쌍둥이자리: 행운의 숫자 8
```

미션 2는 정해진 답이 없어요. 함수 이름과 돌려주는 색은 여러분 마음대로 정하면 돼요. 미션 3은 오늘 순서대로 했다면 다섯 줄이에요. 파이댄틱 하나에 의존성 네 개가 함께 설치됐기 때문이에요(`pip` 자신은 `pip freeze` 목록에 안 나와요).

</details>

## 막히면

에러 메시지는 **맨 아랫줄부터** 읽어요.

| 맨 아랫줄 · 증상 | 이럴 때 | 고치기 |
|---|---|---|
| `ModuleNotFoundError: No module named 'fortun'. Did you mean: 'fortune'?` | 모듈 이름에 오타가 있어요 ([`oops.py`](oops.py)) | `Did you mean` 뒤의 이름으로 고치기 |
| `ModuleNotFoundError: No module named 'fortune'` | `fortune.py`가 실행한 파일과 다른 폴더에 있어요 | `main.py`와 `fortune.py`를 같은 `day12` 폴더에 두기 |
| `ModuleNotFoundError: No module named 'pydantic'` | 설치를 안 했거나, `(.venv)` 없는 터미널에서 설치했어요 | `(.venv)`를 확인하고 `pip install pydantic` 다시 |
| `pip: command not found` | `(.venv)`가 꺼져 있어요 | 터미널을 새로 열어 `(.venv)` 확인. 그래도 안 되면 `python -m pip install pydantic` |
| `import fortune.py`라고 썼더니 에러 | `import` 뒤에는 `.py`를 빼요 | `import fortune` |
| main.py를 실행했더니 양자리 시험 운세도 나와요 | 시험 코드가 `if __name__ == "__main__":` 밖에 있어요 | 시험 코드를 `if` 블록 안으로 들여쓰기 |
| `requirements.txt`가 `day12`에 없어요 | 맨 위 폴더(`AI-Dev-30`)에 생겨요(정상) | 탐색기에서 `AI-Dev-30` 바로 아래를 보기 |
| `requirements.txt` 줄 수가 5개보다 많아요 | 다른 패키지를 더 설치한 적이 있어요 | 정상이에요. 그 패키지들도 함께 적힌 거예요 |

## 파일

- [`fortune.py`](fortune.py): 오늘의 모듈. 별자리 목록 `SIGNS`와 `make_fortune` 함수(영상과 같음)
- [`main.py`](main.py): `import fortune`으로 불러 쓰기
- [`main2.py`](main2.py): `from fortune import make_fortune`과 표준 라이브러리 `datetime`
- [`oops.py`](oops.py): 모듈 이름 오타로 나는 에러(실행하면 에러가 나는 게 정상)
- [`check.py`](check.py): 설치한 `pydantic`을 불러 버전 출력
- [`quiz.py`](quiz.py): 퀴즈 코드(`import fortune` 한 줄)
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day12_slides.pdf`](day12_slides.pdf): 영상 슬라이드 19장(PDF)

## 내일 · Day 13

**예외 처리**를 배워요. 없는 별자리나 숫자가 아닌 값을 넣어도 프로그램이 멈추지 않게, 실패를 알리고 받아내는 법을 익혀요.
