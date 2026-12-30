#!/usr/bin/env python3
"""capaudit.py LOG... : reads the CAP lines of a dry run ({"dry":1,"capdbg":1}) and reports, over ALL frames,
(1) hands and forearms inside legs, trunk, head (capsules), (2) sudden turns and jumps of the arm and leg bones"""
import sys,json,numpy as np
def seg(a,b,c,d,n=9):
    A=a+(b-a)*np.linspace(0,1,n)[:,None]; u=d-c; t=np.clip(((A-c)@u)/max(1e-9,u@u),0,1); P=c+u*t[:,None]; return np.linalg.norm(A-P,axis=1),t,np.linspace(0,1,n)
for f in sys.argv[1:]:
    F=[];ps=[]
    for l in open(f):
        if l.startswith('CAP '): _,i,p,j=l.split(' ',3); ps.append(float(p)); F.append({k:np.array(v) for k,v in json.loads(j).items()})
    if not F: print(f,'no CAP lines:',[l.strip() for l in open(f) if 'Error' in l][:2]); continue
    print('\n'.join('   '+l.strip() for l in open(f) if l.startswith('TRACK')) or '   (no arm track)'); print('==',f.split('/')[-1],len(F),'frames'); D={}
    for q in F:
        body=[]
        for s in 'lr':
            for a,b in (('pelvis','spine1'),('spine1','spine3'),('spine3','chest')): body.append(('trunk',q[a+s],q[b+s],0.085,0.085))
        body+=[('trunk',q[a+'l'],q[a+'r'],0.085,0.085) for a in ('pelvis','spine1','spine3','chest')]+[('head',q['headc'],q['headc']+1e-4,0.080,0.080)]
        for s in 'LR': body+=[('thigh'+s,q['thigh'+s],q['shin'+s],0.080,0.050),('shin'+s,q['shin'+s],q['foot'+s],0.050,0.032),('foot'+s,q['foot'+s],q['toe'+s],0.03,0.03)]
        for s in 'LR':
            for n,a,b,r in (('hand',q['hand'+s],q['kn'+s],0.024),('fore',q['fore1'+s],q['hand'+s],0.032)):
                for bn,c,d,r0,r1 in body:
                    dist,t,u=seg(a,b,c,d); dep=(r0+(r1-r0)*t)+r-dist
                    if n=='fore' and bn=='trunk': dep=dep-0.01
                    D.setdefault((n+s,bn),[]).append(dep.max())
        u,o='L','R'; d,t,_=seg(q['fore1L'],q['handL'],q['fore1R'],q['handR']); D.setdefault(('foreL','foreR'),[]).append(0.060-d.min())
    n=len(F)
    for k,v in D.items():
        w=[max(v[i:i+len(v)//n]) for i in range(0,len(v),len(v)//n)]; w=np.array(w)
        if w.max()>0.012:
            bad=np.nonzero(w>0.012)[0]; R=[]; st=bad[0]; pr=st
            for x in list(bad[1:])+[10**6]:
                if x!=pr+1: R.append('%.2f-%.2f'%(ps[st],ps[pr])); st=x
                pr=x
            print('   IN %s in %s: %.0f mm at %.3f  [%s]'%(k[0],k[1],w.max()*1000,ps[int(w.argmax())],' '.join(R[:6])))
    for b in ('upper','fore3','hand','thigh','shin','foot'):
        for s in 'LR':
            q=np.array([x['q'+b+s] for x in F]); d=np.abs((q[1:]*q[:-1]).sum(1)).clip(0,1); a=np.degrees(2*np.arccos(d)); j=np.abs(np.diff(a))
            if len(a)>3 and (j.max()>9 or a.max()>28): i=int(j.argmax()); print('   TURN %s%s: max %.0f deg/frame at %.3f, change %.0f at %.3f'%(b,s,a.max(),ps[int(a.argmax())+1],j.max(),ps[i+1]))
    for b in ('fore1','hand','shin','foot'):
        for s in 'LR':
            x=np.array([y[b+s] for y in F]); v=np.linalg.norm(np.diff(x,axis=0),axis=1); ac=np.linalg.norm(np.diff(x,2,axis=0),axis=1)
            if len(ac)>3 and ac.max()>0.03: print('   JUMP %s%s: step %.3f acc %.3f at %.3f'%(b,s,v.max(),ac.max(),ps[int(ac.argmax())+1]))
