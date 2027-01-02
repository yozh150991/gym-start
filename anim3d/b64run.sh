#!/bin/bash
# b64run.sh — keep rendering 12-frame slices of the b64 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls b64_done | wc -l) -ge $(grep -c . b64.txt) ] && { echo ALLDONE; break; }
  ./b64slice.sh ${2:-6} 2>&1 | tail -1
done
