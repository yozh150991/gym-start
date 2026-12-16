#!/bin/bash
# rend.sh EX "name" — one foreground slice (~9 min): render up to 9 frames; assemble when complete
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")}"; rm -rf prod/${1}_tmp
python3 -I prod.py $1 9 < /dev/null 2>&1 | tail -1
if [ $(ls prod/$1/$1_*.png 2>/dev/null | wc -l) -ge 41 ]; then python3 -I assemble.py prod/$1 $1 ps41.txt "out/$2" < /dev/null 2>&1 | tail -1; echo ASSEMBLED $1; fi
