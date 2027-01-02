#!/bin/bash
# fx18run.sh — keep rendering 12-frame slices of the fx18 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls fx18_done | wc -l) -ge $(grep -c . fx18.txt) ] && { echo ALLDONE; break; }
  ./fx18slice.sh 12 2>&1 | tail -1
done
