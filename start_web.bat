@echo off
chcp 65001 > nul
echo ====================================
echo 웹 환율 변환기 실행
echo ====================================
echo.

echo Flask 설치 확인 중...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo Flask 설치 중...
    pip install -r requirements.txt
)

echo.
echo 서버 시작 중...
echo.
echo 브라우저에서 다음 주소로 접속하세요:
echo http://localhost:5000
echo.
echo PC: http://localhost:5000
echo 모바일 (같은 WiFi): http://[이 PC의 IP]:5000
echo.
echo 종료하려면 Ctrl+C를 누르세요.
echo.

python app.py
pause
