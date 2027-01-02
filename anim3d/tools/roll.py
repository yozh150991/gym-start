import json,math,sys
from itertools import count
# roll.py LOG L|R : twist of the upper arm about its own axis per frame (deg), relative to parallel transport
log,s=sys.argv[1],sys.argv[2]; R=[]
for l in open(log):
    if l.startswith('CAP '): _,i,t,j=l.split(' ',3); R.append((float(t),json.loads(j)))
def rot(q,v):
    w,x,y,z=q; t=[2*(y*v[2]-z*v[1]),2*(z*v[0]-x*v[2]),2*(x*v[1]-y*v[0])]
    return [v[k]+w*t[k]+c for k,c in enumerate((y*t[2]-z*t[1],z*t[0]-x*t[2],x*t[1]-y*t[0]))]
cr=lambda a,b:[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]; dt=lambda a,b:sum(x*y for x,y in zip(a,b))
acc=0; out=[]
for k in range(1,len(R)):
    p,q=R[k-1][1]['qupper'+s],R[k][1]['qupper'+s]; a,b=rot(p,(0,1,0)),rot(q,(0,1,0)); x0,x1=rot(p,(1,0,0)),rot(q,(1,0,0)); ax=cr(a,b); c=dt(a,b); u=cr(ax,x0); v=[x0[i]+u[i]+cr(ax,u)[i]/(1+c) for i in range(3)]
    d=math.degrees(math.atan2(dt(b,cr(v,x1)),dt(v,x1))); acc+=d; out.append((R[k][0],round(d,1),round(acc)))
print(log.split('cap_')[1],s,'total roll range',min(o[2] for o in out),max(o[2] for o in out)); print(' '.join(f'{t:.2f}:{a}' for t,d,a in out[::max(1,len(out)//24)]))
