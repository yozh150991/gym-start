import sys, os, struct, json, collections, math
import numpy as np
D=sys.argv[1]; OUT=sys.argv[2]
rows=json.load(open(OUT+'/inv.json')); byid={r['id']:r for r in rows}; byname={r['name']:r['id'] for r in rows}
cls=json.load(open(OUT+'/classes.json'))
comp=collections.defaultdict(set)
for i,line in enumerate(open(D+'/composite_parts.txt')):
    p=line.rstrip('\n').split('\t')
    if i: comp[p[0]].add(p[2])
HEADM=comp['FMA71287']
def load(fid):
    with open(D+'/stl/'+fid+'.stl','rb') as fh:
        fh.seek(80); n=struct.unpack('<I',fh.read(4))[0]
        a=np.frombuffer(fh.read(n*50),dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]))
    return a['v'].astype(np.float64)
def cluster(tv,cell):
    v=tv.reshape(-1,3); k=np.floor(v/cell).astype(np.int64)+(1<<16)
    code=(k[:,0]<<40)|(k[:,1]<<20)|k[:,2]
    uq,inv=np.unique(code,return_inverse=True); cnt=np.bincount(inv)
    nv=np.stack([np.bincount(inv,weights=v[:,i])/cnt for i in range(3)],1)
    f=inv.reshape(-1,3); keep=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2]); f=f[keep]
    fs=np.sort(f,1); fc=(fs[:,0].astype(np.int64)<<42)|(fs[:,1].astype(np.int64)<<21)|fs[:,2]
    _,ui=np.unique(fc,return_index=True); return nv,f[np.sort(ui)]
from scipy import ndimage as ndi
from skimage import measure
BALL=ndi.generate_binary_structure(3,1)
def remesh(tv,grow=1.5,fine=1.5,level=0.42,clo=5):
    # the source surfaces are stair-stepped voxel data: rebuild each muscle as a smooth closed surface
    v=tv.reshape(-1,3); A_=tv[:,0]; B_=tv[:,1]; C_=tv[:,2]
    pts=np.vstack([v,(A_+B_)/2,(B_+C_)/2,(A_+C_)/2,(A_+B_+C_)/3])
    pad=6+int(np.ceil(max(grow,0)/fine)); pad+=clo; lo=pts.min(0)-fine*pad; ijk=np.floor((pts-lo)/fine).astype(int); shp=ijk.max(0)+pad+1; shp+=shp%2
    S=np.zeros(shp,bool); S[ijk[:,0],ijk[:,1],ijk[:,2]]=True
    Fd=ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_fill_holes(S),structure=BALL,iterations=clo))   # also plugs pinholes and pits in the source data
    if grow>0: Fd=ndi.distance_transform_edt(~Fd)<=grow/fine
    G=ndi.gaussian_filter(Fd.astype(np.float32),1.0)
    G=G.reshape(shp[0]//2,2,shp[1]//2,2,shp[2]//2,2).mean((1,3,5))
    if G.max()<=level: return np.zeros((0,3)),np.zeros((0,3),np.int64)
    cv,cf,_,_=measure.marching_cubes(G,level,spacing=(2*fine,)*3); cv=cv+lo+fine; cf=cf.astype(np.int64)
    if (cv[cf[:,0]]*np.cross(cv[cf[:,1]],cv[cf[:,2]])).sum()<0: cf=cf[:,::-1].copy()
    # relax the surface a little: removes the odd folded triangle left by the surface extraction
    import scipy.sparse as sp_
    r_=np.concatenate([cf[:,0],cf[:,1],cf[:,2],cf[:,1],cf[:,2],cf[:,0]]); c_=np.concatenate([cf[:,1],cf[:,2],cf[:,0],cf[:,0],cf[:,1],cf[:,2]])
    A_=sp_.csr_matrix((np.ones(len(r_)),(r_,c_)),shape=(len(cv),len(cv))); A_.data[:]=1; dg_=np.asarray(A_.sum(1)).ravel(); dg_[dg_==0]=1
    for _ in range(7): cv=0.5*cv+0.5*(A_@cv)/dg_[:,None]
    return cv,cf
def tri_samples(Vx,Fx,step=2.0):
    # points covering every triangle densely enough for voxelisation (the new meshes have larger triangles)
    A_=Vx[Fx[:,0]]; B_=Vx[Fx[:,1]]; C_=Vx[Fx[:,2]]; L=np.maximum.reduce([np.linalg.norm(B_-A_,axis=1),np.linalg.norm(C_-B_,axis=1),np.linalg.norm(A_-C_,axis=1)])
    nn=np.clip(np.ceil(L/step).astype(int),1,24); out=[]
    for n_ in np.unique(nn):
        m_=nn==n_; ii,jj=np.meshgrid(np.arange(n_+1),np.arange(n_+1),indexing='ij'); k_=ii+jj<=n_; a_=ii[k_]/n_; b_=jj[k_]/n_; c_=1-a_-b_
        out.append((A_[m_][:,None,:]*a_[None,:,None]+B_[m_][:,None,:]*b_[None,:,None]+C_[m_][:,None,:]*c_[None,:,None]).reshape(-1,3))
    return np.vstack(out) if out else np.zeros((0,3))
def V(name): return load(byname[name]).reshape(-1,3)
def segd(P,a,b):
    ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); return np.linalg.norm(P-(a+t[:,None]*ab),axis=1),t
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
# ---------------- joints (mm)
J={}
for S,sg in (('left',1),('right',-1)):
    f=V(S+' femur'); med=f[:,0]<f[:,0].min()+50 if sg>0 else f[:,0]>f[:,0].max()-50
    J['hip_'+S]=f[(f[:,2]>f[:,2].max()-45)&med].mean(0); J['knee_'+S]=f[f[:,2]<f[:,2].min()+22].mean(0)
    t=V(S+' tibia'); J['ankle_'+S]=t[t[:,2]<t[:,2].min()+14].mean(0)-np.array([0,0,8.0])
    J['toe_'+S]=V('proximal phalanx of '+S+' second toe').mean(0); J['toetip_'+S]=V('distal phalanx of '+S+' second toe').mean(0)
    h=V(S+' humerus'); J['shoulder_'+S]=h[h[:,2]>h[:,2].max()-38].mean(0); J['elbow_'+S]=h[h[:,2]<h[:,2].min()+18].mean(0)
    ru=np.vstack([V(S+' radius'),V(S+' ulna')]); J['wrist_'+S]=ru[ru[:,2]<ru[:,2].min()+10].mean(0)
    c=V(S+' clavicle'); ax=np.abs(c[:,0]); J['clav_'+S]=c[ax<ax.min()+18].mean(0)
    def ends(name):
        v=V(name); c0=v.mean(0); w,e=np.linalg.eigh(np.cov((v-c0).T)); a=e[:,2]; p=(v-c0)@a
        A=v[p>np.quantile(p,0.85)].mean(0); B=v[p<np.quantile(p,0.15)].mean(0)
        return (A,B) if np.linalg.norm(A-J['wrist_'+S])<np.linalg.norm(B-J['wrist_'+S]) else (B,A)
    mc=ends(S+' third metacarpal bone'); J['handend_'+S]=mc[1]
    FN={'thumb':['first metacarpal bone','proximal phalanx of %s thumb','distal phalanx of %s thumb'],
        'index':['proximal phalanx of %s index finger','middle phalanx of %s index finger','distal phalanx of %s index finger'],
        'middle':['proximal phalanx of %s middle finger','middle phalanx of %s middle finger','distal phalanx of %s middle finger'],
        'ring':['proximal phalanx of %s ring finger','middle phalanx of %s ring finger','distal phalanx of %s ring finger'],
        'little':['proximal phalanx of %s little finger','middle phalanx of %s little finger','distal phalanx of %s little finger']}
    for fn,lst in FN.items():
        for k,nm in enumerate(lst):
            nm=(S+' '+nm) if '%s' not in nm else nm%S
            a,b=ends(nm); J['%s%d_%s'%(fn,k,S)]=a; J['%s%de_%s'%(fn,k,S)]=b
