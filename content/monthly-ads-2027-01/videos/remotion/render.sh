#!/usr/bin/env bash
# Render the January 2027 shorts and their cover stills into ../out/.
# Usage (from videos/remotion/):  bash render.sh          # all four
#                                 bash render.sh 01 06    # only those days
# First time: npm ci (or npm i). Audio beds come from: python3 -I scripts/make_audio.py
set -euo pipefail
cd "$(dirname "$0")"
OUT=../out
mkdir -p "$OUT"
# day  composition id        file slug           cover frame
JOBS="01 Day01-LaterList day-01-later-list 75
03 Day03-ACFilterHeat day-03-ac-filter-heat 60
06 Day06-NightDrip day-06-night-drip 48
09 Day09-PhotoReport day-09-photo-report 70
11 Day11-HeatSmell day-11-heat-smell 75
15 Day15-DoorPush day-15-door-push 40
17 Day17-MarbleShine day-17-marble-shine 60
20 Day20-PhotoSteps day-20-photo-steps 30
22 Day22-RamadanReady day-22-ramadan-ready 75
24 Day24-FloorGlass day-24-floor-glass 75
27 Day27-KitchenMixer day-27-kitchen-mixer 75
29 Day29-WallTouchUp day-29-wall-touch-up 75"
want="${*:-01 03 06 09 11 15 17 20 22 24 27 29}"
[ -f public/audio/day-01.wav ] || python3 -I scripts/make_audio.py
[ -f public/audio/day-11.wav ] || python3 -I scripts/make_audio_b1.py
[ -f public/audio/day-22.wav ] || python3 -I scripts/make_audio_b2.py
echo "$JOBS" | while read -r day id slug cover; do
  case " $want " in *" $day "*) ;; *) continue ;; esac
  echo "== $id -> $OUT/$slug.mp4"
  npx remotion render "$id" "$OUT/$slug.mp4" --log=error
  npx remotion still "$id" "$OUT/$slug-cover.png" --frame="$cover" --log=error
done
