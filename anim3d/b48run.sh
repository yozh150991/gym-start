#!/bin/bash
# b48run.sh — keep rendering 12-frame slices of the b48 queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls b48_done | wc -l) -ge $(grep -c . b48.txt) ] && { echo ALLDONE; break; }
  ./b48slice.sh 12 2>&1 | tail -1
done
