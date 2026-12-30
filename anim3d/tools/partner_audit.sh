#!/bin/bash
# pj.sh PS EX...: largest step and second difference of the partner's joints, and misses
cd /home/claude/work/an; PS=$1; shift
for e in "$@"; do python3 -I ex_an.py $PWD/anat.blend /tmp/pv/x $e "$PS" 1 '{"dry":1,"gdbg":1,"pjt":1,"jdbg":1,"hb":1}' > /tmp/pj_$e.log 2>&1
python3 -I - $e <<'P'
import sys,re,numpy as np
L=open('/tmp/pj_%s.log'%sys.argv[1]).read().split('\n'); N='upperL fore1L handL index0L upperR fore1R handR index0R shinL footL shinR footR head'.split()
def rep(tag,names,A):
    A=np.array(A)
    if len(A)<4: print(tag,'few',len(A)); return
    A=A[1:].reshape(len(A)-1,-1,3); d=np.linalg.norm(np.diff(A,axis=0),axis=2); dd=np.linalg.norm(np.diff(A,2,axis=0),axis=2)
    for j,n in enumerate(names):
        if dd[:,j].max()>0.012: print('  ',tag,n,'step %.3f acc %.3f at %d'%(d[:,j].max(),dd[:,j].max(),dd[:,j].argmax()))
rep('P',N,[[float(x) for x in l.split()[1:]] for l in L if l.startswith('PJ ')])
m=[float(x) for l in L for x in re.findall(r'miss ([0-9.]+)',l)]; print(sys.argv[1],'max miss',max(m or [0]),'err',[l for l in L if 'Error' in l][:2],'JT',sum(l.startswith('JT') for l in L))
P
done
