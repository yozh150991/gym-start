#!/bin/bash
# dqall.sh: shoulders whose total turn passes 180 deg or sits on the wrong side (muscles of the armpit crack or jump)
cd /home/claude/work/an; touch /tmp/dq_all.txt
ls -v b[0-9]*.txt | tac | while read f; do cut -d'|' -f1,3 $f | while IFS='|' read e ps; do
  grep -q "^== $e\$" /tmp/dq_all.txt && continue
  r=$(python3 -I ex_an.py $PWD/anat.blend /tmp/dd $e "$(tr , "\n" < $ps | awk "NR%3==1" | paste -sd,)" 1 '{"dry":1,"dqdbg":1}' 2>/dev/null </dev/null | grep "^DQ"); { echo "== $e"; echo "$r"; } >> /tmp/dq_all.txt
done; done; echo ALLDQ >> /tmp/dq_all.txt
