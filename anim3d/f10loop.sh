#!/bin/bash
# f10loop.sh — runs f10slice.sh until every line of fix10.txt is done (re-reads the list, so lines can be appended while it runs)
cd "$(dirname "$(readlink -f "$0")")"
while true; do
  left=0; while IFS='|' read -r ex name; do [ -f f10_done/$ex ] || left=1; done < fix10.txt
  [ $left = 0 ] && { echo ALLDONE; break; }
  ./f10slice.sh 9
done
