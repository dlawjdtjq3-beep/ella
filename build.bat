@echo off
chcp 65001 > nul
echo ====================================
echo 환율 변환 프로그램 빌드 스크립트
echo ====================================
echo.

echo [1/3] PyInstaller 설치 확인 중...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo PyInstaller가 설치되어 있지 않습니다. 설치 중...
    pip install pyinstaller
) else (
    echo PyInstaller가 이미 설치되어 있습니다.
)

echo.
echo [2/3] 실행 파일 생성 중...
pyinstaller --onefile --name "환율변환기" --clean converter.py

echo.
echo [3/3] 빌드 완료!
echo.
echo 실행 파일 위치: dist\환율변환기.exe
echo.
pause
