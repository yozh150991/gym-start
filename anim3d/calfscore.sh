#!/bin/bash
# calfscore.sh LIST OUT — visibility score of the old calf tear for each exercise in LIST
cd "$(dirname "$(readlink -f "$0")")"
while read -r ex; do [ -z "$ex" ] && continue; grep -q "^CALF $ex " "$2" 2>/dev/null && continue; nice -n 19 python3 -I ex_an.py $PWD/anat.blend /tmp/chk $ex 0,0.33,0.66,1 1 '{"calfscore":1}' < /dev/null 2>/dev/null | grep "^CALF" >> "$2"; done < "$1"
