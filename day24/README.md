# Day 24 · REST API: 메서드와 상태 코드 읽기

**3부 HTTP와 API** 둘째 날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 어제는 편지의 칸을 봤고, 오늘은 그 칸에 적힌 **메서드**(부탁의 종류)와 **상태 코드**(답장의 도장)를 읽어요. 오늘 만들 것은 도장을 보고 **다시 보낼지 말지** 알려 주는 작은 함수예요.

> 오늘은 API 키가 필요 없어요. 새로 설치할 것도 없어요.

## 0. 그림으로 먼저 — 운세 가게 주문 창구

손님이 주문서를 한 장 내면, 코비가 주문서대로 서랍에서 일하고, 답장 봉투에 도장을 찍어 돌려줘요.

**주문서 네 장 = 메서드**

| 메서드 | 주문서 | 하는 일 |
|---|---|---|
| `GET` | 보여 주세요 | 조회. 받기만 하고 가게의 것은 바꾸지 않아요 |
| `POST` | 새로 맡겨요 | 만들기. 새 내용을 본문에 담아 보내요 |
| `PUT` | 통째로 바꿔 주세요 | 교체. 본문에 담아 보낸 것으로 전부 바꿔요 |
| `DELETE` | 지워 주세요 | 삭제 |

일부만 고칠 때 쓰는 `PATCH`도 있어요. 어제 주소창에 주소를 넣은 것이 `GET`이고, AI에게 질문할 때는 질문을 본문에 담으니 `POST`를 써요.

**도장 세 색 = 상태 코드**

| 도장 | 묶음 | 뜻 |
|---|---|---|
| 초록 | `2xx` 성공 | 잘 됐어요 |
| 노랑 | `4xx` 클라이언트 에러 | 요청한 쪽에서 고칠 일이 있어요 |
| 빨강 | `5xx` 서버 에러 | 서버 쪽 사정이에요 |

`1xx`(정보)와 `3xx`(리다이렉션)는 오늘은 이름만 알아 두세요. 처음 보는 숫자도 **첫 자리**만 보면 누가 고칠 일인지 알 수 있어요.

## 1. REST — 주소는 무엇을, 메서드는 어떻게

**REST**는 API를 만들 때 따르는 설계 약속 모음이에요. 주소가 가리키는 "무엇"을 **리소스**라고 불러요.

| 메서드와 주소 | 뜻 |
|---|---|
| `GET /posts` | 글 목록 보기 |
| `GET /posts/1` | 1번 글 보기 |
| `POST /posts` | 새 글 만들기(번호는 서버가 붙여요) |
| `PUT /posts/1` | 1번 글 통째로 바꾸기 |
| `DELETE /posts/1` | 1번 글 지우기 |

같은 `/posts/1`이라도 메서드에 따라 하는 일이 달라요. 이렇게 만든 HTTP API를 흔히 **REST API**라고 불러요.

