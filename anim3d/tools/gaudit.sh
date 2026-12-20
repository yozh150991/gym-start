#!/bin/bash
# gaudit.sh EX... -> "EX maxL maxR" grip error (mm) over p=0..1
cd /home/claude/work/an
for ex in "$@"; do
  out=$(timeout 120 python3 -I ex_an.py $PWD/anat.blend chk $ex 0,0.25,0.5,0.75,1 8 '{"dry":1}' < /dev/null 2>&1 | grep '^frame')
  echo "$out" | python3 -c "
import sys,ast,re
m={}
for l in sys.stdin:
  mm=re.search(r'grip err (\{.*\})',l)
  if not mm: continue
  d=ast.literal_eval(mm.group(1))
  for k,v in d.items(): m[k]=max(m.get(k,0),v)
print('$ex',' '.join('%s=%.0f'%(k,v*1000) for k,v in sorted(m.items())) or 'NOGRIP')"
done
