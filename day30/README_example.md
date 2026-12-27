# AI 오늘의 운세

별명과 생일을 넣으면 별자리를 찾아 Gemini가 지은 오늘의 운세 세 문장과 행운의 색, 행운의 숫자를 보여 주는 웹 서비스입니다. 재미로 보는 운세예요.

웹 주소: https://여기에-내-주소.vercel.app

## 내 컴퓨터에서 실행

1. 가상 환경을 만들고 켠 뒤 패키지를 설치합니다.

   ```
   python -m venv .venv
   pip install "fastapi[standard]" -r fortune/requirements.txt
   ```

2. `.env.example`을 복사해 `.env`를 만들고 내 Gemini 키를 넣습니다. `.env`는 저장소에 올리지 않습니다.
3. 서버를 켜고 http://127.0.0.1:8000 을 엽니다.

   ```
   fastapi dev fortune/app.py
   ```

키 없이 연습하려면 `.env`에 `FORTUNE_OFFLINE=1` 한 줄을 넣습니다. 터미널에서 쓰려면 `python fortune/cli.py 코비 물병자리`를 실행합니다.

## 알아 둘 것

- 만들고 확인한 환경: Python 3.15.2, FastAPI 0.168.5
- 별명과 생일은 서버로 보내지 않습니다. 서버에는 별자리만 갑니다.
- 받은 답은 그날 자정까지 보관해서 다시 씁니다.
- 배포는 Vercel이 `fortune` 폴더만 가져가서 합니다. 키는 Vercel의 환경 변수에 있습니다.
- 웹 화면은 기획서와 API 명세, 디자인 시안을 건네 Google Antigravity에게 부탁해 만들고 직접 점검했습니다.
