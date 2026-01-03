# 환율 변환기 (Web App)

달러와 일본 엔화를 원화로 또는 원화를 외화로 변환하는 웹 애플리케이션입니다.
PC와 모바일 모두에서 사용 가능한 반응형 디자인입니다.

## 주요 기능

- 💱 달러(USD) ↔ 원화(KRW) 변환
- 💴 엔화(JPY) ↔ 원화(KRW) 변환
- 🔄 양방향 변환 지원
- 📊 실시간 환율 정보 제공
- 🎨 버튼식 UI (터치 친화적)
- 📱 모바일/태블릿/PC 모두 지원
- ⬅ 단계별 뒤로가기 기능

## 로컬 실행 방법

### 방법 1: 배치 파일 사용 (Windows)

```bash
start_web.bat
```

더블클릭하면 자동으로 서버가 시작됩니다.

### 방법 2: 수동 실행

```bash
# 의존성 설치
pip install -r requirements.txt

# 서버 실행
python app.py
```

브라우저에서 `http://localhost:5000` 접속

## 모바일에서 접속하기

1. PC와 모바일이 같은 WiFi에 연결되어 있어야 합니다
2. PC의 IP 주소 확인:
   ```bash
   ipconfig
   # IPv4 주소를 확인하세요 (예: 192.168.0.10)
   ```
3. 모바일 브라우저에서 `http://[PC의 IP]:5000` 접속
   - 예: `http://192.168.0.10:5000`

## 배포 방법

### Vercel에 배포 (추천)

1. [Vercel](https://vercel.com) 회원가입
2. GitHub 저장소와 연결
3. 프로젝트 import
4. 자동으로 배포 완료!

### Heroku에 배포

```bash
# Heroku CLI 설치 후
heroku login
heroku create 앱이름
git push heroku main
```

### Render에 배포

1. [Render](https://render.com) 회원가입
2. New Web Service 선택
3. GitHub 저장소 연결
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`

## 프로젝트 구조

```
currency_converter/
├── app.py                 # Flask 서버
├── templates/
│   └── index.html        # HTML 템플릿
├── static/
│   ├── style.css         # 스타일시트
│   └── script.js         # JavaScript
├── requirements.txt      # Python 의존성
├── Procfile             # Heroku 배포 설정
├── start_web.bat        # Windows 실행 스크립트
├── converter.py         # CLI 버전 (백업)
└── README.md
```

## 기술 스택

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **API**: exchangerate-api.com
- **배포**: Vercel / Heroku / Render

## 사용 방법

1. 웹사이트 접속
2. 실시간 환율 자동 로드
3. 달러 또는 엔화 버튼 클릭
4. 실시간 환율 사용 또는 수동 입력
5. 변환 방향 선택 (원화→외화 또는 외화→원화)
6. 금액 입력하면 자동 변환
7. 각 단계에서 뒤로가기 가능

## 스크린샷

- 반응형 디자인으로 모든 기기에서 최적화
- 그라데이션 배경과 모던한 UI
- 터치 친화적인 큰 버튼
- 실시간 환율 정보 표시

## 라이선스

MIT License

## 버전

v2.0.0 (2026-01-03) - Web Application
