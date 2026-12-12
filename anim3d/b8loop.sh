#!/bin/bash
# b8loop.sh — runs b8slice.sh until every line of b8.txt is done (re-reads the list each time)
cd "$(dirname "$(readlink -f "$0")")"
while true; do
  left=0; while IFS='|' read -r ex rest; do [ -f b8_done/$ex ] || left=1; done < b8.txt
  [ $left = 0 ] && { echo ALLDONE; break; }
  ./b8slice.sh 9
done