def disk(n): return V('intervertebral disk of '+n).mean(0)
J['root']=(J['hip_left']+J['hip_right'])/2
for k,n in (('L4','fourth lumbar vertebra'),('L1','first lumbar vertebra'),('T9','ninth thoracic vertebra'),('T5','fifth thoracic vertebra'),('T1','first thoracic vertebra'),('C2','axis')): J[k]=disk(n)
J['top']=np.array([0,J['C2'][1]-20,1641.0])
man=V('mandible'); J['chin']=np.array([0,man[:,1].min(),man[:,2].min()])
WX,WY=0.12,0.09
def bump(z): return ss(J['L4'][2],1230.0,z)*(1-ss(1345.0,1430.0,z))
def warp(P):
    P=np.array(P,float).copy(); a=bump(P[:,2]); P[:,0]*=1+WX*a; P[:,1]=-95+(P[:,1]+95)*(1+WY*a)
    nk=ss(1345.0,1385.0,P[:,2])*(1-ss(1480.0,1530.0,P[:,2]))*(1-ss(70.0,125.0,np.abs(P[:,0])))
    P[:,0]*=1+0.13*nk; P[:,1]=-78+(P[:,1]+78)*(1+0.13*nk); return P
J0={k:v.copy() for k,v in J.items()}
for k in list(J): J[k]=warp(J[k][None,:])[0]
BON=collections.OrderedDict()
def B(n,a,b,parent): BON[n]=(np.array(a,float),np.array(b,float),parent)
B('pelvis',J['root'],J['L4'],None); B('spine1',J['L4'],J['L1'],'pelvis'); B('spine2',J['L1'],J['T9'],'spine1'); B('spine3',J['T9'],J['T5'],'spine2')
B('chest',J['T5'],J['T1'],'spine3'); B('neck',J['T1'],J['C2'],'chest'); B('head',J['C2'],J['top'],'neck')
for S,s in (('left','L'),('right','R')):
    B('clav'+s,J['clav_'+S],J['shoulder_'+S],'chest'); B('upper'+s,J['shoulder_'+S],J['elbow_'+S],'clav'+s)
    e,w=J['elbow_'+S],J['wrist_'+S]
    B('fore1'+s,e,e+(w-e)/3,'upper'+s); B('fore2'+s,e+(w-e)/3,e+(w-e)*2/3,'fore1'+s); B('fore3'+s,e+(w-e)*2/3,w,'fore2'+s)
    B('hand'+s,w,J['handend_'+S],'fore3'+s)
    for fn in ('thumb','index','middle','ring','little'):
        par='hand'+s
        for k in range(3):
            B('%s%d%s'%(fn,k,s),J['%s%d_%s'%(fn,k,S)],J['%s%de_%s'%(fn,k,S)],par); par='%s%d%s'%(fn,k,s)
    B('thigh'+s,J['hip_'+S],J['knee_'+S],'pelvis'); B('shin'+s,J['knee_'+S],J['ankle_'+S],'thigh'+s); B('foot'+s,J['ankle_'+S],J['toe_'+S],'shin'+s); B('toe'+s,J['toe_'+S],J['toetip_'+S],'foot'+s)
BN=list(BON); BI={n:i for i,n in enumerate(BN)}
AX=['pelvis','spine1','spine2','spine3','chest','neck','head']; AXZ=[J['L4'][2],J['L1'][2],J['T9'][2],J['T5'][2],J['T1'][2],J['C2'][2]]
def w_axial(P):
    z=P[:,2]; W=np.zeros((len(P),len(BN))); prev=np.ones(len(P))
    for i,b in enumerate(AX):
        up=ss(AXZ[i]-30,AXZ[i]+30,z) if i<len(AXZ) else np.zeros(len(P))
        W[:,BI[b]]=prev-up if i<len(AXZ) else prev
        prev=up
    return W
def rho(P): return np.sqrt((P[:,0]/165.0)**2+((P[:,1]+95.0)/118.0)**2)
def soft(dl,taus):
    d=np.stack(dl,1); e=(d-d.min(1,keepdims=True))/np.array(taus)[None,:]; w=np.clip(1-e,0,1)**2; return w/w.sum(1,keepdims=True)
def w_arm(P,s,with_hand=True):
    names=['upper'+s,'FORE','hand'+s]+['%s%d%s'%(f,k,s) for f in ('thumb','index','middle','ring','little') for k in range(3)]
    dl=[];taus=[]
    d,_=segd(P,BON['upper'+s][0],BON['upper'+s][1]); dl.append(d); taus.append(32)
    df,tf=segd(P,BON['fore1'+s][0],BON['fore3'+s][1]); dl.append(df); taus.append(32)
    for n in names[2:]:
        d,_=segd(P,BON[n][0],BON[n][1]); dl.append(d); taus.append(14 if n.startswith('hand') else 7)
    w=soft(dl,taus); W=np.zeros((len(P),len(BN)))
    W[:,BI['upper'+s]]=w[:,0]
    h1=np.clip(1-np.abs(tf*3-0.5),0,1); h3=np.clip(1-np.abs(tf*3-2.5),0,1); h1=np.where(tf<1/6,1,h1); h3=np.where(tf>5/6,1,h3); h2=1-h1-h3
    for k,h in enumerate((h1,h2,h3)): W[:,BI['fore%d%s'%(k+1,s)]]=w[:,1]*h
    for i,n in enumerate(names[2:]): W[:,BI[n]]=w[:,2+i]
    return W
def w_girdle(P,s):
    Wa=w_axial(P); d,_=segd(P,BON['upper'+s][0],BON['upper'+s][1]); dax=110*np.clip(rho(P)-1,0,None)
    a=ss(-45,45,dax-d+10); W=Wa*(1-a)[:,None]; W[:,BI['upper'+s]]+=a; return W
def w_leg(P,s):
    hz=BON['thigh'+s][0][2]; Wa=w_axial(P)
    dp=np.hypot(110*np.clip(rho(P)-1,0,None),np.clip(hz-P[:,2],0,None))
    dt,_=segd(P,BON['thigh'+s][0],BON['thigh'+s][1]); dt=np.clip(dt-55,0,None)
    dsn,_=segd(P,BON['shin'+s][0],BON['shin'+s][1]); dfo,_=segd(P,BON['foot'+s][0],BON['toe'+s][1])
    w=soft([dp,dt,dsn,dfo],[45,45,32,25]); W=Wa*w[:,0:1]
    W[:,BI['thigh'+s]]+=w[:,1]; W[:,BI['shin'+s]]+=w[:,2]; W[:,BI['foot'+s]]+=w[:,3]; return W
def vnormals(v,f):
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); vn=np.zeros_like(v)
    for k in range(3): np.add.at(vn,f[:,k],fn)
    return vn/np.clip(np.linalg.norm(vn,axis=1,keepdims=True),1e-9,None)
def radial(P,a,b,kf):
    ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); q=a+t[:,None]*ab; return (P-q)*kf(t)[:,None]
KU=lambda t:0.26*np.sin(np.pi*t)**0.8
KF=lambda t:0.26*np.sin(np.pi*t**0.6)
KT=lambda t:0.42*np.sin(np.pi*t)**0.7
KS=lambda t:0.34*np.sin(np.pi*t**0.65)
def bulk_arm(P,s):
    du,_=segd(P,BON['upper'+s][0],BON['upper'+s][1]); df,_=segd(P,BON['fore1'+s][0],BON['fore3'+s][1]); w=soft([du,df],[30,30])
    return P+w[:,0:1]*radial(P,BON['upper'+s][0],BON['upper'+s][1],KU)+w[:,1:2]*radial(P,BON['fore1'+s][0],BON['fore3'+s][1],KF)
def bulk_leg(P,s):
    dt,_=segd(P,BON['thigh'+s][0],BON['thigh'+s][1]); ds_,_=segd(P,BON['shin'+s][0],BON['shin'+s][1]); w=soft([dt,ds_],[40,40])
    return P+w[:,0:1]*radial(P,BON['thigh'+s][0],BON['thigh'+s][1],KT)+w[:,1:2]*radial(P,BON['shin'+s][0],BON['shin'+s][1],KS)
