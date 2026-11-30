#!/usr/bin/env bash
# Encode rendered Gấu Kairo frames to MP4 (1920x1080, 30fps) and mix timed SFX.
# Usage: scripts/encode_bear_3d.sh <framesDir> <out.mp4> [cues.txt]
#   cues.txt: one cue per line "file|startSec|gainDb|maxLenSec" (path relative to public/kairo-stickman/sfx), # comments ok
set -euo pipefail
FRAMES="$1"; OUT="$2"; CUEFILE="${3:-}"
SFX="$(cd "$(dirname "$0")/.." && pwd)/public/kairo-stickman/sfx"
mkdir -p "$(dirname "$OUT")"

# file | start sec | gain dB | max length sec
CUES=(
  "32_footsteps.mp3|0.0|-18|3.0"
  "129_cartoon_pop_clean.mp3|3.4|-14|1.2"
  "39_mystery_chime.mp3|7.0|-20|1.6"
  "03_ding_eureka.mp3|8.6|-14|1.4"
  "05_record_scratch.mp3|10.0|-12|0.65"
  "47_whoosh_soft.mp3|11.7|-16|1.6"
  "58_cartoon_boing.mp3|13.4|-15|1.5"
  "126_hand_claps_applause.mp3|13.5|-20|1.5"
)
if [[ -n "$CUEFILE" ]]; then
  CUES=()
  while IFS= read -r l; do [[ -z "$l" || "$l" == \#* ]] && continue; CUES+=("$l"); done < "$CUEFILE"
fi

inputs=(-framerate 30 -i "$FRAMES/f_%04d.jpg")
filters=""; labels=""
i=1
for cue in "${CUES[@]}"; do
  IFS='|' read -r f start gain len <<<"$cue"
  inputs+=(-i "$SFX/$f")
  ms=$(python3 -c "print(int(float('$start')*1000))")
  filters+="[$i:a]atrim=0:$len,afade=t=out:st=$(python3 -c "print(max(0,float('$len')-0.25))"):d=0.25,volume=${gain}dB,adelay=${ms}|${ms},aresample=48000[a$i];"
  labels+="[a$i]"
  i=$((i+1))
done
n=$((i-1))
filters+="${labels}amix=inputs=$n:normalize=0,apad,atrim=0:15,loudnorm=I=-16:TP=-1.5:LRA=11[aout]"

ffmpeg -y -loglevel error "${inputs[@]}" -filter_complex "$filters" \
  -map 0:v -map "[aout]" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 15 "$OUT"
echo "wrote $OUT"
