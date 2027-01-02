#!/bin/bash
# kascan.sh SECS — knuckle-line vs bar angle (kadbg) at p=0,0.5,1 for each exercise in /tmp/kaex.txt; resumable (kascan.txt)
cd /home/claude/work/an; END=$((SECONDS+${1:-500})); touch kascan.txt
while read -r ex; do
  [ $SECONDS -ge $END ] && break
  grep -q "^$ex " kascan.txt && continue
  r=$(timeout 120 python3 -I ex_an.py $PWD/anat.blend chk $ex 0,0.5,1 8 '{"dry":1,"kadbg":1}' 2>&1 | awk '/^KABAR/{last[$2]=$3} /^frame/{l=(last["L"]==""?"-":last["L"]); r=(last["R"]==""?"-":last["R"]); s=s" "l"/"r; delete last} END{print s}')
  echo "$ex $r" >> kascan.txt
done < /tmp/kaex.txt
wc -l < kascan.txt
