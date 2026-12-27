# AI 오늘의 운세 CLI

별명과 별자리를 넣으면 Gemini에게 물어 오늘의 운세 한 줄, 행운의 색, 행운의 숫자를 알려 주는 명령줄 프로그램입니다. 재미로 보는 운세예요.

## 준비

1. 이 저장소를 내려받고 VS Code로 폴더를 엽니다.
2. 가상 환경을 만들고 패키지를 설치합니다.

   ```
   python -m venv .venv
   pip install -r requirements.txt
   ```

3. `.env.example`을 복사해 `.env`를 만들고 내 Gemini 키를 넣습니다. `.env`는 저장소에 올리지 않습니다.

## 실행

```
python fortune/cli.py 코비 물병자리
python fortune/cli.py 코비 물병자리 --offline
```

`--offline`은 키 없이 저장해 둔 답으로 연습할 때 씁니다. 기록은 `fortune/data` 폴더에 날짜별 JSON과 `history.csv`로 쌓입니다.

## 테스트

```
pytest fortune -q
```

인터넷과 키 없이 돌아갑니다.

## 종료 코드

| 코드 | 뜻 |
|---|---|
| 0 | 성공 |
| 1 | 실행 실패(키 없음, 요청 실패, AI의 답이 약속과 다름) |
| 2 | 입력 오류(없는 별자리 등) |

## 알아 둘 것

- 만들고 확인한 환경: Python 3.15.2
- 별명은 내 컴퓨터에만 저장하고 AI에게 보내지 않습니다.
- 날마다 폴더(day02 ~ day27)는 30일 AI 개발 기초 실습 기록입니다.
