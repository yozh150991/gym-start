#!/bin/bash
# b81run.sh — keep rendering 12-frame slices of the b81 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls b81_done | wc -l) -ge $(grep -c . b81.txt) ] && { echo ALLDONE; break; }
  ./b81slice.sh ${2:-6} 2>&1 | tail -1
done
