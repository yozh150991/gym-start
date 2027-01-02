import cv2,glob,os,numpy as np
R=[]
for p in sorted(glob.glob('/home/claude/gym-start/anim/*.mp4')):
    c=cv2.VideoCapture(p); n=int(c.get(7)); b=[0,0]
    for i in range(0,n,max(1,n//8)):
        c.set(1,i); o,f=c.read()
        if not o or f.shape[0]!=420: continue
        h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); g=f.astype(int)
        for k,r in ((0,slice(0,3)),(1,slice(417,420))):
            s=h[r,:,1].mean(0); v=h[r,:,2].astype(float).mean(0); e=np.abs(np.diff(v)); skin=((s>70)&(v>60)).sum(); b[k]=max(b[k],int(skin)+int((e>14).sum())*3)
    if max(b)>25: R.append((b[0],b[1],os.path.basename(p)))
print(len(R))
for r in sorted(R,key=lambda r:-max(r[:2])): print(*r)
