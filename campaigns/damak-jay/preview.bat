@echo off
setlocal
cd /d "%~dp0"
call _env.bat || ( ( if /i not "%~1"=="auto" pause ) & exit /b 1 )
set TRY=0
:again
"%BLENDER%" -b --python-exit-code 1 -P blender\render.py -- --gpu --preset preview --out frames\preview_local
if errorlevel 1 ( set /a TRY+=1 & if %TRY% LSS 5 ( echo Resuming... & goto again ) else ( ( if /i not "%~1"=="auto" pause ) & exit /b 1 ) )
"%PY%" comp.py --frames frames\preview_local --size 540x960 --crf 18 --out renders\preview_local.mp4 || ( ( if /i not "%~1"=="auto" pause ) & exit /b 1 )
"%PY%" qa_scan.py renders\preview_local.mp4
"%PY%" qa_sheet.py renders\preview_local.mp4 review\local
if /i not "%~1"=="auto" start "" renders\preview_local.mp4
