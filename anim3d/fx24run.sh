#!/bin/bash
# fx24run.sh — keep rendering 12-frame slices of the fx24 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls fx24_done | wc -l) -ge $(grep -c . fx24.txt) ] && { echo ALLDONE; break; }
  ./fx24slice.sh 12 2>&1 | tail -1
done
