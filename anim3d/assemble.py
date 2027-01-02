import sys, os, shutil, subprocess
# usage: assemble.py FRAMES_DIR PREFIX PSFILE OUT_BASENAME [loop: 'pull'|'hold'|'cycleN'|'seqK']
B=(os.environ.get('AN_DIR') or os.path.dirname(os.path.abspath(__file__))).rstrip('/')+'/'
fr,prefix,psf,out=sys.argv[1:5]; mode=sys.argv[5] if len(sys.argv)>5 else 'pull'
ps=[float(x) for x in open(psf).read().strip().split(',')]; N=len(ps)
tmp=fr.rstrip('/')+'_seq'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp+'/flat'); os.makedirs(tmp+'/seq')
for k in range(N):
    subprocess.run(['convert',B+'bg.png','%s/%s_%03d.png'%(fr,prefix,k),'-composite','%s/flat/%03d.png'%(tmp,k)],check=True)
def bez(t):
    lo,hi=0,1
    for _ in range(40):
        m=(lo+hi)/2; x=3*(1-m)**2*m*0.5+3*(1-m)*m*m*0.5+m**3
        if x<t: lo=m
        else: hi=m
    m=(lo+hi)/2; return 3*(1-m)*m*m+m**3
if mode.startswith('cycle'):      # cyclic movement rendered over p 0..1 (walking): frames in order, repeated; never played backward
    rep=int(mode[5:] or 3); seq=list(range(N))*rep
elif mode.startswith('seq'):      # two-part movement (box jump: up, then step down): in order, pause at frame K and at the end; 'seqKxR' shows each frame R times
    import re as _re; m_=_re.match(r'seq(\d+)(?:x(\d+))?',mode); K=int(m_.group(1)); rep=int(m_.group(2) or 1)
    seq=[k for k in list(range(K+1))+[K]*4+list(range(K+1,N))+[N-1]*3 for _ in range(rep)]
elif not mode.startswith('hold'):
    seq=list(range(N))+[N-1]*6; M=72
    for j in range(1,M):
        p=1-bez(j/M); seq.append(min(range(N),key=lambda k:abs(ps[k]-p)))
    seq+=[0]*4
else:   # symmetric loop (holds, breathing)
    rep=int(mode[4:] or 1); seq=[k for k in list(range(N))+list(range(N-2,0,-1)) for _ in range(rep)]
for n,k in enumerate(seq): shutil.copy('%s/flat/%03d.png'%(tmp,k),'%s/seq/%03d.png'%(tmp,n))
subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','25','-i',tmp+'/seq/%03d.png','-c:v','libx264','-pix_fmt','yuv420p','-crf','22','-movflags','+faststart',out+'.mp4'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','25','-i',tmp+'/seq/%03d.png','-vf','fps=12.5,split[a][b];[a]palettegen=max_colors=200[p];[b][p]paletteuse=dither=sierra2_4a','-loop','0',out+'.gif'],check=True)
print('frames',len(seq),os.path.getsize(out+'.mp4'),os.path.getsize(out+'.gif'))

shutil.rmtree(tmp,ignore_errors=True)      # the flat and seq frames are rebuilt from FRAMES_DIR every time; kept, 800 exercises took 40 GB
