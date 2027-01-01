@echo off
rem Only after editing timeline.json, audio\score.py or audio\mix.py: rebuilds the score, stems and master
setlocal
cd /d "%~dp0"
call _env.bat || exit /b 1
if not exist tools\pylibs "%PY%" -m pip install --target tools\pylibs -r requirements-edit.txt || exit /b 1
set "PYTHONPATH=%ROOT%tools\pylibs"
"%PY%" audio\score.py || exit /b 1
"%PY%" audio\mix.py || exit /b 1
