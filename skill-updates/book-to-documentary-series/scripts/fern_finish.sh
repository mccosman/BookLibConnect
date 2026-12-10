#!/usr/bin/env bash
# Fern Finish — post-processing pass that gives VideoExpress clips the fern "2018 cutscene" atmosphere:
# bloom, haze (lifted tinted blacks), desaturated grade, faint chromatic fringe, vignette, moving film grain.
#
# Usage:
#   tools/fern_finish.sh <input.mp4|image|folder> [world] [strength] [output]
#     world:    cold (default) | amber | night | neutral | sepia   (neutral = no tint, no desaturation)
#     strength: light | medium (default) | strong
#   A folder input processes every .mp4/.mov/.png/.jpg inside it into <folder>/_fern/.
#
# Examples:
#   tools/fern_finish.sh B-04.mp4                 -> B-04_fern.mp4 (cold, medium)
#   tools/fern_finish.sh B-04.mp4 amber light
#   tools/fern_finish.sh ~/Episode7/02-videos night strong
set -euo pipefail

IN="${1:?usage: fern_finish.sh <input|folder> [world] [strength] [output]}"
WORLD="${2:-cold}"
STRENGTH="${3:-medium}"
OUT="${4:-}"

case "$STRENGTH" in
  light)  BLOOM=0.18; GLOW_SIGMA=18; LIFT=0.035; SAT=0.92; GRAIN=6;  VIG="PI/6";   CA=1 ;;
  medium) BLOOM=0.28; GLOW_SIGMA=24; LIFT=0.055; SAT=0.85; GRAIN=9;  VIG="PI/5";   CA=1 ;;
  strong) BLOOM=0.40; GLOW_SIGMA=32; LIFT=0.08;  SAT=0.75; GRAIN=13; VIG="PI/4.2"; CA=2 ;;
  *) echo "strength must be light|medium|strong" >&2; exit 1 ;;
esac

# Shadow / midtone / highlight tint per chapter color world (colorbalance values).
case "$WORLD" in
  cold)    BAL="rs=-0.04:gs=0.00:bs=0.06:rm=-0.02:gm=0.00:bm=0.03:rh=0.00:gh=0.00:bh=0.02" ;;
  amber)   BAL="rs=0.10:gs=0.01:bs=-0.06:rm=0.08:gm=-0.01:bm=-0.07:rh=0.04:gh=0.01:bh=-0.04" ;;
  night)   BAL="rs=-0.06:gs=0.02:bs=0.05:rm=-0.04:gm=0.02:bm=0.03:rh=-0.01:gh=0.01:bh=0.01" ;;
  sepia)   BAL="rs=0.06:gs=0.03:bs=-0.05:rm=0.05:gm=0.02:bm=-0.05:rh=0.04:gh=0.02:bh=-0.03"; SAT=$(awk "BEGIN{print $SAT*0.6}") ;;
  neutral) BAL="rs=0:gs=0:bs=0"; SAT=1.0 ;;  # keeps the hot red accent at full strength
  *) echo "world must be cold|amber|night|neutral|sepia" >&2; exit 1 ;;
esac

# Highlights-only copy is blurred and screened back on top = bloom.
# Blacks are lifted (curves) then tinted (colorbalance) = haze.
FILTER="format=gbrp,split=2[base][hi];\
[hi]curves=all='0/0 0.62/0 1/1',gblur=sigma=${GLOW_SIGMA}[glow];\
[base][glow]blend=all_mode=screen:all_opacity=${BLOOM},\
curves=all='0/${LIFT} 0.5/0.5 1/0.97',\
colorbalance=${BAL},\
eq=saturation=${SAT},\
rgbashift=rh=-${CA}:bh=${CA}:edge=smear,\
vignette=angle=${VIG},\
noise=alls=${GRAIN}:allf=t+u,\
format=yuv420p"

process_one() {
  local src="$1" dst="$2"
  case "$(basename "$src")" in *_fern.*) echo "skip (already finished): $src"; return ;; esac
  local ext="${src##*.}"; ext="${ext,,}"
  case "$ext" in
    png|jpg|jpeg|webp)
      ffmpeg -hide_banner -loglevel error -y -i "$src" -filter_complex "$FILTER" -frames:v 1 "$dst" ;;
    *)
      ffmpeg -hide_banner -loglevel error -y -i "$src" -filter_complex "$FILTER" \
        -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart "$dst" ;;
  esac
  echo "done: $dst  (world=$WORLD strength=$STRENGTH)"
}

if [ -d "$IN" ]; then
  mkdir -p "$IN/_fern"
  shopt -s nullglob nocaseglob
  for f in "$IN"/*.{mp4,mov,png,jpg,jpeg,webp}; do
    b="$(basename "$f")"
    process_one "$f" "$IN/_fern/${b%.*}_fern.${b##*.}"
  done
else
  [ -n "$OUT" ] || OUT="${IN%.*}_fern.${IN##*.}"
  process_one "$IN" "$OUT"
fi