이 표는 연습용 서버 [JSONPlaceholder](https://jsonplaceholder.typicode.com/)의 **Routes** 표에서 다섯 줄을 고른 거예요. 이 서버는 받는 척만 하고 **실제로 저장하지는 않아요**. 오늘 직접 보내는 것은 `GET`뿐이고, `POST`는 내일 파이썬으로 보내요.

## 2. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day24
```

## 3. 브라우저로 주소 네 개 읽기

새 탭에서 개발자 도구(Windows `F12` · macOS `Cmd + Option + I`)를 열고 **Network** 탭을 먼저 눌러요. 그다음 주소를 하나씩 넣고 **Status** 칸을 봐요.

```
https://jsonplaceholder.typicode.com/posts
https://jsonplaceholder.typicode.com/posts/1
https://jsonplaceholder.typicode.com/posts?userId=1
https://jsonplaceholder.typicode.com/posts/9999
```

| 주소 | Status | 본문 |
|---|---|---|
| `/posts` | `200` | 대괄호 `[ ]`로 시작하는 목록, 글 100개 |
| `/posts/1` | `200` | 중괄호 `{ }` 하나, 네 칸(`userId` · `id` · `title` · `body`) |
| `/posts?userId=1` | `200` | 1번 사용자가 쓴 글만, 10개 |
| `/posts/9999` | `404` | 빈 중괄호 `{}` |

- 물음표 뒤 `userId=1`은 어제 배운 **조건**이에요. 같은 `GET`, 같은 서랍인데 조건에 따라 본문이 달라져요.
- `404`는 고장이 아니라 **답장**이에요. 서버가 찾아봤는데 없다고 알려 준 거예요. 현장에서는 "사공사"라고도 읽어요.
- 글 개수는 하나하나 세지 않아도 돼요. 맨 아래로 내려 마지막 글의 `"id"`를 보세요.

> 영상의 개발자 도구는 **영어 화면**이에요. 한국어 화면에서는 탭 이름이 다르게 보일 수 있어요. 자리와 순서로 찾으면 돼요.
>
> 연습용 서버도 남의 서버예요. 일부러 에러를 여러 번 내지는 마세요.

## 4. 공식 이름 물어보기 — status.py

`day24` 폴더에 [`status.py`](status.py)를 만들어요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
from http import HTTPStatus

for code in [200, 201, 400, 404, 429, 500]:
    print(code, HTTPStatus(code).phrase)
```

```
python day24/status.py
```

```
200 OK
201 Created
400 Bad Request
404 Not Found
429 Too Many Requests
500 Internal Server Error
```

| 코드 | 내 말로 하면 |
|---|---|
| `200` | 잘 됐어요 |
| `201` | 새로 만들어졌어요(`POST`가 성공하면 보통 이 도장) |
| `400` | 요청을 못 알아들었어요 |
| `404` | 찾는 것이 없어요 |
| `429` | 너무 많이 보냈어요 |
| `500` | 서버 안의 문제예요 |

`http` 모듈은 파이썬에 기본으로 들어 있어요. Python 3.14에서도 결과가 같아요.

## 5. 도장 분류하기 — kind.py

[`kind.py`](kind.py)를 만들어요.

```python
def kind(code):
    if 200 <= code < 300:
        return "성공"
    if 400 <= code < 500:
        return "요청을 고쳐야 함"
    if 500 <= code < 600:
        return "서버 쪽 문제"
    return "그 밖"

def should_retry(code):
    return code == 429 or code >= 500

if __name__ == "__main__":
    for code in [200, 404, 429, 500]:
        print(code, kind(code), "| 잠시 뒤 다시:", should_retry(code))
```

```
python day24/kind.py
```

```
200 성공 | 잠시 뒤 다시: False
404 요청을 고쳐야 함 | 잠시 뒤 다시: False
429 요청을 고쳐야 함 | 잠시 뒤 다시: True
500 서버 쪽 문제 | 잠시 뒤 다시: True
```

- `200 <= code < 300`처럼 부등호 두 개를 이어 범위를 한 줄로 쓸 수 있어요.
- `should_retry`는 "다시 해 볼 만한가?"예요. 없는 글(`404`)은 다시 달라고 해도 없지만, 줄이 긴 것(`429`)과 서버 사정(`5xx`)은 곧 풀릴 수 있어요.
- `if __name__ == "__main__":` 아래는 이 파일을 직접 실행할 때만 돌아요. 그래서 퀴즈와 미션에서 `kind`를 가져다 써도 이 네 줄은 나오지 않아요.
- 이 함수가 Day 27 **재시도**의 씨앗이에요.

## 6. 일부러 틀려 보기 — oops.py

없는 상태 코드 `999`를 넣어 봐요([`oops.py`](oops.py)).

```python
from http import HTTPStatus

print(HTTPStatus(999).phrase)
```

트레이스백이 길게 나와요. 가운데의 긴 경로는 파이썬이 설치된 곳이라 읽지 않아도 돼요. 늘 하던 대로 **맨 아래 줄부터** 읽어요.

```
ValueError: 999 is not a valid HTTPStatus
```

위쪽에는 우리 파일 `day24/oops.py`의 `line 3`이 보여요.

| | 누가 | 어떻게 |
|---|---|---|
| 브라우저의 `404` | 서버가 보낸 답장 | 읽으면 돼요 |
| 파이썬의 `ValueError` | 내 코드가 낸 에러 | 내가 고쳐요 |

## 7. 오늘의 주인공 — 429

가게 앞에 줄이 너무 길어서 **잠시 뒤에 다시** 오라는 도장이에요. 노랑 묶음이지만 고칠 것은 주소가 아니라 **보내는 속도**예요.

- 답장에 `Retry-After: 120` 같은 헤더가 붙어 올 때가 있어요. 120초 뒤에 다시 보내라는 뜻이에요(예시 값). 없을 때도 있어요.
- Gemini도 무료 한도를 넘으면 `429`를 보내요. 한도는 키가 아니라 **프로젝트 단위**라, 같은 프로젝트에서 키를 새로 만들어도 늘지 않아요.
- 잠깐 몰린 거라면 조금 뒤에 다시. **하루 한도**를 다 썼다면 그날은 다시 보내도 소용없어요.

**운세 프로그램은 도장을 먼저 읽어요**

| 도장 | 할 일 |
|---|---|
| `200` | 답을 꺼내 검증하고 저장 |
| `400` · `401` · `403` | 멈추고 키와 요청 확인 |
| `429` · `500` · `503` | 잠시 기다렸다 다시(Day 27) |
| 그 밖 | 멈추고 알려 주기(Day 29) |

## 8. 퀴즈

운세를 물었더니 `429`가 왔어요. 어떻게 할까요?

1. 주소를 고친다
2. 잠시 기다렸다가 다시 보낸다
3. 키를 새로 받는다

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**2번, 잠시 기다렸다가 다시 보낸다**예요. [`quiz.py`](quiz.py)로 확인해요.

```python
from kind import kind, should_retry

print(kind(429), should_retry(429))
```

```
요청을 고쳐야 함 True
```

400번대지만 다시 해 볼 만하다는 뜻이에요. 한도는 프로젝트 단위라 키를 새로 받아도 소용없어요.

</details>

## 9. 오늘의 미션

1. 브라우저로 주소 네 개를 불러 **상태 코드**와 **글 개수** 적기
2. `mission.py`를 만들어 `204` · `401` · `403` · `503`의 이름과 묶음 출력하기
3. 상태 코드 다섯 개(`200` · `400` · `404` · `429` · `500`)의 뜻을 **내 말로** `day24/notes.md`에 적고 커밋하기. 영상 댓글에 `Day 24 완료` 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

1. 3번의 표와 같으면 돼요. `200` 세 번, `404` 한 번이에요.
2. [`mission_example.py`](mission_example.py)

```python
from http import HTTPStatus
from kind import kind

for code in [204, 401, 403, 503]:
    print(code, HTTPStatus(code).phrase, "→", kind(code))
```

```
204 No Content → 성공
401 Unauthorized → 요청을 고쳐야 함
403 Forbidden → 요청을 고쳐야 함
503 Service Unavailable → 서버 쪽 문제
```

3. 뜻은 4번의 표를 참고하되, 외운 말보다 내가 알아듣는 말이 좋아요.

</details>

미션까지 마치면 커밋으로 기록해요.

```
git add day24
git commit -m "Day 24: 상태 코드 읽기"
```

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| Network 목록이 비어 있어요 | 주소를 먼저 넣고 개발자 도구를 나중에 열었어요 | 개발자 도구를 연 채로 주소를 다시 넣거나 새로 고침 |
| `favicon.ico` 줄이 함께 보여요 | 브라우저가 탭 그림을 따로 부탁한 거예요(정상) | `posts`나 `1`처럼 내가 넣은 주소의 줄만 보기 |
| Status가 `304`예요 | 브라우저가 전에 받아 둔 답을 다시 쓴 거예요 | 내용은 같아요. `200`을 보고 싶으면 Network 탭의 **Disable cache**를 켜고 새로 고침 |
| `/posts/1`인데 `404`가 나와요 | 주소 철자가 틀렸어요 | `post`가 아니라 `posts`인지 확인 |
| `ModuleNotFoundError: No module named 'kind'` | `kind.py`가 `day24` 폴더에 없어요 | `quiz.py` · `mission.py`와 `kind.py`를 같은 `day24` 폴더에 두기 |
| `ImportError: cannot import name 'HTTPStatus' from 'http'` | 내 폴더에 `http.py`라는 파일을 만들었어요 | 파일 이름을 `status.py`로 바꾸기 |
| `ValueError: 999 is not a valid HTTPStatus` | 없는 상태 코드를 넣었어요(`oops.py`에서는 정상) | 다른 파일에서 나오면 숫자를 확인 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day24/kind.py`가 있는지 확인 |

## 파일

- [`status.py`](status.py): 상태 코드의 공식 이름 여섯 개(영상과 같음)
- [`kind.py`](kind.py): 도장 분류와 "다시 해 볼 만한가"(영상과 같음)
- [`oops.py`](oops.py): 일부러 틀려 보기
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day24_slides.pdf`](day24_slides.pdf): 영상 슬라이드 20장(PDF)

## 내일 · Day 25

**Python으로 API 호출하기**예요. 연습용 API를 파이썬으로 부른 뒤, Gemini에게 첫 질문을 한 번 보내요. `.env`에 Gemini 키(Day 19)가 있는지 미리 확인해 두세요.
