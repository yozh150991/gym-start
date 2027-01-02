#!/bin/bash
# twcheck.sh EX... — forearm pronation in degrees (+ = pronation from the supinated rest pose) at p=0,0.2..1 for each arm.
# Flags anatomically impossible values: supination past -30 (BAD-SUP), past full pronation 175 (BAD-PRO),
# or a jump of more than 60 degrees between neighbouring samples (JUMP: the forearm visibly spins).
# Each p runs in its own process and the LAST arm() call per side is used: poses that call arm() several times per frame
# (palm-contact loops, bisections) printed many TWIST lines, and the old 'tail -6' then covered only the last one or two p values.
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")/..}"
PS=${TW_PS:-0 0.2 0.4 0.6 0.8 1}
for ex in "$@"; do
  declare -A V=([L]="" [R]=""); any=0
  for p in $PS; do
    out=$(python3 -I ex_an.py $PWD/anat.blend chk $ex $p 8 '{"dry":1,"adbg":1,"hb":1}' < /dev/null 2>&1 | grep '^TWIST')
    [ -n "$out" ] && any=1
    for s in L R; do v=$(echo "$out" | awk -v s=$s '$2==s{v=$3+0; if(s=="R")v=-v; last=v} END{if(last!="")print last}'); V[$s]="${V[$s]} ${v:-NA}"; done
  done
  [ $any = 0 ] && { echo "$ex no-arm"; continue; }
  for s in L R; do
    echo "${V[$s]}" | awk -v ex="$ex" -v s=$s '{f=""; for(i=1;i<=NF;i++){if($i=="NA")continue; v=$i+0; if(v<-30)f=f" BAD-SUP"; if(v>175)f=f" BAD-PRO"; if(i>1&&$(i-1)!="NA"){d=v-p; if(d<0)d=-d; if(d>60)f=f" JUMP"} p=v} print ex" "s":"$0 (f==""?"  ok":"  "f)}'
  done
done