INFL=(('deltoid',7),('pectoralis major',8),('latissimus',5),('trapezius',5),('gluteus maximus',9),('rectus abdominis',4),('external oblique',4),('biceps',3),('triceps',3),('teres m',3),('infraspinatus',3),('longissimus',3),('iliocostalis',3),('serratus anterior',3),('vastus',3),('rectus femoris',3),('gastrocnemius',3))
def rigid(P,b): W=np.zeros((len(P),len(BN))); W[:,BI[b]]=1; return W
# ---------------- part selection
GIRD=('pectoralis major','deltoid','latissimus','teres major','teres minor','supraspinatus','infraspinatus','subscapularis')
AXUL=('trapezius','rhomboid','levator scapulae','serratus anterior','subclavius','pectoralis minor')
TEND=('tendon of ','iliotibial tract','calcaneal tendon','inguinal ligament','intermediate tendon','retinaculum','aponeurosis','interosseous membrane','ligament')
parts=[]
# muscles: Z-Anatomy meshes (CC BY-SA 4.0 — BodyParts3D meshes cleaned and re-sculpted by a medical illustrator), aligned to our frame
ZA=np.load(OUT+'/za/za_muscles.npz'); ZM=json.load(open(OUT+'/za/za_muscles.json')); ZSC=0.9685; ZTR=np.array([0.0,-97.8,-11.2])
ZV=ZA['v'].astype(np.float64)*1000*ZSC+ZTR; ZF=ZA['f'].astype(np.int64); zst=ZA['start']; zfst=ZA['fstart']; zparts={}; ZL=set(); ZU=set()
ZSKIP=('spongios','cavernos','perine','sphincter','cremaster','urethr','iliotibial','inguinal','platysma','internal oblique','transversus abdominis','anal','coccygeus','levator ani','diaphragm','digastric','stylohyoid','mylohyoid','geniohyoid','intercostal','transversus thoracis','muscular system','arytenoid','cricothyroid','thyro','pharyn','glossus','palato','epicranial')
ZNECK=('trapezius','sternocleido','splenius','semispinalis','longissimus','levator scapulae','scalen','omohyoid','sternohyoid','longus','spinalis','multifidus','iliocostalis','obliquus','rectus posterior','rectus lateralis','rectus anterior','interspinales','rotatores')
LEGN=('glute','piriformis','obturator','gemellus','quadratus femoris','iliacus','psoas','tensor fasciae','pectineus','adductor brevis','adductor longus','adductor magnus','adductor minimus','gracilis','sartorius','rectus femoris','vastus','biceps femoris','semitendinosus','semimembranosus','gastrocnemius','soleus','plantaris','popliteus','tibialis','fibularis','extensor digitorum longus','extensor digitorum brevis','extensor hallucis','flexor digitorum longus','flexor digitorum brevis','flexor hallucis','calcaneal','of foot','hallucis','quadratus plantae','plantar interossei')
ARMN=('biceps brachii','triceps brachii','brachialis','brachioradialis','coracobrachialis','anconeus','pronator','supinator','carpi','pollicis','digitorum superficialis','digitorum profundus','extensor digitorum','extensor digiti','extensor indicis','palmaris','of hand','palmar interossei','opponens')
for i_,zn in enumerate(ZM['names']):
    base,suf=(zn[:-2],zn[-1]) if zn[-2:-1]=='.' else (zn,'')
    nm=base.lower().replace('(','').replace(')','').replace('abdominal oblique','oblique').replace(' muscle','').strip()+{'l':' left','r':' right'}.get(suf,'')
    cz=ZV[zst[i_]:zst[i_+1],2].mean()
    if 'trapezius' in nm: nm=nm.replace('ascending','@').replace('descending','ascending').replace('@','descending')   # Z-Anatomy labels are swapped vs Terminologia (descending = upper fibres)
    if ZM['omat'][i_]=='Text' or any(k in nm for k in ZSKIP) or (cz>1440 and not any(k in nm for k in ZNECK)): continue
    fid='Z%d'%i_; zparts[fid]=i_; parts.append((fid,nm,'muscle'))
    if any(k in nm for k in LEGN): ZL.add(fid)
    elif any(k in nm for k in ARMN+('pectoralis major','deltoid','latissimus','teres major','teres minor','supraspinatus','infraspinatus','subscapularis','trapezius','rhomboid','levator scapulae','serratus anterior','subclavius','pectoralis minor')): ZU.add(fid)
print('Z-Anatomy muscles used',len(zparts),'leg',len(ZL),'arm/girdle',len(ZU))
NECKSM=('sternocleido','scalen','omohyoid','sternohyoid','longus','levator scapulae','splenius','semispinalis capitis','subclavius')
def _fnu(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); return n/np.clip(np.linalg.norm(n,axis=1,keepdims=True),1e-12,None)
def zmesh(i_,grow,nm=''):
    import scipy.sparse as sp_
    v=ZV[zst[i_]:zst[i_+1]].copy(); f=ZF[zfst[i_]:zfst[i_+1]]-zst[i_]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
    if len(f)<4: return v,f
    r_=np.concatenate([f[:,0],f[:,1],f[:,2],f[:,1],f[:,2],f[:,0]]); c_=np.concatenate([f[:,1],f[:,2],f[:,0],f[:,0],f[:,1],f[:,2]])
    A_=sp_.csr_matrix((np.ones(len(r_)),(r_,c_)),shape=(len(v),len(v))); A_.data[:]=1; dg_=np.asarray(A_.sum(1)).ravel(); dg_[dg_==0]=1
    # frayed tendon ends (neck muscles at the collarbone, quadriceps over the knee) are smoothed: they read as dark teeth in a small picture
    sw=None
    if any(k in nm for k in NECKSM): sw=np.ones(len(v)); it_=10
    elif 'vastus' in nm or 'rectus femoris' in nm: sw=1-ss(455.0,525.0,v[:,2]); it_=12
    if sw is not None:
        for _ in range(it_): v=v+0.5*sw[:,None]*((A_@v)/dg_[:,None]-v)
    if grow>0:      # grow along smoothed normals (keeps the sculpted relief); where a face would fold over, the growth is reduced locally
        n_=vnormals(v,f)
        for _ in range(8): n_=0.5*n_+0.5*(A_@n_)/dg_[:,None]
        d_=n_/np.clip(np.linalg.norm(n_,axis=1,keepdims=True),1e-9,None)*grow; f0=_fnu(v,f); t_=np.ones(len(v)); v0=v
        for _ in range(7):
            v=v0+d_*t_[:,None]; bad=(f0*_fnu(v,f)).sum(1)<0.25
            if not bad.any(): break
            b_=np.zeros(len(v)); b_[f[bad].ravel()]=1; b_=np.maximum(b_,(A_@b_>0)); t_=np.where(b_>0,t_*0.55,t_); t_=np.minimum(t_,0.5*t_+0.5*(A_@t_)/dg_)
        v=v0+d_*t_[:,None]
    return v,f
for fid in sorted(cls['bone']):
    nm=byid[fid]['name']
    if any(k in nm for k in ('gingiva','concha','ethmoid','vomer','palatine','lacrimal','sphenoid','hyoid','membrane')): continue
    if byid[fid]['c'][2]>1440 and 'vertebra' not in nm and 'disk' not in nm: continue
    parts.append((fid,nm,'bone'))
print('parts',len(parts))
VV=[];FF=[];ATT=collections.defaultdict(list);WW=[];off=0;PID=[];pnames=[]
def side(nm,c):
    if 'left' in nm: return 'L'
    if 'right' in nm: return 'R'
    return 'L' if c[0]>20 else ('R' if c[0]<-20 else 'M')
