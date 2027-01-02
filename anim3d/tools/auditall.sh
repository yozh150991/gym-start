#!/bin/bash
# auditall.sh: limb audit of every finished exercise from the queue files, newest first; resumable
cd /home/claude/work/an; touch /tmp/audit_all.txt
ls -v b[0-9]*.txt | tac | while read f; do cut -d'|' -f1 $f | while read e; do
  grep -q "^== $e\$" /tmp/audit_all.txt && continue
  r=$(/tmp/ca.sh $e 2>&1 < /dev/null | grep -E "TURN|IN |no CAP|inside"); { echo "== $e"; echo "$r"; } >> /tmp/audit_all.txt; rm -f -- /tmp/cap_$e.log
done; done; echo ALLAUDITED >> /tmp/audit_all.txt
