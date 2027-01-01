@echo off
setlocal
cd /d "%~dp0"
call _env.bat nocheck
if not exist tools mkdir tools
echo === 1/3  Blender 5.3.1 portable (official build, about 400 MB) ===
if exist "%BLENDER%" goto ffm
curl.exe -L --fail --retry 5 -C - -o tools\blender.zip https://download.blender.org/release/Blender5.3/blender-5.3.1-windows-x64.zip || goto fail
certutil -hashfile tools\blender.zip SHA256 | findstr /i "7545c1e6e505297e8ba63d2cd6939daeba6c90c91946a8f6b7ef741e334b8005" >nul || ( echo [!] Blender download is damaged. Delete tools\blender.zip and run setup.bat again. & goto fail )
tar -xf tools\blender.zip -C tools || goto fail
ren tools\blender-5.3.1-windows-x64 blender || goto fail
del tools\blender.zip
:ffm
echo === 2/3  FFmpeg (gyan.dev essentials build) ===
if exist "%FFMPEG%" goto smoke
curl.exe -L --fail --retry 5 -o tools\ffmpeg.zip https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip || goto fail
if exist tools\ff_tmp rmdir /s /q tools\ff_tmp
mkdir tools\ff_tmp & tar -xf tools\ffmpeg.zip -C tools\ff_tmp || goto fail
for /d %%D in (tools\ff_tmp\ffmpeg-*) do move "%%D" tools\ffmpeg >nul
rmdir /s /q tools\ff_tmp & del tools\ffmpeg.zip
if not exist "%FFMPEG%" goto fail
:smoke
echo === 3/3  Smoke test: two frames on your GPU ===
"%BLENDER%" -b --python-exit-code 1 -P blender\render.py -- --gpu --preset still --spp 32 --frames 0,860 --out frames\smoke || goto fail
echo.
echo [OK] Ready. Look for the line "GPU OPTIX" above, then open frames\smoke to see the two test frames.
echo      Next: preview.bat  or  render-final.bat
( if /i not "%~1"=="auto" pause ) & exit /b 0
:fail
echo.
echo [X] Setup stopped. Read the message above, then run setup.bat again: it continues from where it stopped.
( if /i not "%~1"=="auto" pause ) & exit /b 1
