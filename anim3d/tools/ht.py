import json,math,sys
log,keys,t0,t1=sys.argv[1],sys.argv[2].split(','),float(sys.argv[3]),float(sys.argv[4]); rows=[]
for l in open(log):
    if l.startswith('CAP '): _,i,t,j=l.split(' ',3); rows.append((float(t),json.loads(j)))
def ang(a,b): return round(2*math.degrees(math.acos(min(1,abs(sum(x*y for x,y in zip(a,b)))))))
def ax(q,v):
    w,x,y,z=q; t=[2*(y*v[2]-z*v[1]),2*(z*v[0]-x*v[2]),2*(x*v[1]-y*v[0])]
    return tuple(round(v[k]+w*t[k]+c,2) for k,c in enumerate((y*t[2]-z*t[1],z*t[0]-x*t[2],x*t[1]-y*t[0])))
for k in range(1,len(rows)):
    t,q=rows[k]; p=rows[k-1][1]
    if t0<=t<=t1: print(t,*[f"{b}: d{ang(q['q'+b],p['q'+b])} y{ax(q['q'+b],(0,1,0))} x{ax(q['q'+b],(1,0,0))}" for b in keys])