NN=[]
def add(v,f,W,kind,u,tn,nm,sh=None,extra=None,na=1):
    global off
    if kind<2.5 and nm not in ('filler',):
        wz=min(J['wrist_left'][2],J['wrist_right'][2])+7; az=max(J['ankle_left'][2],J['ankle_right'][2])+15
        rm=((v[:,2]<wz)&(np.abs(v[:,0])>205))|(v[:,2]<az)
        if 'oblique' in nm or 'transversus abdominis' in nm:
            E_=np.interp(v[:,2],[807,847,887,927,967,1007,1047,1087,1127,1167,1207,1240],[26,46,63,72,73,75,81,87,88,91,88,84])
            ax0=np.abs(v[:,0]); fr_=(v[:,2]>J['root'][2]+20)&(v[:,1]<-60)
            v=v.copy(); v[:,1]+=np.where(fr_,13.0*(1-ss(E_-3,E_+15,ax0)),0.0)
            ro=(ax0<E_-9)&fr_
            if ro.any():
                f=f[~ro[f].all(1)]
                if len(f)<2: return
                used=np.zeros(len(v),bool); used[f.ravel()]=True; mv=ro&used
                sx_=np.where(v[mv,0]>=0,1.0,-1.0); v[mv,0]=sx_*(E_[mv]-11.0); v[mv,1]+=4.0
                ix=np.unique(f); rmap=-np.ones(len(v),np.int64); rmap[ix]=np.arange(len(ix)); f=rmap[f]
                v=v[ix]; W=W[ix]; u=u[ix]; tn=tn[ix]; rm=rm[ix]
                if sh is not None: sh=sh[ix]
        if rm.any():
            f=f[~rm[f].any(1)]
            if len(f)<2: return
            ix=np.unique(f); rmap=-np.ones(len(v),np.int64); rmap[ix]=np.arange(len(ix)); f=rmap[f]
            v=v[ix]; W=W[ix]; u=u[ix]; tn=tn[ix]
            if sh is not None: sh=sh[ix]
    NN.append(vnormals(v,f)); ATT['na'].append(np.full(len(v),na,np.float32))
    for k in ('eye','lip','brow','nail','groove','cuff'):
        e_=(extra or {}).get(k,0.0); ATT[k].append((np.full(len(v),e_) if np.isscalar(e_) else e_).astype(np.float32))
    import zlib
    ATT['var'].append(np.full(len(v),(zlib.crc32(nm.encode())%1000)/999.0,np.float32))
    ATT['sh'].append(np.zeros(len(v),np.float32) if sh is None else sh.astype(np.float32))
    VV.append(v); FF.append(f+off); WW.append(W.astype(np.float32)); n=len(v); off+=n
    for k in ('tex','uvx','uvy'): ATT[k].append(np.zeros(n,np.float32))
    ATT['kind'].append(np.full(n,kind,np.float32)); ATT['u'].append(u.astype(np.float32)); ATT['tn'].append(tn.astype(np.float32))
    PID.append(np.full(n,len(pnames),np.int32)); pnames.append(nm)
ulm=set(cls['ulm'])|ZU; llm=set(cls['llm'])|ZL
for fid,nm,kd in parts:
    dl_=2.0
    for k_,dv_ in INFL:
        if k_ in nm: dl_=dv_
    if fid in zparts: v,f=zmesh(zparts[fid],max(dl_-0.5,0.0),nm)
    else: tv=load(fid); v,f=cluster(tv,3.0)
    if len(f)<4: continue
    v=warp(v); c=v.mean(0); s=side(nm,c); n=len(v)
    HZ=J['root'][2]; shz=((v[:,2]>HZ-150)&(v[:,2]<HZ+75)).astype(np.float32)
    u=np.zeros(n); tn=np.zeros(n)
    if kd=='bone':
        if 'femur' in nm or 'patella' in nm: W=rigid(v,'thigh'+s)
        elif 'tibia' in nm or 'fibula' in nm or 'membrane of' in nm and 'leg' in nm: W=rigid(v,'shin'+s)
        elif any(k in nm for k in ('calcaneus','talus','cuboid','cuneiform','navicular','metatarsal','toe','plantar','sesamoid')): W=rigid(v,'foot'+s)
        elif 'humerus' in nm: W=rigid(v,'upper'+s)
        elif 'radius' in nm or 'ulna' in nm or 'forearm' in nm: W=w_arm(v,s); W[:,BI['upper'+s]]=0; W[:,[BI[b] for b in BN if b[:-1] in ('hand',) or b[:-2] in ('thumb','index','middle','ring','little')]]=0; W/= np.clip(W.sum(1,keepdims=True),1e-9,None)
        elif 'phalanx' in nm or 'metacarpal' in nm or any(k in nm for k in ('capitate','hamate','lunate','pisiform','scaphoid','trapezium','trapezoid','triquetral')):
            W=w_arm(v,s); W[:,BI['upper'+s]]=0
            for k in (1,2,3): W[:,BI['fore%d%s'%(k,s)]]=0
            W/=np.clip(W.sum(1,keepdims=True),1e-9,None)
        elif 'clavicle' in nm or 'scapula' in nm: W=rigid(v,'chest'); a_=ss(55,150,np.abs(v[:,0]))*0.85; W[:,BI['chest']]=1-a_; W[:,BI['clav'+s]]=a_
        elif 'hip bone' in nm or 'sacrum' in nm: W=rigid(v,'pelvis')
        elif c[2]>J['chin'][2]-5 and 'vertebra' not in nm and 'disk' not in nm: W=rigid(v,'head')
        else: W=w_axial(v)
        add(v,f,W,2,u,tn,nm,None,None,0 if abs(c[0])>175 else 1); continue
    isleg=fid in llm or (fid not in ulm and c[2]<760 and abs(c[0])<175 and s in 'LR')
    isarm=(fid in ulm and not any(k in nm for k in GIRD+AXUL)) or (fid not in ulm and fid not in llm and abs(c[0])>190 and s in 'LR')
    dl=2.0
    for k,dv in INFL:
        if k in nm: dl=dv
    if isleg: v=bulk_leg(v,s); W=w_leg(v,s)
    elif isarm: v=bulk_arm(v,s); W=w_arm(v,s)
    elif fid in ulm and any(k in nm for k in GIRD): W=w_girdle(v,s)
    else: W=w_axial(v)
    if fid in ulm and any(k in nm for k in GIRD+AXUL) and s in 'LR':
        a_=(ss(55,150,np.abs(v[:,0]))*ss(1195,1265,v[:,2])*0.85)[:,None]; axi=[BI[b] for b in AX]
        mv=W[:,axi]*a_; W[:,axi]-=mv; W[:,BI['clav'+s]]+=mv.sum(1)
    c=v.mean(0)
    # fibres
    w_,e=np.linalg.eigh(np.cov((v-c).T)); e1,e2,e3=e[:,2],e[:,1],e[:,0]; p1=(v-c)@e1; t=(p1-p1.min())/(np.ptp(p1)+1e-9)
    fan=None; S_='left' if s=='L' else 'right'
    if s in 'LR':
        sh=J['shoulder_'+S_]
        if 'latissimus' in nm or 'pectoralis major' in nm or 'teres major' in nm: fan=v[np.argmin(np.linalg.norm(v-(sh-np.array([0,0,60.0])),axis=1))]
        elif 'deltoid' in nm: fan=v[np.argmin(v[:,2])]
        elif 'trapezius' in nm: fan=v[np.argmax(np.abs(v[:,0]))]
        elif 'gluteus maximus' in nm: fan=v[np.argmin(v[:,2]-0.5*np.abs(v[:,0]))]
        elif 'serratus anterior' in nm: fan=v[np.argmax(v[:,1]+0.3*v[:,2])]
    if fan is not None:
        r=v-fan; a=r@e1; b=r@e2
        if abs(np.mean(a))<abs(np.mean(b)): a,b=b,a
        R=np.linalg.norm(c-fan); u=np.arctan2(b,np.abs(a)+1e-6)*R; dist=np.linalg.norm(r,axis=1); tn=1-ss(0.06,0.16,dist/(dist.max()+1e-9))
    elif 'external oblique' in nm:
        dirv=np.array([-0.55 if s=='L' else 0.55,-0.25,-0.8]); dirv/=np.linalg.norm(dirv); nrm=np.cross(dirv,e3); u=(v-c)@nrm
    elif w_[0]/max(w_[1],1e-9)<0.12: u=(v-c)@e2
    else:
        q2=(v-c)@e2; q3=(v-c)@e3; R=np.sqrt(q2*q2+q3*q3).mean(); u=np.arctan2(q3,q2)*R
        if w_[2]/max(w_[1],1e-9)>4: tn=ss(0.78,0.97,np.abs(2*t-1))
    if 'rectus abdominis' in nm:
        u=v[:,0].copy()
        zz=(v[:,2]-v[:,2].min())/np.ptp(v[:,2]); band=np.minimum.reduce([np.abs(zz-k) for k in (0.42,0.58,0.74)]); tn=np.maximum(tn,1-ss(0.008,0.02,band))
    kind=1 if any(k in nm for k in TEND) else 0
    add(v,f,W,kind,u,tn,nm,None,None,0 if isarm else 1)
