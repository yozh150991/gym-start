#!/bin/bash
# mkfix.sh NAME EX... : frozen copy of the sources + queue NAME for re-rendering finished exercises
set -e; cd /home/claude/work/an; N=$1; shift; D=/home/claude/work/fix_$N; mkdir -p $D $D/$N"_done"
cp *.py *.json *.txt $D/; for z in *.npz; do ln -f $z $D/$z; done
for f in anat.blend prod out sym_ok bg.png; do ln -sfn /home/claude/work/an/$f $D/$f; done
: > $D/$N.txt
for e in "$@"; do grep -h "^$e|" b[0-9]*.txt | head -1 >> $D/$N.txt; [ -d prod/$e ] && mv prod/$e prod_old_$e.$(date +%s); done
sed "s/b77/$N/g" b77slice.sh > $D/${N}slice.sh; sed "s/b77/$N/g" b77run.sh > $D/${N}run.sh; chmod +x $D/$N*.sh; cat $D/$N.txt
