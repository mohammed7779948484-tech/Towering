@echo off
setlocal enableextensions
chcp 65001 >nul
cd /d "%~dp0"
title Towering V2 - preview render
set "PY=%~dp0tools_win\blender\5.1\python\bin\python.exe"
if not exist "%PY%" (
  echo  Run RENDER.bat first.
  pause
  exit /b 1
)
set "PLAYWRIGHT_BROWSERS_PATH=%~dp0tools_win\browsers"
set "PYTHONPATH=%~dp0tools_win\site"
set "PYTHONUTF8=1"
echo.
echo  Quick preview, 540x960. You can close this window at any time and run it again: finished frames are kept.
echo.
"%PY%" pipeline\render.py --profile preview --device OPTIX %*
if errorlevel 1 (
  echo.
  echo  The render stopped. The message above names the log file to look at. Running render-preview.bat again continues.
  pause
  exit /b 1
)
echo.
echo  Finished. The film is in the output folder.
if exist output explorer output
pause
