import sys,cv2,numpy as np,subprocess,os
out=sys.argv[1]; R=[]
for e in sys.argv[2:]:
    for i in (0,1):
        p='/tmp/ref/%s.%d.jpg'%(e.replace('/','_'),i)
        if not os.path.exists(p): subprocess.run(['curl','-sfL','-m','20','-o',p,'https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/%s/%d.jpg'%(e,i)])
        a=cv2.imread(p); a=np.zeros((250,375,3),np.uint8) if a is None else cv2.resize(a,(375,250)); cv2.putText(a,e[:34],(4,14),0,0.45,(0,0,255),1); R.append(a)
while len(R)%4: R.append(R[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
