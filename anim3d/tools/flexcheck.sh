#!/bin/bash
# flexcheck.sh EX [p-list] — elbow flexion of the left arm over fine steps near the ends of the movement.
# Flags non-monotonic flexion (a target beyond the arm's reach makes the elbow flick between straight and bent: visible jerk).
cd "${AN_DIR:-$(dirname "$(readlink -f "$0")")/..}"
PS=${2:-0,0.02,0.04,0.06,0.08,0.1,0.12,0.14,0.16,0.9,0.92,0.94,0.96,0.98,1}
python3 -I ex_an.py $PWD/anat.blend chk $1 $PS 6 '{"dry":1,"edbg":1}' < /dev/null 2>&1 | grep -E "^ELB [0-9.]+ L " | awk -v ex=$1 '{f[NR]=$7; p[NR]=$2} END{s=""; bad=""; for(i=1;i<=NR;i++){s=s" "f[i]; if(i>2 && p[i]<0.5 && p[i-1]<0.5){d1=f[i]-f[i-1]; d0=f[i-1]-f[i-2]; if(d1*d0<0 && (d1>3||d1<-3)) bad=" NONMONO"}} print ex": flex"s (bad==""?" ok":bad)}'
