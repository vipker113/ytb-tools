#!/usr/bin/env bash
# Encode a story render: frames + narrator voice + music bed (ducked under the voice) + sparse SFX cues.
# cues.txt lines: file|startSec|gainDb|maxLenSec[|loop]   (loop = ambience bed repeated to fill maxLen)
# Usage: scripts/encode_story_3d.sh <framesDir> <out.mp4> <voice.wav> <music.wav> <cues.txt> [musicDb=-20] [mood="15.0-21.2"]
#   mood: time range where the music is muffled (lowpass) for a "something weird" section; "" to disable
set -euo pipefail
FRAMES="$1"; OUT="$2"; VOICE="$3"; MUSIC="$4"; CUEFILE="$5"; MUSIC_DB="${6:--20}"; MOOD="${7:-}"
SFX="$(cd "$(dirname "$0")/.." && pwd)/public/kairo-stickman/sfx"
mkdir -p "$(dirname "$OUT")"
NF=$(ls "$FRAMES" | grep -c '^f_.*\.jpg$')
DUR=$(python3 -c "print(round($NF/30, 3))")

inputs=(-framerate 30 -i "$FRAMES/f_%04d.jpg" -i "$VOICE" -i "$MUSIC")
moodf=""
if [[ -n "$MOOD" ]]; then a=${MOOD%-*}; b=${MOOD#*-}; moodf=",lowpass=f=700:enable='between(t,$a,$b)'"; fi
filters="[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:$DUR,asplit=2[v][vkey];"
filters+="[2:a]aresample=48000,aformat=channel_layouts=stereo,aloop=loop=-1:size=2e9,atrim=0:$DUR,volume=${MUSIC_DB}dB${moodf},afade=t=out:st=$(python3 -c "print(max(0,$DUR-1.2))"):d=1.2[mraw];"
filters+="[mraw][vkey]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[m];"
labels="[v][m]"; i=3; n=2
while IFS= read -r l; do
  [[ -z "$l" || "$l" == \#* ]] && continue
  IFS='|' read -r f start gain len mode <<<"$l"
  if [[ "$f" = /* ]]; then srcf="$f"; else srcf="$SFX/$f"; fi
  if [[ "$mode" == "loop" ]]; then inputs+=(-stream_loop -1 -i "$srcf"); else inputs+=(-i "$srcf"); fi
  ms=$(python3 -c "print(int(float('$start')*1000))")
  fade_d=$(python3 -c "L=float('$len'); print(f'{min(0.18, L*0.25):.3f}')")
  fade_st=$(python3 -c "L=float('$len'); d=min(0.18, L*0.25); print(f'{max(0, L-d):.3f}')")
  filters+="[$i:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$len,afade=t=out:st=${fade_st}:d=${fade_d},volume=${gain}dB,adelay=${ms}|${ms}[a$i];"
  labels+="[a$i]"; i=$((i+1)); n=$((n+1))
done < "$CUEFILE"
filters+="${labels}amix=inputs=$n:normalize=0,apad,atrim=0:$DUR,loudnorm=I=-14.0:TP=-1.5:LRA=9[aout]"

ffmpeg -y -loglevel error "${inputs[@]}" -filter_complex "$filters" \
  -map 0:v -map "[aout]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$DUR" "$OUT"
echo "wrote $OUT ($DUR s)"
