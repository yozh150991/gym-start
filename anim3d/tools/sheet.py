import cv2,sys,numpy as np
R=[]
for a in sys.argv[2:]:
    i=cv2.imread('/tmp/p_%s.png'%a)
    if i is None: print('no',a); continue
    i=i[:420,:1500]; i=np.pad(i,((0,0),(0,1500-i.shape[1]),(0,0))); cv2.putText(i,a,(5,20),0,.6,(0,0,255),1); R.append(i)
while len(R)%2: R.append(R[0]*0)
o=np.vstack([np.hstack(R[k:k+2]) for k in range(0,len(R),2)]); cv2.imwrite(sys.argv[1],cv2.resize(o,None,fx=.66,fy=.66,interpolation=cv2.INTER_AREA))