print('muscle+bone verts',off)
# ---------------- skin pieces
sv,sf=cluster(load('FMA7163'),2.5); sv=warp(sv); vn=vnormals(sv,sf)
def piece(mask,W_fn,kind,nm,offs=0.0,post=None,anyv=False,face=False,exfn=None):
    fm=mask[sf].any(1) if anyv else mask[sf].all(1); f=sf[fm]; idx=np.unique(f); remap=-np.ones(len(sv),np.int64); remap[idx]=np.arange(len(idx))
    v=sv[idx]+vn[idx]*offs
    if post: v=post(v)
    ex=exfn(v) if exfn else None
    if face:
        X,Y,Z=v[:,0],v[:,1],v[:,2]; ax=np.abs(X); fr=Y<-140
        dx=ax-30.5; dz=Z-1527.0; el=(dx/11.0)**2+(dz/4.8)**2
        eye=np.where(fr&(el<1),0.5,0.0); eye=np.where(fr&(el<1)&(dx*dx+dz*dz<5.0**2),1.0,eye)
        lid=fr&(el>=1)&((dx/12.5)**2+((dz-1.2)/6.2)**2<1)&(dz>0)
        bz=1546.0+3.0*np.sin(np.clip((ax-9)/44.0,0,1)*np.pi)-2.5*np.clip((ax-40)/14.0,0,1)
        brow=(fr&(ax>9)&(ax<54)&(np.abs(Z-bz)<3.2-1.6*np.clip((ax-36)/18.0,0,1))).astype(float)
        brow=np.maximum(brow,lid.astype(float))
        lw=5.2*np.clip(1-(X/24.0)**2,0,1); lip=((Y<-160)&(ax<24)&(np.abs(Z-1468.5)<lw)).astype(float)
        ex={'eye':eye,'lip':lip,'brow':brow}
    add(v,remap[f],W_fn(v),kind,np.zeros(len(v)),np.zeros(len(v)),nm,None,ex)
z=sv[:,2]; x=sv[:,0]
# ---------------- fillers: central fascia strip and knee capsules
Vc0=np.vstack(VV); zs_=np.arange(J['root'][2]+70,J['chin'][2]-6,6.0); yy=[]
for zc_ in zs_:
    m=(np.abs(Vc0[:,0])<28)&(np.abs(Vc0[:,2]-zc_)<6)
    yy.append(Vc0[m,1].min() if m.any() else np.nan)
yy=np.array(yy); ok=~np.isnan(yy); yy=np.interp(zs_,zs_[ok],yy[ok]); yy=np.convolve(np.pad(yy,3,mode='edge'),np.ones(7)/7,mode='valid')
thr=zs_>1345; ch_=(zs_>1215)&(~thr); back=np.where(thr,9.0,np.where(ch_,7.0,8.0)); wd=np.where(thr,13.0,np.where(ch_,10.0,7.0))
sv_l=np.stack([-wd,yy+back,zs_],1); sv_r=np.stack([wd,yy+back,zs_],1); SVf=np.vstack([sv_l,sv_r]); n_=len(zs_)
SFf=np.array([[i,i+n_,i+1] for i in range(n_-1)]+[[i+1,i+n_,i+n_+1] for i in range(n_-1)])
add(SVf,SFf,w_axial(SVf),1,np.zeros(len(SVf)),np.zeros(len(SVf)),'filler')
for S_,s_ in (('left','L'),('right','R')):
    kc=J['knee_'+S_]+np.array([0,7.0,0]); th_=np.linspace(0,np.pi,11); ph_=np.linspace(0,2*np.pi,17)[:-1]
    kv=np.array([[kc[0]+40*np.sin(a)*np.cos(b),kc[1]+38*np.sin(a)*np.sin(b),kc[2]+52*np.cos(a)] for a in th_ for b in ph_]); kf=[]
    for i in range(10):
        for j in range(16):
            a0=i*16+j; a1=i*16+(j+1)%16; b0=a0+16; b1=a1+16; kf+= [[a0,b0,a1],[a1,b0,b1]]
    add(kv,np.array(kf),w_leg(kv,s_),1,np.zeros(len(kv)),np.zeros(len(kv)),'filler')
    sx_=1 if s_=='L' else -1; pc=J['knee_'+S_]+np.array([8.0*sx_,25.0,40.0])     # hollow behind the knee
    pv=np.array([[pc[0]+22*np.sin(a_)*np.cos(b_),pc[1]+12*np.sin(a_)*np.sin(b_),pc[2]+28*np.cos(a_)] for a_ in th_ for b_ in ph_])
    add(pv,np.array(kf),w_leg(pv,s_),1,np.zeros(len(pv)),np.zeros(len(pv)),'filler')
# ---------------- head: the user's reference bust (MakeHuman-based, textured), read as data only
import base64
from PIL import Image
REFD=os.environ.get('HEADREF') or os.path.dirname(os.path.abspath(__file__))+'/headref'; RH=json.load(open(REFD+'/head.json')); HS=1.22; HZ0=1408.0; HY0=-73.2
def rmesh(nm):
    m_=RH['meshes'][nm]; n_=m_['count']; p_=np.frombuffer(base64.b64decode(m_['pos']),'<f4').reshape(-1,3)[:n_].astype(np.float64)
    uv_=np.frombuffer(base64.b64decode(m_['uv']),'<u2').reshape(-1,2)[:n_]/65535.0
    ix_=np.frombuffer(base64.b64decode(m_['idx']),'<u4' if m_.get('wide') else '<u2').reshape(-1,3).astype(np.int64)
    return p_,np.stack([p_[:,0]*HS,-p_[:,2]*HS+HY0,p_[:,1]*HS+HZ0],1),np.stack([uv_[:,0],1-uv_[:,1]],1),ix_
SKINRGB=[0.60,0.40,0.31]
for ti_,nm_ in enumerate(('skin','eyes','brows','lashes','hair'),1):
    pr_,hv,huv,hf=rmesh(nm_); ex_={}
    if nm_=='skin':
        ZC0,ZC1=HZ0-31.0*HS,HZ0-9.0*HS; tb_=ss(-95.0,-35.0,hv[:,1]); hc_=1-np.clip((hv[:,2]-(ZC0+tb_*55.0))/(ZC1-ZC0),0,1)**2*(3-2*np.clip((hv[:,2]-(ZC0+tb_*55.0))/(ZC1-ZC0),0,1)); hf=hf[(hc_[hf]<0.97).any(1)]; ex_['cuff']=hc_          # skin covers the upper neck and fades out toward its base
        im_=np.asarray(Image.open(REFD+'/tex-skin.jpg').convert('RGB')).astype(np.float64)/255.0; fm_=(pr_[:,1]>25)&(pr_[:,1]<150)&(pr_[:,2]>45)
        px_=im_[np.clip(((1-huv[fm_,1])*im_.shape[0]).astype(int),0,im_.shape[0]-1),np.clip((huv[fm_,0]*im_.shape[1]).astype(int),0,im_.shape[1]-1)]
        SKINRGB=[0.68,0.36,0.24]   # matched by eye to the rendered face (the plain texture average came out too red)
    if nm_=='eyes': ex_['eye']=np.full(len(hv),0.25)
    ix_=np.unique(hf); rm_=-np.ones(len(hv),np.int64); rm_[ix_]=np.arange(len(ix_)); hf=rm_[hf]; hv=hv[ix_]; huv=huv[ix_]; ex_={k:a[ix_] for k,a in ex_.items()}
    add(hv,hf,w_axial(hv),3,np.zeros(len(hv)),np.zeros(len(hv)),'head '+nm_,None,ex_)
    ATT['tex'][-1][:]=ti_; ATT['uvx'][-1][:]=huv[:,0]; ATT['uvy'][-1][:]=huv[:,1]
