#!/bin/bash
# bclfslice.sh — calf tear re-renders (bclf.txt: ex|name|psfile|assemble mode); renders the next slice of the first unfinished exercise; slice size $1
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")}"
while IFS='|' read -r ex name psf mode; do
  [ -f bclf_done/$ex ] && continue
  n=$(awk -F, '{print NF}' $psf)
  python3 -I prod.py $ex ${1:-9} $PWD/$psf < /dev/null 2>&1 | tail -1
  if [ $(ls prod/$ex/${ex}_*.png 2>/dev/null | wc -l) -ge $n ]; then
    python3 -I assemble.py prod/$ex $ex $psf "out/$name" $mode < /dev/null 2>&1 | tail -1; touch bclf_done/$ex; echo "DONE $ex|$name"
  fi
  break
done < bclf.txt
