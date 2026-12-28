#!/bin/bash
# b61run.sh — keep rendering 12-frame slices of the b61 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls b61_done | wc -l) -ge $(grep -c . b61.txt) ] && { echo ALLDONE; break; }
  ./b61slice.sh ${2:-6} 2>&1 | tail -1
done
