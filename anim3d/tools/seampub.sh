#!/bin/bash
# seampub.sh VER "part": publish the finished seams that are not in the app yet
cd /home/claude/work/an/seam_done; L=$(for e in $(grep -l "^OK" *); do [ -f /tmp/seam_pub_$e ] || echo $e; done); [ -z "$L" ] && exit
bash /home/claude/app.sh $1 "v56: стики циклів, частина $2" "стик кінця й початку циклічних вправ: підсвічування й дихання більше не стрибають" $L 2>&1 | sed -n 1,5p; for e in $L; do touch /tmp/seam_pub_$e; done; git -C /home/claude/gym-start log --oneline | head -1
