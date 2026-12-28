#!/bin/bash
# brv3run.sh — keep rendering 12-frame slices of the brv3 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls brv3_done | wc -l) -ge $(grep -c . brv3.txt) ] && { echo ALLDONE; break; }
  ./brv3slice.sh ${2:-6} 2>&1 | tail -1
done
