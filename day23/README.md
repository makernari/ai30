# Day 23 · HTTP: 요청과 응답으로 주고받는 편지

**3부 HTTP와 API** 첫날이에요. 실습 폴더 `AI-Dev-30`에서 이어 가요. 우리 운세 프로그램이 Gemini에게 질문을 보내려면, 인터넷으로 편지를 주고받는 약속인 **HTTP**부터 알아야 해요. 오늘 만들 것은 프로그램이 아니라 **읽는 눈**이에요. 브라우저의 개발자 도구로 요청 한 통과 답장 한 통을 직접 열어 봐요.

> 오늘은 API 키가 필요 없어요. 화면에 나오는 키는 전부 연습용 **가짜 키** `AIzaSy-FAKE-0000-DEMO-KEY-1234`예요.

## 0. 그림으로 먼저 — 운세 가게에 편지로 주문

| 운세 가게 | HTTP | 하는 일 |
|---|---|---|
| 고슴도치 손님 | **클라이언트** | 부탁하는 쪽. 내 브라우저도, 앞으로 만들 운세 프로그램도 클라이언트예요 |
| 코비의 가게 | **서버** | 부탁을 들어주는 쪽. 연습용 게시판, 나중에 만날 Gemini |
| 주문 편지 | **요청** | 손님이 가게 우편함에 넣어요 |
| 도장 찍힌 답장 | **응답** | 코비가 도장을 찍어 돌려줘요 |

**요청 편지의 네 칸**

| 칸 | 이름 | 오늘의 예 |
|---|---|---|
| 1. 받는 곳 | 주소 = **URL** | `https://jsonplaceholder.typicode.com/posts/1` |
| 2. 부탁의 종류 | **메서드** | `GET` = 보여 주세요 |
| 3. 딱지 | **헤더** | 받고 싶은 형식, 보낸 프로그램 |
| 4. 속지 | **본문** | GET은 보통 비어 있어요 |

여기서 메서드는 Day 14에서 배운 클래스의 메서드와 이름만 같고 뜻은 달라요.

**답장의 세 칸**

| 칸 | 이름 | 오늘의 예 |
|---|---|---|
| 1. 도장 | **상태 코드** | `200` 잘 됐어요 · `404` 못 찾았어요 |
| 2. 딱지 | **헤더** | `content-type: application/json; charset=utf-8` |
| 3. 속지 | **본문** | 정말 받고 싶었던 내용(JSON) |

답장은 **도장 먼저 → 그다음 속지** 순서로 읽어요.

## 1. 매일 시작 순서

