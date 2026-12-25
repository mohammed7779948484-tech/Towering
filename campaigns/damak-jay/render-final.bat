@echo off
setlocal
cd /d "%~dp0"
call _env.bat || ( ( if /i not "%~1"=="auto" pause ) & exit /b 1 )
echo Final 1080x1920. Close it at any time: finished frames are kept and the next run continues.
set TRY=0
:again
"%BLENDER%" -b --python-exit-code 1 -P blender\render.py -- --gpu --preset final --out frames\final
if errorlevel 1 ( set /a TRY+=1 & if %TRY% LSS 20 ( echo Resuming after an interruption... & ping -n 6 127.0.0.1 >nul & goto again ) else ( echo [X] The renderer keeps stopping. See the message above. & ( if /i not "%~1"=="auto" pause ) & exit /b 1 ) )
"%PY%" comp.py --frames frames\final --size 1080x1920 --crf 15 --preset slow --out renders\damak-jay-final-1080x1920.mp4 || ( ( if /i not "%~1"=="auto" pause ) & exit /b 1 )
call verify-final.bat %1
