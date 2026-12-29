import sys,cv2,numpy as np
out,n,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R=[]
for name in sys.argv[4:]:
    nm,a,b=name.split(':'); c=cv2.VideoCapture('/home/claude/work/an/out/%s.mp4'%nm); F=[]
    while True:
        ok,f=c.read()
        if not ok: break
        F.append(f)
    a,b=float(a),float(b); I=[]
    for i in range(n):
        t=a+(b-a)*i/n; f=F[min(len(F)-1,int(t*len(F)))].copy(); f=cv2.resize(f[:,70:570],None,fx=0.7,fy=0.7); cv2.putText(f,'%.3f'%t,(4,16),0,0.5,(0,0,255),1); I.append(f)
    while len(I)%cols: I.append(np.zeros_like(I[0]))
    R+= [np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]
cv2.imwrite(out,np.vstack(R))
