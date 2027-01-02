#!/bin/bash
# ck.sh PLIST EX... — collision check; prints only the lines that are not normal hand-on-handle contacts or prop/prop
cd /home/claude/work/an; PL=$1; shift
for ex in "$@"; do
  n=$(echo $PL | awk -F, '{print NF}')
  timeout 500 python3 -I ex_an.py $PWD/anat.blend /tmp/ck/$ex $ex $PL $n '{"check":1}' 2>&1 | grep -vE "Deprecation|use_nodes|Read blend|BARFIT|^frame" | grep -vE "skin hand (left|right):[0-9]+\] thumb" | grep -vE "^   PROP (pin|lnk|rpin|board|wplate|whub|chn|pbar)" | grep -vE "MACHINE (bolt|pin|pul|slide|hk2|ustub|dh|cab|c3)[^ ]* +in (MACHINE|prop)" 
done
