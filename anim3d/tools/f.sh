#!/bin/bash
# f.sh [slice]: foreground render, up to two slices per call, first unfinished queue in order
S=${1:-9}; t0=$(date +%s)
Q="/home/claude/work/fix_fxk:fxk /home/claude/work/fix_fxj:fxj /home/claude/work/fix_fxg:fxg /home/claude/work/fix_fxe:fxe /home/claude/work/fix_fxd:fxd /home/claude/work/fix_fxa:fxa /home/claude/work/fix_fxb:fxb /home/claude/work/an:b77 /home/claude/work/an:b78 /home/claude/work/an:b79 /home/claude/work/an:b80 /home/claude/work/an:b81 /home/claude/work/an:b82 /home/claude/work/an:b83 /home/claude/work/an:b84 /home/claude/work/an:b85 /home/claude/work/fix_fxf:fxf /home/claude/work/fix_fxh:fxh /home/claude/work/fix_fxi:fxi /home/claude/work/fix_fxc:fxc"
for q in $Q; do d=${q%%:*}; n=${q##*:}; cd $d
  while [ $(ls ${n}_done | wc -l) -lt $(grep -c . $n.txt) ]; do
    l=$(( $(date +%s) - t0 )); [ $l -gt 300 ] && { date +%T; exit; }
    b=$(ls ${n}_done | wc -l); ./${n}slice.sh $S 2>&1 | tail -1; [ $(ls ${n}_done | wc -l) -gt $b ] && { date +%T; exit; }
  done
done; echo ALLDONE
