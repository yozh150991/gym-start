import re
cur=None; D={}
for l in open('/tmp/dq_all.txt'):
    if l.startswith('== '): cur=l[3:].strip(); D[cur]=[]; continue
    m=re.findall(r"\(([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+)\)",l)
    if m and cur: D[cur].append([tuple(map(float,x)) for x in m[-2:]])
R=[]
for e,v in D.items():
    for i,s in enumerate('LR'):
        q=[x[i] for x in v]; fl=sum(1 for a,b in zip(q,q[1:]) if sum(p*r for p,r in zip(a,b))<0); wrong=sum(1 for x in q if x[0]<0.26 and x[1]>0.5)
        if fl or wrong>1: R.append((fl,wrong,len(q),e,s,min(x[0] for x in q)))
print(len(D),'scanned,',len({r[3] for r in R}),'suspicious')
for r in sorted(R,reverse=True): print(*r)
