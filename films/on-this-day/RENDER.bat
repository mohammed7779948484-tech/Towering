@echo off
rem One double-click: prepares everything the first time, then renders the whole film. Run it again to continue.
setlocal enableextensions
chcp 65001 >nul
cd /d "%~dp0"
title Towering V2
if not exist "%~dp0pipeline\render.py" (
  echo.
  echo  Please extract the whole zip first: right-click the zip, "Extract All", then run RENDER.bat from the extracted folder.
  echo.
  pause
  exit /b 1
)
if not exist "tools_win\ready.txt" call "%~dp0setup.bat" auto
if not exist "tools_win\ready.txt" exit /b 1
call "%~dp0render-final.bat" %*
exit /b %errorlevel%
