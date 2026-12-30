import json,math,sys
import numpy as np
log,s=sys.argv[1],sys.argv[2]; st=int(sys.argv[3])
R=[(float(l.split(' ',3)[2]),json.loads(l.split(' ',3)[3])) for l in open(log) if l.startswith('CAP ')]
for t,q in R[::st]:
    S,E,W=[np.array(q[b+s]) for b in ('upper','fore1','hand')]; u=E-S;f=W-E; a=math.degrees(math.acos(u@f/np.linalg.norm(u)/np.linalg.norm(f))); n=(W-S)/np.linalg.norm(W-S); m=E-S-n*((E-S)@n); print('%.2f bend %.0f reach %.3f dir'%(t,a,np.linalg.norm(W-S)),np.round(n,2),'elbow off %.3f'%np.linalg.norm(m),np.round(m/np.linalg.norm(m),2))
