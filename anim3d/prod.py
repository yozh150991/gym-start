import sys, os, subprocess, shutil
# usage: prod.py EXNAME [N=7] [PSFILE] — renders the next N missing frames of an exercise into prod/EXNAME (resumable)
B=(os.environ.get('AN_DIR') or os.path.dirname(os.path.abspath(__file__))).rstrip('/')+'/'; ex=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 7; psf=sys.argv[3] if len(sys.argv)>3 else B+'ps41.txt'
ps=open(psf).read().strip().split(','); d=B+'prod/'+ex; os.makedirs(d,exist_ok=True)
miss=[i for i in range(len(ps)) if not os.path.exists('%s/%s_%03d.png'%(d,ex,i))][:N]
if not miss: print('complete',len(ps)); sys.exit(0)
tmp=d+'_tmp'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
row=ex=='seated_row'
r=subprocess.run(['python3','-I',B+'scene_an.py',B+'anat.blend',tmp,','.join(ps[i] for i in miss),'24','main'] if row else ['python3','-I',B+'ex_an.py',B+'anat.blend',tmp,ex,','.join(ps[i] for i in miss),'24'],capture_output=True,text=True)
bad=[l for l in r.stdout.splitlines()+r.stderr.splitlines() if 'Error' in l or 'Traceback' in l]
for k,i in enumerate(miss):
    src='%s/%s_%03d.png'%(tmp,'main' if row else ex,k)
    if os.path.exists(src): shutil.move(src,'%s/%s_%03d.png'%(d,ex,i))
done=sum(os.path.exists('%s/%s_%03d.png'%(d,ex,i)) for i in range(len(ps)))
print(ex,'done',done,'of',len(ps),'errors',bad[:3])
