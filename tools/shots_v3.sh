#!/usr/bin/env bash
# Visual check for v3 (Weight Space Learning + Neuroethics): headless Chrome screenshots into plan/screenshots-v3/.
# Needs the site served at $BASE. ZH via ?lang=zh.
set -u
BASE=${BASE:-http://127.0.0.1:8940/}
OUT=plan/screenshots-v3
mkdir -p "$OUT"
shot() { # name size hash extra-flags...
  local name=$1 size=$2 hash=$3; shift 3
  local prof; prof=$(mktemp -d)
  timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
    --user-data-dir="$prof" --window-size="$size" --virtual-time-budget=15000 "$@" \
    --screenshot="$OUT/$name.png" "${BASE}?shot=$RANDOM${QS:-}$hash" >/dev/null 2>&1
  rm -rf "$prof"; echo "$OUT/$name.png"
}
for v in desktop:1440,900 phone:390,844; do
  n=${v%%:*}; s=${v#*:}
  shot "field-weights-$n" "$s" "#view=weights"
  shot "field-neuroethics-$n" "$s" "#view=society"
  QS=\&lang=zh shot "field-weights-zh-$n" "$s" "#view=weights"
  QS=\&lang=zh shot "field-neuroethics-zh-$n" "$s" "#view=society"
done
shot "field-weights-full-desktop" "1440,5000" "#view=weights"
shot "field-neuroethics-full-desktop" "1440,5000" "#view=society"
shot "home-desktop" "1440,900" ""
