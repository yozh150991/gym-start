# spd.py LOG KEYS LIM: per-frame turn of bones (deg) from CAP lines
import sys,json,math
F=[]
for l in open(sys.argv[1]):
    if l.startswith('CAP '): a=l.split(' ',3); F.append((float(a[2]),json.loads(a[3])))
for k in sys.argv[2].split(','):
    o=[]
    for (p,a),(q,b) in zip(F,F[1:]):
        d=abs(sum(x*y for x,y in zip(a['q'+k],b['q'+k]))); o.append((round(q,3),round(math.degrees(2*math.acos(min(1,d))),1)))
    print(k,'max',max(o,key=lambda x:x[1]),' '.join('%.3f:%g'%x for x in o if x[1]>float(sys.argv[3])))