1. VS Code로 `AI-Dev-30` 폴더를 열어요.
2. 메뉴 **Terminal → New Terminal**을 눌러요. 프롬프트 앞에 `(.venv)`가 보이면 준비 끝이에요.
   안 보이면 터미널을 닫고(휴지통 아이콘) 새로 열어 보세요.
   Windows에서 빨간 글씨가 나오면 [Day 3의 해결 방법](../day03/README.md#windows에서-가상-환경이-안-켜질-때)을 봐요. `python` 자리에 `.\.venv\Scripts\python.exe`를 넣어 실행해도 돼요.
3. 터미널에 아래 명령으로 오늘 폴더를 만들어요.

```
mkdir day23
```

## 2. 개발자 도구 열기

오늘 편지를 받아 줄 가게는 **JSONPlaceholder**예요. 연습하라고 열어 둔 가짜 게시판 서버라서 가입도 키도 필요 없어요. 브라우저는 Chrome이나 Edge를 써요.

1. 새 탭을 열고 **개발자 도구**를 켜요.
   - Windows: `F12`
   - macOS: `Cmd + Option + I`
2. 위쪽에서 **Network** 탭을 눌러요. 지금은 목록이 비어 있어요.
3. **그다음에** 주소를 넣어요.

개발자 도구는 **열려 있는 동안에만** 편지를 기록해요. 그래서 먼저 열고, 그다음에 주소를 넣어요.

> 영상은 Chrome **영어 화면**이에요. 한국어 화면에서는 탭 이름이 헤더 · 응답처럼 보일 수 있어요. 자리와 순서로 찾으면 돼요.

## 3. 첫 편지 보내기 — /posts/1

주소창에 넣고 엔터를 눌러요.

```
https://jsonplaceholder.typicode.com/posts/1
```

1. Network 목록에 `1`이라는 요청 한 줄이 생기고 **Status** 열에 `200`이 보여요. (`favicon.ico` 줄이 함께 보일 수 있어요. 브라우저가 탭 그림을 따로 부탁한 거라 신경 쓰지 않아도 돼요.)
2. 그 줄의 이름 `1`을 누르고 **Headers** 탭 맨 위 **General**을 봐요.

```
Request URL      https://jsonplaceholder.typicode.com/posts/1
Request Method   GET
Status Code      200 OK
```

3. 조금 내려 **Response headers**에서 **Content-Type** 한 줄만 찾아요.

```
Content-Type     application/json; charset=utf-8
```

   속지가 JSON이라는 뜻이에요. 뒤의 `utf-8`은 Day 16에서 본 글자 저장 방식이에요. 헤더 이름은 화면마다 `Content-Type`이나 `content-type`으로 보이는데 같은 헤더예요.

4. **Response** 탭을 눌러 속지를 열어요. Day 17에서 배운 그 JSON이에요.

```json
{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
  "body": "quia et suscipit\nsuscipit recusandae ..."
}
```

`title`과 `body`에는 연습용으로 채워 둔 외국어 문장이 들어 있어요. (`body`는 길어서 줄였어요. 전체는 [`run_log.txt`](run_log.txt))

## 4. URL은 네 조각 — url.py

```
https://jsonplaceholder.typicode.com/comments?postId=1
```

| 조각 | 이름 | 뜻 |
|---|---|---|
| `https` | 약속 (scheme) | 어떤 방식으로 주고받을지. 끝의 `s`는 오가는 편지를 암호화한다는 뜻 |
| `jsonplaceholder.typicode.com` | 가게 (host) | 편지를 받을 서버 |
| `/comments` | 창구 (path) | 가게 안에서 어느 창구로 갈지 |
| `postId=1` | 조건 (query) | 물음표 뒤, 창구에 함께 내미는 쪽지 |

`day23` 폴더에 [`url.py`](url.py)를 만들어 확인해요. 저장은 macOS `⌘S`, Windows `Ctrl+S`.

```python
from urllib.parse import urlsplit

url = "https://jsonplaceholder.typicode.com/comments?postId=1"
parts = urlsplit(url)
print("약속:", parts.scheme)
print("가게:", parts.netloc)
print("창구:", parts.path)
print("조건:", parts.query)
```

```
python day23/url.py
```

```
약속: https
가게: jsonplaceholder.typicode.com
창구: /comments
조건: postId=1
```

- `urlsplit`은 설치 없이 쓰는 파이썬 기본 도구예요. Python 3.14 이하에서도 결과가 같아요.
- `netloc`은 가게 이름이 들어 있는 조각이에요.
- 이 코드는 주소라는 **글자**를 나눠 볼 뿐, 편지를 보내지는 않아요. 파이썬으로 보내는 것은 Day 25에 해요.

## 5. 조건을 붙인 편지 — /comments?postId=1

방금 나눠 본 주소를, 개발자 도구를 연 채로 주소창에 넣어요.

- **Payload** 탭: 물음표 뒤의 조건이 `postId` `1`로 따로 정리돼 보여요.
- **Response** 탭: 1번 글의 댓글들이 대괄호 `[ ]` 안에 줄지어 있어요.

같은 가게라도 창구와 조건에 따라 답장 속지가 달라져요. 댓글이 몇 개인지는 미션에서 세어 봐요.

## 6. 일부러 틀려 보기 — /posts/9999

```
https://jsonplaceholder.typicode.com/posts/9999
```

그런 번호의 글은 없어요. **Status**가 `404`이고, **Response** 탭에는 빈 중괄호만 있어요.

```
{}
```

편지가 가다가 사라진 게 아니에요. 가게는 편지를 잘 받았고, **찾아봤는데 없다고 답장**한 거예요. 파이썬 에러는 맨 아래 줄부터, HTTP 답장은 **도장(상태 코드)부터** 읽어요. 숫자를 읽는 법은 Day 24에 자세히 배워요.

## 7. 어디를 보면 되나 — 한 장 정리

| 찾는 것 | 개발자 도구에서 보는 곳 |
|---|---|
| 상태 코드 | 목록의 **Status** 열 · **Headers** 탭 맨 위 |
| 헤더 | **Headers** 탭 아래쪽(Response headers · Request headers) |
| 주소의 조건 | **Payload** 탭 |
| 답장 본문 | **Response** 탭 |

헤더는 줄이 많지만 두 가지만 기억하세요. 속지의 형식인 `content-type`, 그리고 키를 담는 헤더(Gemini는 `x-goog-api-key`, Day 25에 써요).

곧 Gemini에 보낼 편지도 같은 네 칸이에요. 주소, 메서드 `POST`, 헤더(키 · `Content-Type`), 본문(모델 이름과 질문).

## 8. 퀴즈

아래 코드([`quiz.py`](quiz.py))의 주소에서 물음표 뒤 `sign=aquarius`는 무엇일까요?

```python
from urllib.parse import urlsplit

parts = urlsplit("https://example.com/fortune?sign=aquarius")
print(parts.path, parts.query)
```

1. 가게 주소
2. 창구(경로)
3. 조건(쿼리)

<details>
<summary>정답 (먼저 생각해 보고 열어 보세요)</summary>

**3번, 조건**(쿼리)이에요. 물음표 앞 `/fortune`까지가 창구, 뒤가 조건이에요.

```
/fortune sign=aquarius
```

</details>

## 9. 오늘의 미션

1. 개발자 도구로 `/posts/1`의 **상태 코드**와 **content-type** 찾기
2. 주소를 `/comments?postId=1`로 바꿔 Response 탭에서 답장 본문을 보고, **댓글이 몇 개인지** 세기
3. `mission.py`를 만들어 주소 두 개(`/posts/1`, `/posts?userId=1`)를 나눠 보기. 영상 댓글에 `Day 23 완료`와 내가 본 상태 코드 남기기

<details>
<summary>정답 예시 (먼저 해 보고 열어 보세요)</summary>

1. 상태 코드 `200`, content-type `application/json; charset=utf-8`
2. 댓글은 **5개**예요. `"id"`가 1부터 5까지 있어요.
3. [`mission_example.py`](mission_example.py)

```python
from urllib.parse import urlsplit

for url in ["https://jsonplaceholder.typicode.com/posts/1",
            "https://jsonplaceholder.typicode.com/posts?userId=1"]:
    parts = urlsplit(url)
    print(parts.netloc, "|", parts.path, "|", parts.query or "(조건 없음)")
```

```
jsonplaceholder.typicode.com | /posts/1 | (조건 없음)
jsonplaceholder.typicode.com | /posts | userId=1
```

`parts.query or "(조건 없음)"`은 조건이 비어 있으면 뒤의 글자를 대신 쓴다는 뜻이에요.

</details>

미션까지 마치면 커밋으로 기록해요.

```
git add day23
git commit -m "Day 23: URL 나눠 보기"
```

## 막히면

| 증상 | 이럴 때 | 고치기 |
|---|---|---|
| Network 목록이 비어 있어요 | 주소를 먼저 넣고 개발자 도구를 나중에 열었어요 | 개발자 도구를 연 채로 주소를 다시 넣거나 새로 고침 |
| 새 주소를 넣으니 앞의 요청 줄이 사라졌어요 | 새 페이지로 갈 때 목록을 새로 써요(정상) | 앞 줄도 남기고 싶으면 Network 탭의 **Keep log**를 켜기(버전에 따라 **Preserve log**) |
| Mac에서 `F12`를 눌러도 안 열려요 | Mac의 F12는 다른 기능일 수 있어요 | `Cmd + Option + I`(또는 `Fn + F12`) |
| 탭 이름이 영상과 달라요 | 브라우저가 한국어 화면이에요(정상) | 헤더 · 페이로드 · 응답처럼 비슷한 이름 찾기 |
| Payload 탭이 없어요 | 주소에 물음표 뒤 조건이 없어요(정상) | `/comments?postId=1`처럼 조건이 있는 요청을 누르기 |
| Status가 `304`예요 | 브라우저가 전에 받아 둔 답을 다시 쓴 거예요 | 내용은 같으니 그대로 보면 돼요. `200`을 보고 싶으면 Network 탭의 **Disable cache**를 켜고 새로 고침 |
| `404`가 나와요 | 주소의 창구나 번호가 틀렸어요 | `/posts/1` 철자 확인(`post`가 아니라 `posts`) |
| `ModuleNotFoundError: No module named 'urllib.parse'...` | 내 폴더에 `urllib.py`라는 파일을 만들었어요 | 파일 이름을 `url.py`로 바꾸기 |
| `No such file or directory` | 실습 폴더가 아닌 곳에서 실행했어요 | 터미널이 `AI-Dev-30`에 있는지, `day23/url.py`가 있는지 확인 |

## 파일

- [`url.py`](url.py): 오늘의 따라 하기 코드(영상과 같음)
- [`quiz.py`](quiz.py): 퀴즈 코드
- [`mission_example.py`](mission_example.py): 미션 정답 예시
- [`run_log.txt`](run_log.txt): 강의를 만들 때 실제로 실행한 기록
- [`day23_slides.pdf`](day23_slides.pdf): 영상 슬라이드 19장(PDF)

## 내일 · Day 24

**REST API**를 배워요. `GET` 말고 다른 메서드와 상태 코드 읽는 법을 익히고, 연습용 API 응답을 읽어 봐요.
