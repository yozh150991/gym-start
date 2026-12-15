#!/bin/bash
# hgcheck.sh EX... — knee-hinge thigh roll (applied, degrees) at p=0,0.1..1 for both legs, with the current rule and the legacy one.
# Flags: FLIP = neighbouring samples differ by more than 40 deg (the thigh visibly snaps); MIRROR = the legacy rule needed |roll|>90
# (it then picked the mirrored knee: quads turned backward). Exercises without leg() calls print 'no-leg'.
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")/..}"
PS=${HG_PS:-0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1}
for ex in "$@"; do
  for r in new legacy; do
    o=$([ $r = new ] && J='{"dry":1,"hdbg":1}' || J='{"dry":1,"hdbg":1,"hingeref":"legacy"}'; python3 -I ex_an.py $PWD/anat.blend chk $ex $PS 6 "$J" < /dev/null 2>&1 | grep '^HINGE')
    [ -z "$(echo "$o" | grep need)" ] && { echo "$ex no-leg"; break; }
    for s in L R; do
      echo "$o" | awk -v s=$s '{for(i=1;i<=NF;i++) if($i==s){print $(i+2)+0, $(i+4)+0}}' | awk -v ex=$ex -v s=$s -v r=$r '{need[NR]=$1; ap[NR]=$2} END{f=""; line=""; for(i=1;i<=NR;i++){line=line" "ap[i]; if(i>1){d=ap[i]-ap[i-1]; if(d<0)d=-d; if(d>40)f=f" FLIP"} if(r=="legacy" && (need[i]>90||need[i]<-90))f=f" MIRROR"} print ex" "s" "r":"line (f==""?" ok":f)}'
    done
  done
done
