#!/bin/bash
A="${AN_DIR:-$(dirname "$(readlink -f "$0")")}"
# gscan2.sh EX... -> grip.txt lines "EX p: worst hand-in-thin-object mm"
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")}"
for e in "$@"; do
  r=$(python3 -I ex_an.py $A/anat.blend $A/chk $e 0,0.5,1 24 '{"check":1}' < /dev/null 2>&1 | grep -E "MACHINE .*in body" | grep -i "skin hand" | sed -E 's/ +/ /g' | cut -c1-90 | tr '\n' '|')
  echo "$e: ${r:-clean}" >> grip.txt
done