CHN=np.array([0.0,-80.0*HS+HY0,HZ0])
for S,s,sg in (('left','L',1),('right','R',-1)):
    wzz=J['wrist_'+S][2]; azz=J['ankle_'+S][2]
    HZ0,HZ1=wzz+8,wzz+40; FZ0,FZ1=azz+16,azz+52
    def tuckf(P,a=BON['fore1'+s][0],b=BON['fore3'+s][1],z0=wzz-5,z1=wzz+45):
        ab=(b-a)/np.linalg.norm(b-a); q=a+((P-a)@ab)[:,None]*ab; return q+(P-q)*(1-0.42*ss(z0,z1,P[:,2]))[:,None]
    def tuckl(P,a=BON['shin'+s][0],b=BON['shin'+s][1],z0=azz+8,z1=azz+60):
        ab=(b-a)/np.linalg.norm(b-a); q=a+((P-a)@ab)[:,None]*ab; return q+(P-q)*(1-0.25*ss(z0,z1,P[:,2]))[:,None]
    def exh(P,s=s,z0=HZ0,z1=HZ1,wzz=wzz):
        nail=np.zeros(len(P)); gr=np.zeros(len(P)); Dn=np.array([0,1.0,0])
        for fn in ('thumb','index','middle','ring','little'):
            a,b=BON[fn+'2'+s][0],BON[fn+'2'+s][1]; d,t=segd(P,a,b); c_=a+t[:,None]*(b-a); ax=(b-a)/np.linalg.norm(b-a)
            dn=Dn-(Dn@ax)*ax; dn/=np.linalg.norm(dn); lat=np.cross(ax,dn); hw=6.3 if fn=='thumb' else 5.0
            q=P-c_; nail=np.maximum(nail,((d<11)&(t>0.36)&(t<0.985)&(np.abs(q@lat)<hw*(1-0.45*np.clip((t-0.8)/0.2,0,1)**2))&(q@dn>1.8)).astype(float))
            for jb in (fn+'1',fn+'2'):          # creases at the finger joints
                j0=BON[jb+s][0]; j1=BON[jb+s][1]; ax2=(j1-j0)/np.linalg.norm(j1-j0); rr=np.linalg.norm(P-j0,axis=1); h=(P-j0)@ax2
        return {'nail':nail,'groove':gr,'cuff':ss(wzz+48,wzz+67,P[:,2])}
    TO=('big toe','second toe','third toe','fourth toe','little toe')
    def exf(P,S=S,z0=FZ0,z1=FZ1,azz=azz):
        ax_=[(V('proximal phalanx of %s %s'%(S,t_)).mean(0),V('distal phalanx of %s %s'%(S,t_)).mean(0)) for t_ in TO]
        seg=[(a+(a-b)*0.6,b+(b-a)*0.5) for a,b in ax_]
        D=np.stack([segd(P,a,b)[0] for a,b in seg],1); o=np.argsort(D,1); Ds=np.take_along_axis(D,o,1)
        Cp=np.stack([a+segd(P,a,b)[1][:,None]*(b-a) for a,b in seg],1); ar=np.arange(len(P))
        mid=(Cp[ar,o[:,0]]+Cp[ar,o[:,1]])/2; ymax=max(a[1] for a,b in ax_)+12
        g=(1-ss(0.4,3.2,Ds[:,1]-Ds[:,0]))*(P[:,1]<ymax)*(Ds[:,0]<16)*(1-ss(ymax-10,ymax,P[:,1]))
        dv=mid-P; dv/=np.clip(np.linalg.norm(dv,axis=1,keepdims=True),1e-6,None); P+=dv*(3.2*g)[:,None]     # real clefts between the toes
        nail=np.zeros(len(P)); Up=np.array([0,0,1.0])
        for a,b in ax_:
            ax=(b-a)/np.linalg.norm(b-a); up=Up-(Up@ax)*ax; up/=np.linalg.norm(up); lat=np.cross(ax,up); q=P-b
            nail=np.maximum(nail,((np.abs(q@lat)<5.2)&(q@ax>-5.5)&(q@ax<6.0)&(q@up>1.5)&(np.linalg.norm(q,axis=1)<12)).astype(float))
        return {'groove':0.42*g,'nail':nail,'cuff':ss(azz+70,azz+92,P[:,2])}
    dfo=segd(sv,BON['fore1'+s][0],BON['hand'+s][1])[0]
    piece(((z<wzz-15)&(x*sg>195))|((z>=wzz-15)&(z<wzz+70)&(dfo<50)&(x*sg>0)),lambda P,s=s:w_arm(P,s),3,'skin hand '+S,0.0,tuckf,False,False,exh)
    ATT['tn'][-1]=ss(HZ0-12,HZ0-2,VV[-1][:,2]).astype(np.float32)
    piece((z<azz+95)&(x*sg>0),lambda P,s=s:w_leg(P,s),3,'skin foot '+S,0.0,tuckl,False,False,exf)
    ATT['tn'][-1]=ss(FZ0-12,FZ0-2,VV[-1][:,2]).astype(np.float32)
dfa=np.minimum.reduce([segd(sv,BON[b][0],BON[b][1])[0] for b in ('upperL','upperR','handL','handR')]+[segd(sv,BON['fore1'+s][0],BON['fore3'+s][1])[0] for s in 'LR'])
hz=J['root'][2]
def w_short(P):
    WL=w_leg(P,'L'); WR=w_leg(P,'R'); m=(P[:,0]>0)[:,None]; return np.where(m,WL,WR)
def post_short(P):
    P=P.copy(); P[:,2]=np.clip(P[:,2],hz-178,hz+98)
    L=P[:,0]>0; P[L]=bulk_leg(P[L],'L'); P[~L]=bulk_leg(P[~L],'R')
    zb=np.floor((P[:,2]-(hz-180))/10).astype(int); ax=np.abs(P[:,0]); ref={}
    for b in np.unique(zb):
        m=(zb==b)&(ax>60)&(ax<100)
        if m.any(): ref[b]=P[m,1].min()
    for b,yr in ref.items():
        m=(zb==b)&(ax<60)&(P[:,1]<yr); P[m,1]=yr
    return P

# ---------------- cloth shorts: a smooth shell grown around the pelvis and upper thighs
from scipy.spatial import cKDTree
Vc=np.vstack(VV); Fc=np.vstack(FF); Wc=np.vstack(WW); na=np.concatenate(ATT['na']); kd_=np.concatenate(ATT['kind'])
ZL,ZH=hz-144.0,hz+69.0; VS=3.0
zone=(Vc[:,2]>ZL-40)&(Vc[:,2]<ZH+40)&(na>0.5)&(kd_<2.5)&(np.abs(Vc[:,0])<230)
Fz=Fc[zone[Fc].any(1)]; pts=tri_samples(Vc,Fz,2.0); pts=pts[(pts[:,2]>ZL-40)&(pts[:,2]<ZH+40)]
lo=pts.min(0)-VS*8; ijk=np.floor((pts-lo)/VS).astype(int); S=np.zeros(ijk.max(0)+17,bool); S[ijk[:,0],ijk[:,1],ijk[:,2]]=True
C=ndi.binary_closing(S,structure=BALL,iterations=2)
for k in range(C.shape[2]): C[:,:,k]=ndi.binary_fill_holes(C[:,:,k])
X=lo[0]+(np.arange(C.shape[0])+0.5)*VS; Y=lo[1]+(np.arange(C.shape[1])+0.5)*VS; Z=lo[2]+(np.arange(C.shape[2])+0.5)*VS
C2=ndi.binary_closing(C,structure=BALL,iterations=6)
box=(np.abs(X)[:,None,None]<75)&(Y[None,:,None]<-60)&(Z[None,None,:]>hz-95)&(Z[None,None,:]<hz+45)
C=C|(C2&box)
cloth=ndi.distance_transform_edt(~C)*VS<=5.0
ix0=int(np.floor((0-lo[0])/VS)); gap=(~C[ix0-1:ix0+1].any(0))&(Z[None,:]<hz-60)
for ii_ in (ix0-1,ix0): cloth[ii_][gap]=False
G=ndi.gaussian_filter(cloth.astype(np.float32),1.0)
pos,f,_,_=measure.marching_cubes(G,0.5,spacing=(VS,VS,VS)); pos=pos+lo+VS*0.5; f=f.astype(np.int64)
if (pos[f[:,0]]*np.cross(pos[f[:,1]],pos[f[:,2]])).sum()<0: f=f[:,::-1].copy()
zf=pos[:,2][f]; f=f[~((zf>ZH).all(1)|(zf<ZL).all(1))]
ix=np.unique(f); rmap=-np.ones(len(pos),np.int64); rmap[ix]=np.arange(len(ix)); f=rmap[f]; pos=pos[ix]
hemT=pos[:,2]>=ZH; hemB=pos[:,2]<=ZL; pos[:,2]=np.clip(pos[:,2],ZL,ZH)
import scipy.sparse as sp
r_=np.concatenate([f[:,0],f[:,1],f[:,2],f[:,1],f[:,2],f[:,0]]); c_=np.concatenate([f[:,1],f[:,2],f[:,0],f[:,0],f[:,1],f[:,2]])
A=sp.csr_matrix((np.ones(len(r_)),(r_,c_)),shape=(len(pos),len(pos))); A.data[:]=1; deg=np.asarray(A.sum(1)).ravel(); deg[deg==0]=1
for _ in range(4):
    pos=0.5*pos+0.5*(A@pos)/deg[:,None]; pos[hemT,2]=ZH; pos[hemB,2]=ZL
