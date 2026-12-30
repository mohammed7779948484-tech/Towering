#!/usr/bin/env bash
# Day 03 v3: cut, crop and retime the real clips from the read-only originals into public/v2/day-03v3/.
# Retimes use ffmpeg minterpolate (motion-compensated interpolation of the real frames, not generation).
# Usage: bash prep.sh <tiktok-source dir> <out dir>
set -euo pipefail
SRC=${1:-/mnt/project-files/towering-monthly/tiktok-source}
OUT=${2:-public/v2/day-03v3}
mkdir -p "$OUT"
H47="$SRC/hq/home47-orig.mp4"
ACS="$SRC/ac-short.mp4"
ENC=(-an -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 -movflags +faststart)
MI="minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
# cut <id> <src> <ss> <dur> <crop w:h:x:y or full> <rate>
cut() {
  local id=$1 src=$2 ss=$3 dur=$4 crop=$5 rate=$6
  local vf="fps=30"
  [ "$crop" != full ] && vf="$vf,crop=$crop"
  vf="$vf,scale=1080:1920:flags=lanczos,setsar=1"
  if [ "$rate" != 1 ]; then vf="$vf,setpts=PTS/$rate,$MI"; fi
  ffmpeg -v error -y -ss "$ss" -t "$dur" -i "$src" -vf "$vf" "${ENC[@]}" "$OUT/$id.mp4"
  echo "$id: $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$OUT/$id.mp4") frames"
}
cut H11-open   "$H47" 20.78 1.72 full            0.55   # closed unit, technician from behind (opening)
cut H05-wide   "$H47" 7.22  2.18 460:818:100:340 0.55   # panel lifted, filter bays (no head in x 100-560)
cut H05-close  "$H47" 7.22  2.18 360:640:160:440 0.55   # same take, tighter on the filter bays
cut H08-bag    "$H47" 14.35 1.50 580:1031:60:520 1      # wash bag over the unit, no head in crop
cut A02-mist   "$ACS" 5.55  1.45 306:544:270:140 1      # spray mist in the bag; faces and switch plates outside crop
cut H10-coil   "$H47" 18.62 1.76 full            0.81   # bag off, washed coil, from behind
cut H06-hands  "$H47" 10.25 1.25 460:818:100:420 0.77   # hands and screwdriver at the opened unit; head outside crop
cut A04-heater "$ACS" 14.85 1.95 340:604:230:20  1      # technician at the water heater, from behind; wall hose/cable and logo outside crop
cut H03-room   "$H47" 3.62  1.78 490:871:0:0     0.6    # the majlis AC, closed, nobody in crop (customer's photo)
