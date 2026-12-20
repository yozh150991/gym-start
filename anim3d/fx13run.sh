#!/bin/bash
# fx13run.sh — keep rendering 12-frame slices of the fx13 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls fx13_done | wc -l) -ge $(grep -c . fx13.txt) ] && { echo ALLDONE; break; }
  ./fx13slice.sh 12 2>&1 | tail -1
done