tree=cKDTree(Vc[zone]); d,i=tree.query(pos); Wsh=np.zeros((len(pos),len(BN)))   # broad, smooth bend at the hips instead of pleats
_nr=np.array([0,-0.42,-0.91]); _nr/=np.linalg.norm(_nr); _sL=ss(-18.0,18.0,pos[:,0])
Wsh[:,BI['thighL']]=ss(-30.0,60.0,(pos-J['hip_left'])@_nr)*_sL; Wsh[:,BI['thighR']]=ss(-30.0,60.0,(pos-J['hip_right'])@_nr)*(1-_sL); Wsh[:,BI['pelvis']]=1-Wsh.sum(1)
for _ in range(10): Wsh=0.5*Wsh+0.5*(A@Wsh)/deg[:,None]
Wsh/=Wsh.sum(1,keepdims=True)
add(pos,f,Wsh,4,np.zeros(len(pos)),np.zeros(len(pos)),'shorts',np.ones(len(pos)))
print('shorts verts',len(pos),'median gap',np.median(d))
# ---------------- under-layer: a closed core just beneath the muscles (backs every hole and crack)
from scipy import ndimage as ndi
from skimage import measure
Vc=np.vstack(VV); Fc=np.vstack(FF); Wc=np.vstack(WW); kd_=np.concatenate(ATT['kind']); na_=np.concatenate(ATT['na']); pidc=np.concatenate(PID)
GR={'ax':[BI[b] for b in ('pelvis','spine1','spine2','spine3','chest','neck','head','clavL','clavR')]}
for s in 'LR':
    GR['arm'+s]=[BI[b] for b in BN if b.endswith(s) and b[:4] in ('uppe','fore','hand','thum','inde','midd','ring','litt')]
    GR['leg'+s]=[BI[b] for b in BN if b.endswith(s) and b[:4] in ('thig','shin','foot','toe'+s)]
gk=list(GR); gw=np.stack([Wc[:,GR[g]].sum(1) for g in gk],1); dom=gw.argmax(1)
base=(kd_<2.5); npart=len(pnames); VS=3.0; ball=ndi.generate_binary_structure(3,1)
tot=np.bincount(pidc[base],minlength=npart)
for gi,g in enumerate(gk):
    cnt=np.bincount(pidc[base&(dom==gi)],minlength=npart); mem=(cnt>0.15*np.clip(tot,1,None))&(tot>0)
    vm=base&mem[pidc]; F_=Fc[vm[Fc].all(1)]
    A_=Vc[F_[:,0]]; B_=Vc[F_[:,1]]; C_=Vc[F_[:,2]]
    pts=np.vstack([Vc[vm],tri_samples(Vc,F_,2.0)])
    lo=pts.min(0)-VS*6; ijk=np.floor((pts-lo)/VS).astype(int); S=np.zeros(ijk.max(0)+7,bool); S[ijk[:,0],ijk[:,1],ijk[:,2]]=True
    Cc=ndi.binary_closing(S,structure=ball,iterations=2); Fd=ndi.binary_fill_holes(Cc)
    if g=='ax':   # fill the hollows above the collar bones so they read as fascia, not as black holes
        Zc=lo[2]+(np.arange(Fd.shape[2])+0.5)*VS; bx=(Zc>J['shoulder_left'][2]-25)&(Zc<J['chin'][2]-10)
        Fd[:,:,bx]|=ndi.binary_erosion(ndi.binary_closing(Fd,structure=ball,iterations=8),structure=ball,iterations=3)[:,:,bx]
    E=ndi.binary_erosion(Fd,structure=ball,iterations=2); E=ndi.binary_opening(E,structure=ball,iterations=1)
    G=ndi.gaussian_filter(E.astype(np.float32),0.8)
    if G.max()<0.5: continue
    cv,cf,_,_=measure.marching_cubes(G,0.5,spacing=(VS,VS,VS)); cv=cv+lo+VS*0.5; cf=cf.astype(np.int64)
    # keep only the main body of the under-layer: small islands (e.g. under the adductors) get axial weights and stretch across bent hips
    from scipy.sparse.csgraph import connected_components as _cc
    _A=sp.coo_matrix((np.ones(len(cf)*3),(np.r_[cf[:,0],cf[:,1],cf[:,2]],np.r_[cf[:,1],cf[:,2],cf[:,0]])),shape=(len(cv),len(cv)))
    _n,_lab=_cc(_A,directed=False); _cnt=np.bincount(_lab); _keep=_cnt[_lab]>=0.05*_cnt.max()
    if not _keep.all():
        _map=-np.ones(len(cv),np.int64); _map[_keep]=np.arange(_keep.sum()); cf=_map[cf[_keep[cf].all(1)]]; cv=cv[_keep]
    a_=cv[cf[:,0]]; vol=(a_*np.cross(cv[cf[:,1]],cv[cf[:,2]])).sum()/6
    if vol<0: cf=cf[:,::-1].copy()
    trc=cKDTree(Vc[vm]); _,ic_=trc.query(cv); Wn=Wc[vm][ic_].astype(np.float64)
    r_=np.concatenate([cf[:,0],cf[:,1],cf[:,2],cf[:,1],cf[:,2],cf[:,0]]); c_=np.concatenate([cf[:,1],cf[:,2],cf[:,0],cf[:,0],cf[:,1],cf[:,2]])
    Ac=sp.csr_matrix((np.ones(len(r_)),(r_,c_)),shape=(len(cv),len(cv))); Ac.data[:]=1; dg=np.asarray(Ac.sum(1)).ravel(); dg[dg==0]=1
    for _ in range(6): Wn=0.5*Wn+0.5*(Ac@Wn)/dg[:,None]
    Wn/=Wn.sum(1,keepdims=True)
    add(cv,cf,Wn,1,np.zeros(len(cv)),np.zeros(len(cv)),'core_'+g,extra={'groove':1.0},na=0 if g.startswith('arm') else 1)
    print('core',g,'parts',int(mem.sum()),'verts',len(cv),'vol(l)',round(abs(vol)/1e6,1))
# ---------------- wrists and ankles: the muscle ends fade out over the skin (no hard edge)
for S,s,sg in (('left','L',1),('right','R',-1)):
    for z0,z1,hand in ((J['wrist_'+S][2]+8,J['wrist_'+S][2]+40,True),(J['ankle_'+S][2]+16,J['ankle_'+S][2]+52,False)):
        for k in range(len(VV)):
            if ATT['kind'][k][0]>2.5 or (ATT['na'][k][0]>0.5)==hand: continue
            P=VV[k]; m=(P[:,2]<z1)&(P[:,0]*sg>0)
            z1b=z1+(45 if (abs(ATT['kind'][k][0]-2)<0.5 and not hand) else 0); m=(P[:,2]<z1b)&(P[:,0]*sg>0)
            if m.any(): ATT['cuff'][k][m]=np.maximum(ATT['cuff'][k][m],1-ss(z0,z1b,P[m,2]))
