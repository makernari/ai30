# Day 30 · 미니 프로젝트 ③: 버셀로 공개하기와 30일 회고

**30일 도전의 마지막 날**이에요. 어제 만든 운세 웹 화면을 **Vercel(버셀)** 로 인터넷에 공개해서 친구의 휴대폰에서도 열어요. 키는 코드가 아니라 **환경 변수**로 등록해요. 오늘도 실습 폴더 `AI-Dev-30`에서 이어 가요.

> 화면의 계정 이름 `kobi`와 웹 주소는 **예시**예요. 진짜 키는 `.env`와 Vercel의 환경 변수에만 두고, 저장소 · 댓글 · 캡처 어디에도 올리지 마세요.

## 0. 그림으로 먼저: 광장에 운세 가게를

| 그림 | 우리 프로젝트 |
|---|---|
| ① 보관소에 있는 설계도 | GitHub 저장소 |
| ② 설계도대로 가게를 짓는 건축가 | Vercel, 가게를 여는 일이 **배포** |
| ③ 금고에 직접 넣는 열쇠 | 환경 변수에 등록하는 키 |
| ④ 주소 문패 | 누구나 여는 웹 주소 |

## 1. 올리기 전에 파일 두 개

둘 다 `fortune` 폴더 안에 만들어요.

[`fortune/requirements.txt`](fortune/requirements.txt) 재료 목록

```
fastapi==0.168.5
httpx==0.29.0
pydantic==2.14.4
python-dotenv==1.2.4
```

[`fortune/.python-version`](fortune/.python-version) 파이썬 버전 한 줄

```
3.15
```

적지 않으면 Vercel은 기본 버전인 3.12를 써요(2026-12-27 공식 문서). 이 과정의 코드는 3.15에서 확인했으니 맞춰 두는 게 안전해요.

## 2. 키 점검 세 가지

| 명령 | 이래야 정상 |
|---|---|
| `git status --short` | `.env`가 없음 |
| Mac `git ls-files \| grep -i env` / Windows `git ls-files \| findstr env` | 진짜 `.env`가 없음(`.env.example`은 괜찮아요) |
| `git grep -n "AIza"` | Day 19의 가짜 키만 나옴 |

`AIza`는 예시예요. **내 키의 앞 몇 글자**로 찾으세요. 진짜 키가 나오면 멈추고 [Day 22](../day22/) 순서대로 새 키부터 만들어요. 괜찮으면 올려요.

```
git add fortune
git commit -m "Day 30: 배포 준비"
git push
```

## 3. Vercel 가입

