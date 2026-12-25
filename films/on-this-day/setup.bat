@echo off
setlocal enableextensions
chcp 65001 >nul
cd /d "%~dp0"
title Towering V2 - setup
if exist tools_win\ready.txt del tools_win\ready.txt
set "BV=5.1.2"
set "BZ=blender-%BV%-windows-x64"
set "BDIR=%~dp0tools_win\blender"
echo.
echo  Towering V2 setup. About 700 MB to download, nothing is installed outside this folder.
echo.
if not exist tools_win mkdir tools_win

if exist "%BDIR%\blender.exe" goto have_blender
echo [1/4] Downloading Blender %BV% (portable)...
curl.exe -L --fail --retry 3 -o "tools_win\%BZ%.zip" "https://download.blender.org/release/Blender5.1/%BZ%.zip"
if errorlevel 1 goto net_error
echo       Unpacking...
tar.exe -xf "tools_win\%BZ%.zip" -C tools_win
if errorlevel 1 goto unzip_error
ren "tools_win\%BZ%" blender
if not exist "%BDIR%\blender.exe" goto unzip_error
del "tools_win\%BZ%.zip"
:have_blender
echo [1/4] Blender ready.

set "PY=%BDIR%\5.1\python\bin\python.exe"
if not exist "%PY%" goto py_error
for %%P in ("%PY%") do copy /y "%BDIR%\blender.crt\vcruntime140*.dll" "%%~dpP" >nul 2>nul
echo [2/4] Python libraries...
"%PY%" -m ensurepip --upgrade >nul 2>nul
"%PY%" -m pip install --disable-pip-version-check --no-warn-script-location --upgrade --target "%~dp0tools_win\site" -r requirements-lock.txt
if errorlevel 1 goto pip_error

echo [3/4] Chromium for the Arabic type layer...
set "PYTHONPATH=%~dp0tools_win\site"
set "PYTHONUTF8=1"
set "PLAYWRIGHT_BROWSERS_PATH=%~dp0tools_win\browsers"
"%PY%" -m playwright install chromium
if errorlevel 1 goto net_error

echo [4/4] Checking the graphics card and the project...
"%BDIR%\blender.exe" -b --python-exit-code 3 --python pipeline\check_gpu.py
if errorlevel 1 goto gpu_error
"%PY%" pipeline\check_project.py
if errorlevel 1 goto check_error
echo ok> tools_win\ready.txt
echo.
if /i "%~1"=="auto" exit /b 0
echo  Setup finished. Now run RENDER.bat
echo.
pause
exit /b 0

:net_error
echo.
echo  Download failed. Check the internet connection and run setup.bat again: it continues where it stopped.
goto fail
:unzip_error
echo.
echo  Blender could not be unpacked. Delete the tools_win folder and run setup.bat again.
goto fail
:py_error
echo.
echo  Blender's Python was not found. Delete the tools_win folder and run setup.bat again.
goto fail
:pip_error
echo.
echo  Python libraries could not be installed. Run setup.bat again.
goto fail
:gpu_error
echo.
echo  No usable NVIDIA GPU was found. Install the current NVIDIA driver (575 or newer), restart the PC, then run setup.bat again.
goto fail
:check_error
echo.
echo  The project check found a problem, see the lines above.
:fail
pause
exit /b 1