# ---------------- layer order: keep deeper parts a few mm under the thin superficial sheets (otherwise they show through once the arm moves)
Vc=np.vstack(VV); Fc=np.vstack(FF); pidc=np.concatenate(PID); kd_=np.concatenate(ATT['kind']); Nc=vnormals(Vc,Fc); Nc=Nc/np.clip(np.linalg.norm(Nc,axis=1,keepdims=True),1e-9,None)
SHEETS=(('trapezius',5.0),('deltoid',5.0),('pectoralis major',6.0),('latissimus dorsi',7.0)); rank=np.full(len(pnames),99)
for i_,n_ in enumerate(pnames):
    for r_,(k_,m_) in enumerate(SHEETS):
        if k_ in n_: rank[i_]=r_
rk=rank[pidc]; npush=0; Vc_0=Vc.copy()
for r_,(k_,m_) in enumerate(SHEETS):
    for sg in (1,-1):
        cen=np.array(J['shoulder_left'])*np.array([sg,1,1]) if k_=='deltoid' else None
        sm=(rk==r_)&(Vc[:,0]*sg>-3)
        if not sm.any(): continue
        P_=Vc[sm]; N_=Nc[sm]; C_=np.repeat(cen[None],len(P_),0) if cen is not None else np.stack([np.zeros(len(P_)),np.full(len(P_),-30.0),np.minimum(P_[:,2],1300.0)],1)
        rd=P_-C_; rd/=np.clip(np.linalg.norm(rd,axis=1,keepdims=True),1e-9,None); outer=(N_*rd).sum(1)>0.5; P_=P_[outer]; N_=N_[outer]
        dm=np.where((rk>r_)&(kd_<1.5)&(Vc[:,0]*sg>-3))[0]; dq,jq=cKDTree(P_).query(Vc[dm],distance_upper_bound=16.0); ok=np.isfinite(dq); dm=dm[ok]; jq=jq[ok]
        d_=Vc[dm]-P_[jq]; dep=-(d_*N_[jq]).sum(1); lat_=np.linalg.norm(d_+dep[:,None]*N_[jq],axis=1)
        mv=np.clip(m_-dep,0,None)*(dep>-6.0)*(1-ss(5.0,9.0,lat_)); Vc[dm]-=N_[jq]*mv[:,None]; npush+=int((mv>0.2).sum())
import scipy.sparse as sp_
r_=np.concatenate([Fc[:,0],Fc[:,1],Fc[:,2],Fc[:,1],Fc[:,2],Fc[:,0]]); c_=np.concatenate([Fc[:,1],Fc[:,2],Fc[:,0],Fc[:,0],Fc[:,1],Fc[:,2]])
A_=sp_.csr_matrix((np.ones(len(r_)),(r_,c_)),shape=(len(Vc),len(Vc))); A_.data[:]=1; dg_=np.asarray(A_.sum(1)).ravel(); dg_[dg_==0]=1
D_=Vc-Vc_0; D_=0.5*D_+0.5*(A_@D_)/dg_[:,None]; D_[kd_>=1.5]=0; f0=_fnu(Vc_0,Fc); t_=np.ones(len(Vc)); mvd=np.linalg.norm(D_,axis=1)>0.05; fm_=mvd[Fc].any(1)
for _ in range(6):
    Vc=Vc_0+D_*t_[:,None]; bad=fm_&((f0*_fnu(Vc,Fc)).sum(1)<0.2)&((f0*_fnu(Vc_0,Fc)).sum(1)>0.99)
    if not bad.any(): break
    b_=np.zeros(len(Vc)); b_[Fc[bad].ravel()]=1; t_=np.where(b_>0,t_*0.6,t_)
Vc=Vc_0+D_*t_[:,None]
print('layer order: pushed',npush,'verts under the sheets; folds left',int(bad.sum()))
o_=0
for k in range(len(VV)): VV[k]=Vc[o_:o_+len(VV[k])].copy(); o_+=len(VV[k])
# ---------------- seams between different muscles
Vc=np.vstack(VV); pidc=np.concatenate(PID); kd_=np.concatenate(ATT['kind']); msk=(kd_<2.5)&(~np.array([n.startswith('core_') for n in pnames])[pidc])
Vm=Vc[msk]; pm_=pidc[msk]; tr2=cKDTree(Vm); dd,ii=tr2.query(Vm,k=8,distance_upper_bound=3.6)
Nm=np.vstack(NN)[msk]; nbi=np.clip(ii,0,len(Vm)-1); pn=pm_[nbi]; val=(ii<len(Vm))&(pn!=pm_[:,None])
dv_=Vm[nbi]-Vm[:,None,:]; dn_=dv_/np.clip(np.where(np.isfinite(dd),dd,1.0)[...,None],1e-6,None)
tang=np.abs((dn_*Nm[:,None,:]).sum(2))<0.45; agree=(Nm[nbi]*Nm[:,None,:]).sum(2)>0.35
dd=np.where(val&tang&agree,dd,np.inf)
seam=np.zeros(len(Vc),np.float32); seam[msk]=np.clip(1-dd.min(1)/3.6,0,1)
ATT['seam']=[seam]
Vall=np.vstack(VV)*0.001; Fall=np.vstack(FF); Wall=np.vstack(WW)
# under-shorts map: for every shorts vertex, the muscle part just beneath it (so a working glute can tint the fabric)
_pidA=np.concatenate(PID); _kA=np.concatenate(ATT['kind']); _isc=np.array([n.startswith('core_') or n in ('filler','shorts') for n in pnames])[_pidA]
_mus=np.where((_kA<0.5)&(~_isc))[0]; _shv=np.where(np.abs(_kA-4)<0.5)[0]
_d,_j=cKDTree(Vall[_mus]).query(Vall[_shv],distance_upper_bound=0.035); UPID=-np.ones(len(Vall),np.int32); _ok=np.isfinite(_d); UPID[_shv[_ok]]=_pidA[_mus[_j[_ok]]]
# nothing shows through the shorts: drop the body surface they fully cover (it crumpled at the hips when seated)
_k=np.concatenate(ATT['kind']); _n=np.concatenate(ATT['na']); _z=Vall[:,2]*1000
_cov=(_k<2.5)&(_n>0.5)&(_z>ZL+12)&(_z<ZH-12); Fall=Fall[~_cov[Fall].all(1)]
# everything at waist height follows the pelvis, not the thighs (the waistline crumpled when the hips flexed)
_f=(ss(hz+18,hz+48,_z)*(_n>0.5)*(_k<4.5)).astype(np.float32); _li=[BI[b] for b in BN if b[:4] in ('thig','shin','foot','toeL','toeR')]
_mv=(Wall[:,_li]*_f[:,None]); Wall[:,BI['pelvis']]+=_mv.sum(1); Wall[:,_li]-=_mv
np.savez(OUT+'/model.npz',upid=UPID,v=Vall.astype(np.float32),f=Fall.astype(np.int32),w=Wall,pid=np.concatenate(PID),**{k:np.concatenate(a) for k,a in ATT.items()})
json.dump({'bones':[[n,(BON[n][0]*0.001).tolist(),(BON[n][1]*0.001).tolist(),BON[n][2]] for n in BN],'parts':pnames,'J':{k:(v*0.001).tolist() for k,v in J.items()},'skin_rgb':SKINRGB},open(OUT+'/model.json','w'))
print('total verts',len(Vall),'faces',len(Fall),'parts',len(pnames))
for k in ('hip_left','knee_left','ankle_left','shoulder_left','elbow_left','wrist_left','handend_left','clav_left','root','L4','L1','T9','T5','T1','C2','chin','index0_left','index0e_left','thumb0_left','thumb0e_left'): print(k,np.round(J[k],0))
