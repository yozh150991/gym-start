# seam.py [limit s]: re-render only the end of a looped video (p >= 0.82) with the glow and the breathing coming back to the start. The frame before is rendered too and compared with the old one: if the pose has changed since, the exercise goes to the list for a full render
import fcntl,subprocess,os,shutil,sys,time,cv2,numpy as np
B='/home/claude/work/an/'; LIM=float(sys.argv[1]) if len(sys.argv)>1 else 560; t0=time.time(); os.chdir(B); D=B+'seam_done'; os.makedirs(D,exist_ok=True); rate=24.0
LK=open('/tmp/seam.lock','w'); fcntl.flock(LK,fcntl.LOCK_EX); t0=time.time()      # only one copy at a time
def comp(x):
    q=cv2.imread(x,-1).astype(np.float32); al=q[:,:,3:4]/255 if q.shape[2]==4 else 1.0; return q[:,:,:3]*al+215*(1-al)      # over the grey background: the colour outside the figure is noise
Q={}
for f in os.listdir(B):
    if f.startswith('b') and f.endswith('.txt') and f[1:-4].isdigit():
        for l in open(f):
            a=l.strip().split('|')
            if len(a)>3: Q.setdefault(a[0],a)
for l in open('/tmp/seam.txt'):
    ex=l.split()[0]
    if os.path.exists(D+'/'+ex): continue
    _,name,psf,mode=Q[ex][:4]; ps=open(psf).read().strip().split(','); I=[i for i in range(len(ps)) if float(ps[i])>=0.82]; J=[I[0]-1]+I; 
    tmp='/tmp/seamkeep_'+ex; os.makedirs(tmp,exist_ok=True); t=time.time(); N=['%s/%s_f%03d.png'%(tmp,ex,j) for j in J]; O=['prod/%s/%s_%03d.png'%(ex,ex,j) for j in J]; stop=False; r=None
    while True:      # in pieces of at most 10 frames: finished pieces survive a restart
        M=[j for j,x in zip(J,N) if not os.path.exists(x)][:10]
        if not M: break
        if time.time()-t0+12+len(M)*rate>LIM: stop=True; break
        t1=time.time(); w=tmp+'/w'; shutil.rmtree(w,ignore_errors=True); os.makedirs(w)
        r=subprocess.run(['python3','-I','ex_an.py',B+'anat.blend',w,ex,','.join(ps[j] for j in M),'24','{"dqg":"dqs"}'],capture_output=True,text=True); G=['%s/%s_%03d.png'%(w,ex,k) for k in range(len(M))]
        if not all(os.path.exists(x) for x in G): break
        for j,x in zip(M,G): shutil.move(x,'%s/%s_f%03d.png'%(tmp,ex,j))
        rate=max(8,min(45,(time.time()-t1-10)/len(M)))
    if stop: break
    if not all(os.path.exists(x) for x in N): open(D+'/'+ex,'w').write('ERROR '+(r.stderr if r else '')[-300:]); print('ERR',ex,(r.stderr if r else '')[-200:]); continue
    a,b=[cv2.GaussianBlur(comp(x),(5,5),0) for x in (N[0],O[0])]; d=np.abs(a-b).max(2); m=float((d>28).mean()*1e4)
    if m>25: open(D+'/'+ex,'w').write('FULL %.0f'%m); cv2.imwrite('/tmp/seamdiff_%s.png'%ex,np.hstack([a,b]).astype(np.uint8)); print('FULL',ex,round(m)); continue
    for x,y in zip(N[1:],O[1:]): shutil.move(x,y)
    shutil.rmtree(tmp,ignore_errors=True)
    s=subprocess.run(['python3','-I','assemble.py','prod/'+ex,ex,psf,'out/'+name,mode],capture_output=True,text=True); open(D+'/'+ex,'w').write('OK %.0f'%m); print('OK',ex,'diff',round(m),'frames',len(I),'%.0f s'%(time.time()-t),flush=True)
print(len(os.listdir(D)),'of',sum(1 for _ in open('/tmp/seam.txt')))