1. [vercel.com](https://vercel.com) → **Sign Up** → **Continue with GitHub**
2. 요금제를 물으면 개인용 무료 요금제 **Hobby**
3. GitHub 권한 창에서 **Only select repositories** → `ai-dev-30` 하나만 → **Install**

저장소 목록이 비어 있으면 **Configure GitHub App**을 눌러 3번 창을 다시 열어요.

## 4. fortune 폴더만 골라 배포

1. **New Project**에서 내 저장소 옆의 **Import**
2. 앱을 여러 개 찾았다는 안내가 나오면, 목록에서 `fortune` 줄의 **Import single project**
3. **Root Directory**가 `fortune`, 종류가 **FastAPI**인지 확인
4. 환경 변수 칸은 **일부러 비워 두고** **Deploy**

## 5. 일부러 틀려 보기: 키가 없어요

**Visit**으로 열어 운세 보기를 누르면 `서버에 GEMINI_API_KEY가 없어요`가 나와요. `.env`를 GitHub에 올리지 않았으니 이게 맞아요.

## 6. 배포용 키 만들고 등록하기

1. [Google AI Studio의 API 키 페이지](https://aistudio.google.com/api-keys)에서 키를 **하나 더** 만들어요. **결제를 연결하지 않은 프로젝트**를 고르면 무료 등급 안에서만 쓰여요.
2. Vercel 내 프로젝트의 **Environment Variables**에서 추가하기를 눌러요.

| 칸 | 넣는 것 |
|---|---|
| Key | `GEMINI_API_KEY` (변수의 **이름**) |
| Value | 진짜 키 |
| 종류 | Secret |
| 환경 | Production |

이 화면은 캡처하지 마세요. `FORTUNE_OFFLINE`은 넣지 않아요.

3. 등록만으로는 바뀌지 않아요. **Deployments** → 맨 위 배포의 점 세 개 → **Redeploy** → 확인 창에서 한 번 더 **Redeploy**

## 7. 친구에게는 짧은 주소를

| 주소 | 누가 열 수 있나 |
|---|---|
| `이름.vercel.app` | 누구나 |
| `이름-긴글자-계정.vercel.app` | Vercel에 로그인한 나(그 배포 하나만 가리켜요) |

## 8. 받은 답을 자정까지 보관하기(캐시)

누가 누르든 내 키의 무료 한도를 써요. 그래서 한 번 받은 답을 보관해 뒀다가 다시 꺼내 줘요. 이걸 **캐시**라고 해요.

| 가게 진열대 | 우리 서비스 |
|---|---|
| 첫 손님이 물병자리를 주문하면 | 서버가 Gemini에 다녀오고 답을 보관해요 |
| 다음 손님부터 | 보관한 답을 바로 줘요 |
| 자정이 지나면 | 보관한 답을 버리고 새 운세를 받아요 |

화면이 AI를 바로 부르지 않고 **우리 서버를 거치기 때문에** 할 수 있는 일이에요. 별자리는 열두 개뿐이라 손님이 많아도 하루에 열두 번쯤만 다녀오면 돼요.

[`fortune/app.py`](fortune/app.py)에서 다섯 줄을 손봐요.

```python
import time
```

```python
from fastapi import FastAPI, HTTPException, Response
```

```python
def fortune(sign: str, response: Response) -> Fortune:
```

```python
    left = 86400 - (int(time.time()) + 9 * 3600) % 86400  # 한국 시간으로 오늘이 몇 초 남았는지
    response.headers["Cache-Control"] = f"public, s-maxage={left}"
    return card
```

- `86400`은 하루를 초로 센 수, `9 * 3600`은 한국 시간이 세계 표준보다 빠른 아홉 시간이에요.
- `s-maxage`는 이 답을 몇 초 동안 보관해도 되는지 알려 주는 값이에요. [Vercel이 이 헤더를 읽고](https://vercel.com/docs/caching/cache-control-headers) 답을 보관해요. 내 컴퓨터에서 켠 서버에서는 보관되지 않아요.
- 새로 배포하면 보관한 답은 비워져요.

고친 코드는 푸시만 하면 저절로 다시 배포돼요.

```
git add fortune/app.py
git commit -m "Day 30: 자정까지 답 보관"
git push
```

## 9. 링크를 보내면 그림이 뜨게 하기

[`fortune/web/index.html`](fortune/web/index.html)의 `head` 안에 세 줄을 더해요. 안티그래비티에게 부탁해도 좋아요([`프롬프트.md`](../day29/프롬프트.md)의 8).

```html
<meta property="og:title" content="AI 오늘의 운세">
<meta property="og:description" content="별명과 생일을 넣으면 오늘의 운세를 알려 드려요">
<meta property="og:image" content="https://내주소.vercel.app/img/cover.jpg">
```

`내주소`를 **내 주소로 꼭 바꾸세요.** 그림 주소는 `https://`부터 전체를 적어야 해요. 푸시하고 배포가 끝나면 메신저에서 나에게 주소를 보내 확인해요. 전에 보낸 적이 있는 주소라면 메신저가 옛 모습을 잠시 기억할 수 있어요.

## 10. 확장 예시: 사주풀이를 만든다면

만들 수는 있지만 정확도와 무료 한도, 개인정보를 조심해야 해요. AI에게 일주를 아홉 번 물었더니 한 번만 맞았어요. 까닭과 계산 코드는 [`extra_saju`](extra_saju/)에 있어요.

## 11. 최종 점검표

- [ ] 푸시하고 Pull Request로 병합할 수 있다 ([Day 21](../day21/))
- [ ] 충돌을 고치고, 키가 올라가면 새 키부터 만든다 ([Day 22](../day22/))
- [ ] 요청과 응답의 칸을 읽을 수 있다 ([Day 23](../day23/))
- [ ] 메서드와 상태 코드를 읽을 수 있다 ([Day 24](../day24/))
- [ ] Python으로 GET과 POST를 보내고 Gemini에 질문할 수 있다 ([Day 25](../day25/))
- [ ] `await`와 `gather`로 함께 기다릴 수 있다 ([Day 26](../day26/))
- [ ] 시간 제한과 재시도를 넣고 pytest로 확인할 수 있다 ([Day 27](../day27/))
- [ ] 호출, 검증, 저장으로 나눈 CLI를 만들 수 있다 ([Day 28](../day28/))
- [ ] AI에게 화면을 부탁하고 결과를 직접 점검할 수 있다 ([Day 29](../day29/))
- [ ] 키를 안전하게 등록하고 인터넷에 배포할 수 있다 (오늘)

## 마지막 미션

1. 내 운세 가게를 배포하고 휴대폰에서 열어 보기
2. 내 `README.md`에 웹 주소를 한 줄 더하고 푸시하기([예시](README_example.md))
3. 영상 댓글에 `Day 30 완료`와 가장 기억에 남는 날 한 줄 남기기(웹 주소는 원하는 분만, 키는 절대 쓰지 않기)

## 퀴즈

Vercel에 키를 등록하고 저장했는데 여전히 키가 없다고 나와요. 이름의 철자는 맞아요. ① 키를 새로 만든다 ② 다시 배포한다 ③ 키를 코드에 적는다

<details><summary>정답 보기</summary>

**②** 환경 변수는 새로 배포할 때 들어가요. ③은 절대 안 돼요. 코드에 적은 키는 GitHub까지 따라가요.

</details>

## 막히면

| 증상 | 볼 곳 |
|---|---|
| 푸시했는데 배포가 막혀요 | `git config user.email`이 내 GitHub 계정의 이메일과 같은지. 비공개 저장소는 Vercel 계정 주인의 커밋만 배포돼요 |
| 앱을 찾지 못한대요 | Root Directory가 `fortune`인지 |
| `서버에 GEMINI_API_KEY가 없어요` | 이름의 철자, 그리고 다시 배포했는지 |
| 링크 그림이 안 떠요 | 그림 주소가 `https://내 짧은 주소/img/cover.jpg`인지, 브라우저에서 그 주소가 열리는지 |
| `AI에게 답을 받지 못했어요` | 키 값이 맞는지, 무료 한도를 다 쓰지 않았는지 |
| 친구에게 로그인 화면이 나와요 | 긴 주소를 보냈어요. 짧은 주소를 보내세요 |

그만두고 싶을 때는 Vercel에서 프로젝트를 지우고, AI Studio에서 배포용 키도 지우세요.

메뉴 이름과 요금제 조건은 바뀔 수 있어요. 2026년 12월 27일 기준이고, 최신 내용은 [Vercel 공식 문서](https://vercel.com/docs/frameworks/backend/fastapi)를 보세요.

## 파일

- [`fortune/`](fortune/): 배포할 때 필요한 완성본(`docs/`와 `shrink.py`는 [Day 29](../day29/fortune/)에 있어요). `web/index.html`의 `내주소`만 바꾸면 돼요
- [`extra_saju/`](extra_saju/): 사주풀이 확장 예시
- [`README_example.md`](README_example.md): 내 저장소 README 예시
- [`.env.example`](.env.example) · [`run_log.txt`](run_log.txt): 실제 실행 기록
- [`day30_slides.pdf`](day30_slides.pdf): 영상 슬라이드 29장(PDF)

## 더 해 보고 싶다면

- [`extra_tests`](../extra_tests/): 운세 CLI에 자동 테스트 열 개와 오류 처리 더하기
- [`extra_submit`](../extra_submit/): README를 쓰고, 새 폴더에 내려받아 다시 실행해 보기

서른 날 완주, 진심으로 축하해요.
