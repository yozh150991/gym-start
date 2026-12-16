#!/bin/bash
# prints exercises whose forearm twist changes with the pronation fix
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")/..}"
for ex in "$@"; do
  a=$(python3 -I ex_an.py $PWD/anat.blend chk $ex 0,0.5,1 8 '{"check":1,"adbg":1,"pronfix":0}' < /dev/null 2>&1 | grep TWIST | awk '{print $2$3}' | sort -u | tr '\n' ' ')
  b=$(python3 -I ex_an.py $PWD/anat.blend chk $ex 0,0.5,1 8 '{"check":1,"adbg":1,"pronfix":1}' < /dev/null 2>&1 | grep TWIST | awk '{print $2$3}' | sort -u | tr '\n' ' ')
  [ "$a" = "$b" ] && echo "$ex same" || echo "$ex CHANGED | old: $a | new: $b"
done
