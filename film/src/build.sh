#!/usr/bin/env bash
# ./src/build.sh           rebuild everything     ./src/build.sh ending    after changing PRICE in src/config.py
set -e; cd "$(dirname "$0")/.."; PY=${PY:-python3}
if [ "$1" = ending ]; then $PY src/render.py --ending; else [ -f audio/voice/takes.json ] && $PY src/voice.py; $PY src/score.py; $PY src/mix.py; $PY src/render.py --fresh; fi
