import json,math,sys
F=[]
for l in open('/tmp/gu.log'):
    if l.startswith('CAP '): a=l.split(' ',3); F.append((float(a[2]),json.loads(a[3])))
F=sorted({f[0]:f for f in F}.values(),key=lambda f:f[0]); L=float(sys.argv[1])
C=[0.0]
for (p,a),(q,b) in zip(F,F[1:]):
    m=0
    for k in ('thighR','shinR','footR','upperR','upperL'):
        m=max(m,math.degrees(2*math.acos(min(1,abs(sum(x*y for x,y in zip(a['q'+k],b['q'+k])))))))
    C.append(max(0.55,m/L))
S=C[:]
for _ in range(3): S=[0.0]+[(S[max(1,i-1)]+2*S[i]+S[min(len(S)-1,i+1)])/4 for i in range(1,len(S))]
A=[0.0]
for c in S[1:]: A.append(A[-1]+c)
print('total',A[-1],'of',len(F)-1)
A=[a/A[-1] for a in A]; T=[f[0] for f in F]
out=[]
for i in range(0,21):
    p=i/20; j=max(k for k in range(len(A)) if A[k]<=p+1e-9); u=0 if j==len(A)-1 else (p-A[j])/(A[j+1]-A[j]); out.append((p,round(T[j]+(0 if j==len(A)-1 else u*(T[j+1]-T[j])),4)))
print(out)
