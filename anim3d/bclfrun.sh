#!/bin/bash
# bclfrun.sh — keep rendering 12-frame slices of the bclf queue until ~380 s have passed (fits a 580 s foreground call)
cd "$(dirname "$(readlink -f "$0")")"; t0=$(date +%s)
while [ $(( $(date +%s) - t0 )) -lt ${1:-380} ]; do
  [ $(ls bclf_done | wc -l) -ge $(grep -c . bclf.txt) ] && { echo ALLDONE; break; }
  ./bclfslice.sh ${2:-6} 2>&1 | tail -1
done
