# gfr.py OUT TIMES names... : sheet of frames from finished mp4 (TIMES comma list 0..1), two exercises per row
import cv2,sys,numpy as np
ts=[float(x) for x in sys.argv[2].split(',')]; R=[]
for n in sys.argv[3:]:
    c=cv2.VideoCapture('/home/claude/work/an/out/%s.mp4'%n); k=int(c.get(7)); I=[]
    for t in ts: c.set(1,min(k-1,int(k*t))); o,f=c.read(); I.append(cv2.resize(f,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    R.append(np.hstack(I))
while len(R)%2: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
