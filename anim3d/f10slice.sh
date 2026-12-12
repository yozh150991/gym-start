#!/bin/bash
# f10slice.sh — re-render: sumo knees over toes + front camera, hack squat feet, goblet, rope, pullover (fix10.txt); slice size $1
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")}"
while IFS='|' read -r ex name; do
  [ -f f10_done/$ex ] && continue
  if [ ! -d prodf10/$ex ] ; then
    mkdir -p prodf10/$ex
    python3 -I ex_an.py anat.blend chk $ex 0,0.25,0.5,0.75,1 24 '{"check":1}' < /dev/null 2>&1 | grep -E "MACHINE|ARM " | head -4 | sed "s/^/CHECK $ex: /"
    [ "$ex" = "seated_row" ] && python3 -I scene_an.py $PWD/anat.blend chk 0,0.5,1 24 main '{"check":1}' < /dev/null 2>&1 | grep -E "MACHINE|ARM " | head -4 | sed "s/^/CHECK $ex: /"
    rm -rf prod/$ex prod/${ex}_tmp
  fi
  python3 -I prod.py $ex ${1:-9} < /dev/null 2>&1 | tail -1
  if [ $(ls prod/$ex/${ex}_*.png 2>/dev/null | wc -l) -ge 41 ]; then
    python3 -I assemble.py prod/$ex $ex ps41.txt "out/$name" < /dev/null 2>&1 | tail -1; touch f10_done/$ex; echo "DONE $ex|$name"
  fi
  break
done < fix10.txt
