#!/bin/bash
# b78run.sh — keep rendering 12-frame slices of the b78 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls b78_done | wc -l) -ge $(grep -c . b78.txt) ] && { echo ALLDONE; break; }
  ./b78slice.sh ${2:-6} 2>&1 | tail -1
done
