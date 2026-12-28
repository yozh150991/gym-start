#!/bin/bash
# audit2.sh: per-frame joint-speed spikes (jdbg) for each exercise in /tmp/audit_list.txt not yet in /tmp/audit2_out.txt
cd /home/claude/work/an
P96=$(head -1 ps96c.txt | tr -d " "); P41=$(head -1 ps41.txt | tr -d ' '); P64=$(head -1 ps64c.txt | tr -d ' ')
while IFS='|' read -r ex kind; do
  grep -q "^$ex " /tmp/audit2_out.txt 2>/dev/null && continue
  if [ "$kind" = cycle1 ]; then PS=$P96; elif [ "$kind" = cycle2 ]; then PS=$P64; else PS=$P41; fi
  python3 -I ex_an.py $PWD/anat.blend chk $ex "$PS" 8 '{"dry":1,"jdbg":1,"hb":1}' < /dev/null 2>/dev/null | grep '^JT' | python3 -c "
import sys,ast,math
P=[]
for l in sys.stdin:
    a=l.split(' ',3); P.append(ast.literal_eval(a[3]))
out=[]
for s in 'LR':
    for j,nm in ((0,'el'),(1,'wr'),(2,'kn'),(3,'an')):
        sp=[math.dist(P[k-1][s][j],P[k][s][j]) for k in range(1,len(P))]
        for k in range(1,len(sp)-1):
            nb=max(sp[k-1],sp[k+1])
            if sp[k]>0.015 and sp[k]>2.5*nb+0.004: out.append('%s%s@%d %.3f(nb %.3f)'%(s,nm,k+1,sp[k],nb))
print('$ex',len(P),'OK' if not out else 'SPIKE '+' '.join(out[:6]))" >> /tmp/audit2_out.txt
done < /tmp/audit_list.txt
