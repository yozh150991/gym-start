#!/bin/bash
# ca.sh EX... : full-frame limb audit; frames from the queue file (closed cycles are checked across the seam)
cd /home/claude/work/an
for e in "$@"; do ps=$(grep -h "^$e|" b[0-9]*.txt | head -1 | cut -d'|' -f3); python3 -I ex_an.py $PWD/anat.blend /tmp/pv/x $e "$(cat $ps)" 1 "{\"dry\":1,\"capdbg\":1${CAO},\"hb\":1${CAX}}" > /tmp/cap_$e.log 2>&1; python3 -I /tmp/capaudit.py /tmp/cap_$e.log; done
