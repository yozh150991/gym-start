import numpy as np, json, struct
D='/home/claude/work/ext2/bp3d/assets/BodyParts3D_data'; inv=json.load(open('/home/claude/work/an/inv.json')); by={r['name']:r['id'] for r in inv}
def load(fid):
    with open(D+'/stl/'+fid+'.stl','rb') as fh:
        fh.seek(80); n=struct.unpack('<I',fh.read(4))[0]
        a=np.frombuffer(fh.read(n*50),dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]))
    return a['v'].astype(np.float64).reshape(-1,3)
Z=np.load('/home/claude/work/an/za/za_muscles.npz'); meta=json.load(open('/home/claude/work/an/za/za_muscles.json')); v=Z['v'].astype(np.float64)*1000; st=Z['start']; names=meta['names']
zi={n:i for i,n in enumerate(names)}
pairs=[('Latissimus dorsi muscle.l','left latissimus dorsi'),('Latissimus dorsi muscle.r','right latissimus dorsi'),('Medial head of gastrocnemius.l','medial head of left gastrocnemius'),('Soleus muscle.r','right soleus'),
('Long head of biceps brachii.l','long head of left biceps brachii'),('Long head of biceps brachii.r','long head of right biceps brachii'),('Rectus abdominis muscle.l','left rectus abdominis'),('Gluteus maximus muscle.r','right gluteus maximus'),
('Vastus lateralis muscle.l','left vastus lateralis'),('Tibialis anterior muscle.r','right tibialis anterior'),('Acromial part of deltoid muscle.l','acromial part of left deltoid'),('Descending part of trapezius muscle.r','descending part of right trapezius'),
('Brachioradialis muscle.l','left brachioradialis'),('Brachioradialis muscle.r','right brachioradialis'),('Sternocleidomastoid muscle.l','left sternocleidomastoid'),('Serratus anterior muscle.r','right serratus anterior'),('Semitendinosus muscle.l','left semitendinosus'),('Extensor digitorum.l','left extensor digitorum')]
A=[];B=[];lab=[]
for zn,bn in pairs:
    if zn not in zi or bn not in by: print('missing',zn in zi,bn in by,zn,bn); continue
    q=v[st[zi[zn]]:st[zi[zn]+1]]; p=load(by[bn])
    for fn in (lambda a:a.mean(0),lambda a:a.min(0),lambda a:a.max(0)): A.append(fn(q)); B.append(fn(p)); lab.append(zn)
A=np.array(A);B=np.array(B); keep=np.array(['trapezius' not in l for l in lab]); A=A[keep]; B=B[keep]; lab=[l for l,k in zip(lab,keep) if k]
# per-axis affine fit  B = s*A + t  (allow axis sign)
res=[]
for ax in range(3):
    M=np.stack([A[:,ax],np.ones(len(A))],1); s,t=np.linalg.lstsq(M,B[:,ax],rcond=None)[0]; r=B[:,ax]-(s*A[:,ax]+t); res.append((s,t,np.abs(r).mean(),np.abs(r).max()))
    print('axis',ax,'scale %.4f offset %.2f  mean|res| %.2f max %.2f mm'%res[-1])
P=np.stack([res[i][0]*A[:,i]+res[i][1] for i in range(3)],1); R=np.linalg.norm(P-B,axis=1)
for i in np.argsort(-R)[:8]: print(lab[i],['c','mn','mx'][i%3],R[i].round(1),(P[i]-B[i]).round(1))
json.dump({'s':[r[0] for r in res],'t':[r[1] for r in res]},open('/home/claude/work/an/za/reg.json','w'))
