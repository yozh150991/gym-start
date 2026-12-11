#!/bin/bash
# twcheck.sh EX... — forearm pronation in degrees (+ = pronation from the supinated rest pose) at p=0,0.2..1 for each arm.
# Flags anatomically impossible values: supination past -30 (BAD-SUP), past full pronation 175 (BAD-PRO),
# or a jump of more than 60 degrees between neighbouring samples (JUMP: the forearm visibly spins).
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")/..}"
for ex in "$@"; do
  out=$(python3 -I ex_an.py $PWD/anat.blend chk $ex 0,0.2,0.4,0.6,0.8,1 8 '{"dry":1,"adbg":1}' < /dev/null 2>&1 | grep '^TWIST')
  [ -z "$out" ] && { echo "$ex no-arm"; continue; }
  for s in L R; do
    echo "$out" | awk -v s=$s '$2==s{v=$3+0; if(s=="R")v=-v; print v}' | tail -6 | tr '\n' ' ' | awk -v ex="$ex" -v s=$s '{f=""; for(i=1;i<=NF;i++){v=$i+0; if(v<-30)f=f" BAD-SUP"; if(v>175)f=f" BAD-PRO"; if(i>1){d=v-p; if(d<0)d=-d; if(d>60)f=f" JUMP"} p=v} print ex" "s": "$0 (f==""?" ok":f)}'
  done
done
