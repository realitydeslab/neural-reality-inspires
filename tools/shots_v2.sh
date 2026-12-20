#!/usr/bin/env bash
# Visual check: headless Chrome screenshots of the local site into plan/screenshots-v2/.
# Needs the site served at $BASE (./serve.sh). ZH via ?lang=zh, dark via ?theme=dark.
set -u
BASE=${BASE:-http://127.0.0.1:8939/}
OUT=plan/screenshots-v2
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
  shot "home-$n" "$s" ""                       
  shot "field-convergence-$n" "$s" "#view=convergence" 
  shot "field-decoding-$n" "$s" "#view=decoding"   
  shot "field-connectome-$n" "$s" "#view=connectome" 
  shot "groups-$n" "$s" "#view=orgs"           
  QS=\&lang=zh shot "home-zh-$n" "$s" ""                    
  QS=\&lang=zh shot "field-writing-zh-$n" "$s" "#view=writing" 
  QS=\&theme=dark shot "home-dark-$n" "$s" ""                  
  QS=\&theme=dark shot "groups-dark-$n" "$s" "#view=orgs"      
done
# tall full-page home for review
shot "home-full-desktop" "1440,6000" "" 
