@echo off
rem Only after editing timeline.json or blender\*.py: rebuilds blender\damak_jay.blend
setlocal
cd /d "%~dp0"
call _env.bat || exit /b 1
if not exist tools\pylibs "%PY%" -m pip install --target tools\pylibs -r requirements-edit.txt || exit /b 1
set "PYTHONPATH=%ROOT%tools\pylibs"
"%BLENDER%" -b --python-use-system-env --python-exit-code 1 -P blender\build.py || exit /b 1
echo [OK] Scene rebuilt. Delete the frames you changed from frames\preview_local and frames\final, then render again.
