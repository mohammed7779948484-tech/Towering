@echo off
setlocal
cd /d "%~dp0"
call _env.bat || ( ( if /i not "%~1"=="auto" pause ) & exit /b 1 )
"%PY%" verify.py renders\damak-jay-final-1080x1920.mp4 --size 1080x1920 --reference renders\preview_local.mp4
"%PY%" qa_scan.py renders\damak-jay-final-1080x1920.mp4
echo.
if /i not "%~1"=="auto" pause
