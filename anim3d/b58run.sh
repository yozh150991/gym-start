#!/bin/bash
# b58run.sh — keep rendering 12-frame slices of the b58 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls b58_done | wc -l) -ge $(grep -c . b58.txt) ] && { echo ALLDONE; break; }
  ./b58slice.sh 12 2>&1 | tail -1
done
