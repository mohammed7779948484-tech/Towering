@echo off
rem shared paths: everything lives inside this folder
set "ROOT=%~dp0"
set "BLENDER=%ROOT%tools\blender\blender.exe"
set "PY=%ROOT%tools\blender\5.3\python\bin\python.exe"
set "FFMPEG=%ROOT%tools\ffmpeg\bin\ffmpeg.exe"
set "FFPROBE=%ROOT%tools\ffmpeg\bin\ffprobe.exe"
set "PYTHONUTF8=1"
chcp 65001 >nul
if /i "%~1"=="nocheck" exit /b 0
if not exist "%BLENDER%" ( echo [!] Blender is missing. Run setup.bat first. & exit /b 1 )
if not exist "%FFMPEG%"  ( echo [!] FFmpeg is missing. Run setup.bat first. & exit /b 1 )
exit /b 0
