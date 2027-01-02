import re,sys
cur=None; D={}
for l in open('/tmp/audit_all.txt'):
    if l.startswith('== '): cur=l[3:].strip(); D[cur]=[]
    else:
        m=re.search(r'TURN (\w+): max (\d+) deg/frame at ([\d.]+), change (\d+)',l)
        if m: D[cur].append((int(m[4]),int(m[2]),m[1],m[3]))
        elif re.search(r'\bIN ',l): D[cur].append((0,0,l.strip()[:60],''))
lim=int(sys.argv[1]); R=[(max(x[0] for x in v),k,v) for k,v in D.items() if v and max(x[0] for x in v)>=lim]
print(len(D),'audited;',len(R),'with a change of at least',lim)
for m,k,v in sorted(R,reverse=True): print(m,k,' '.join(f'{b}:{t}@{a}' for c,t,b,a in v if c>=lim*0.6)[:150])
