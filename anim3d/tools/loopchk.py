# loops: the step from the last frame to the first against the other steps
import glob,cv2,numpy as np,os
seen=set(); R=[]
def rd(x):
    q=cv2.imread(x,-1).astype(np.float32); a=q[:,:,3:4]/255 if q.shape[2]==4 else 1.0; return cv2.resize(q[:,:,:3]*a+215*(1-a),(320,210),interpolation=cv2.INTER_AREA)
for f in glob.glob('b[0-9]*.txt'):
    for l in open(f):
        a=l.strip().split('|')
        if len(a)<4 or 'cycle' not in a[3] or a[0] in seen: continue
        seen.add(a[0]); L=sorted(glob.glob('prod/%s/%s_*.png'%(a[0],a[0]))); n=len(L)
        if n<8: R.append((99,a[0],n)); continue
        F=[rd(L[i]) for i in (n-3,n-2,n-1,0,1,2)]; d=[float((np.abs(x-y).max(2)>18).mean()*100) for x,y in zip(F,F[1:])]; R.append((round(d[2]/(max(d[0],d[1],d[3],d[4])+0.15),2),a[0],[round(x,2) for x in d]))
R.sort(key=lambda r:-r[0]); print(len(R)); [print(*r) for r in R[:14]]
