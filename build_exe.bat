@echo off
title Build YouTubeDownloader Standalone EXE
echo ==============================================
echo   Building YouTubeDownloader.exe (Standalone)
echo ==============================================
echo.

if not exist ".venv\Scripts\pyinstaller.exe" (
    echo [ERROR] Build environment .venv is missing.
    echo Create it with:
    echo   python -m venv .venv
    echo   .venv\Scripts\pip install -r requirements.txt pyinstaller
    pause
    exit /b 1
)

.venv\Scripts\pyinstaller.exe --noconfirm --clean YouTubeDownloader.spec
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] PyInstaller build failed!
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Built standalone executable at: dist\YouTubeDownloader.exe
pause
