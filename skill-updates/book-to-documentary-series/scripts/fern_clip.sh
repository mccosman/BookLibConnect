#!/usr/bin/env bash
# Fern Clip: turn one Fern-style still into a finished 9 s Fern clip (grade + camera move + flicker).
# Usage: fern_clip.sh <still.png> <out.mp4> [color] [move] [seconds]
#   color: teal (default) | amber | red | blue | purple | neutral
#   move:  push (default) | drift | glide | still
#   seconds: default 9
set -euo pipefail
IN="${1:?still}"; OUT="${2:?out.mp4}"; COLOR="${3:-teal}"; MOVE="${4:-push}"; SEC="${5:-9}"
D=$((SEC*24))

BASE="format=gbrp,split[a][b];[b]curves=all='0/0 0.55/0 1/1',gblur=sigma=40[g];[a][g]blend=all_mode=screen:all_opacity=0.40"
TAIL="curves=all='0/0.05 0.5/0.50 1/0.96',rgbashift=rh=-2:bh=2:edge=smear,vignette=angle=PI/3.6"
case "$COLOR" in
  teal)    SOAK="colorchannelmixer=rr=0.32:rg=0.28:rb=0.08:gr=0.05:gg=0.95:gb=0.12:br=0.05:bg=0.30:bb=0.90,eq=saturation=1.35" ;;
  amber)   SOAK="colorchannelmixer=rr=1.00:rg=0.22:rb=0.00:gr=0.15:gg=0.72:gb=0.05:br=0.05:bg=0.15:bb=0.38,eq=saturation=1.2" ;;
  blue)    SOAK="colorchannelmixer=rr=0.30:rg=0.15:rb=0.10:gr=0.05:gg=0.55:gb=0.25:br=0.10:bg=0.30:bb=1.05,eq=saturation=1.3" ;;
  purple)  SOAK="colorchannelmixer=rr=0.75:rg=0.10:rb=0.20:gr=0.05:gg=0.40:gb=0.15:br=0.20:bg=0.15:bb=0.95,eq=saturation=1.3" ;;
  red)     SOAK="colorchannelmixer=rr=1.10:rg=0.30:rb=0.10:gr=0.05:gg=0.15:gb=0.05:br=0.05:bg=0.10:bb=0.15" ;;
  neutral) SOAK="eq=saturation=0.85" ;;
  *) echo "color: teal|amber|red|blue|purple|neutral" >&2; exit 1 ;;
esac
case "$MOVE" in
  push)  ZP="z='1.02+0.13*on/$D':x='(iw-iw/zoom)*0.5':y='(ih-ih/zoom)*0.45'" ;;
  drift) ZP="z='1.08':x='(iw-iw/zoom)*(0.25+0.5*on/$D)':y='(ih-ih/zoom)*0.5'" ;;
  glide) ZP="z='1+0.14*on/$D':x='(iw-iw/zoom)*0.5':y='(ih-ih/zoom)*(0.40-0.10*on/$D)'" ;;
  still) ZP="z='1.02':x='(iw-iw/zoom)*0.5':y='(ih-ih/zoom)*0.5'" ;;
  *) echo "move: push|drift|glide|still" >&2; exit 1 ;;
esac
# warm lamps/fire stay warm inside teal/amber shots; red-on-black stays pure
KEEPWARM=0.6; [ "$COLOR" = red ] && KEEPWARM=0
FLICKER="eq=brightness='0.010*sin(2*PI*t*1.3)+0.007*sin(2*PI*t*3.7)':eval=frame"

ffmpeg -hide_banner -loglevel error -y -loop 1 -i "$IN" -filter_complex \
  "[0]scale=3840:2160:flags=lanczos,$BASE,split[o][s];[o]curves=all='0/0 0.72/0 1/1',gblur=sigma=6,format=gbrp[warm];[s]$SOAK,format=gbrp[soaked];[soaked][warm]blend=all_mode=screen:all_opacity=$KEEPWARM,$TAIL,format=yuv420p,zoompan=$ZP:d=$D:s=1920x1080:fps=24,$FLICKER" \
  -frames:v $D -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -movflags +faststart "$OUT"
echo "done: $OUT ($COLOR, $MOVE, ${SEC}s)"
