import bpy, sys, os, math, json, addon_utils
import numpy as np
from mathutils import Vector, Matrix
addon_utils.enable('cycles')
# usage: ex_an.py anat.blend OUTDIR EXNAME p1,p2,... SAMPLES [OPT json]
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); OUT=sys.argv[2]; EX=sys.argv[3]; PS=[float(x) for x in sys.argv[4].split(',')]
SAMPLES=int(sys.argv[5]) if len(sys.argv)>5 else 24
OPT=json.loads(sys.argv[6]) if len(sys.argv)>6 else {}
S=bpy.context.scene; rig=bpy.data.objects['Rig']; body=bpy.data.objects['Body']
meta=json.load(open(sys.argv[1].rsplit('/',1)[0]+'/model.json'))
J={k:Vector(v) for k,v in meta['J'].items()}
ZH=J['root'].z; Y0=J['root'].y; PB=rig.pose.bones; R=math.radians
# ------------------------------------------------------------------ posing helpers
def upd(): bpy.context.view_layer.update()
def reset():
    for pb in PB: pb.matrix_basis=Matrix.Identity(4)
    upd()
def aim(name,d):
    upd(); pb=PB[name]; M=pb.matrix.copy(); cur=(M.to_3x3()@Vector((0,1,0))).normalized()
    q=cur.rotation_difference(Vector(d).normalized())
    pb.matrix=Matrix.Translation(M.translation)@q.to_matrix().to_4x4()@M.to_3x3().to_4x4(); upd()
def rot(name,ang,axis):
    upd(); pb=PB[name]; M=pb.matrix.copy()
    ax={'X':Vector((1,0,0)),'Y':Vector((0,1,0)),'Z':Vector((0,0,1))}[axis] if isinstance(axis,str) else Vector(axis).normalized()
    pb.matrix=Matrix.Translation(M.translation)@Matrix.Rotation(ang,4,ax)@M.to_3x3().to_4x4(); upd()
def move(name,loc):
    upd(); pb=PB[name]; M=pb.matrix.copy(); M.translation=Vector(loc); pb.matrix=M; upd()
def ik2(Sv,T,l1,l2,pole):
    d=T-Sv; L=min(d.length,l1+l2-1e-4); u=d.normalized(); a=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(l1*l1-a*a,0))
    pole=Vector(pole); pp=(pole-pole.dot(u)*u).normalized(); return Sv+u*a+pp*h
FING=('index','middle','ring','little'); CURL=(1.25,1.45,0.9); KA={}; ERR={}
CURL_RING=tuple(OPT.get('ring',(0.5,0.55,0.45))); GOFF=OPT.get('goff',[-0.010,-0.006]); RING={'on':False}
def grip(s):
    c=Vector((0,0,0))
    for f in FING:
        for k in range(3): c+=PB['%s%d%s'%(f,k,s)].head
        c+=PB['%s2%s'%(f,s)].tail
    c=c/16
    if RING['on']: return bar_axis_point(s)
    return c
WRAP=OPT.get('wrap',[0.0,0.034,0.028])
RB=OPT.get('rbar',0.015)      # grip radius of bars and handles (30 mm, real barbell 28-29 mm)
FT=OPT.get('ft',{'index':[47,72,38],'middle':[51,76,42],'ring':[53,78,42],'little':[55,75,41]})   # power grip on a ~30 mm cylinder (MP, PIP, DIP flexion, deg)
FITC={}
def _fit_bar(s):
    """centre of the cylinder the curled fingers hold, in hand coordinates (along the hand, toward the palm)"""
    ka,u,w=hand_frame(s); m=sum((PB['%s0%s'%(f,s)].head for f in FING),Vector())/4; P=[]
    for f in ('index','middle','ring'):
        for k in range(3):
            b=PB['%s%d%s'%(f,k,s)]
            for t in ((0.5,0.75,1.0) if k==0 else (0.0,0.33,0.66,1.0)): q=b.head.lerp(b.tail,t)-m; P.append((q.dot(u),q.dot(w)))
    P=np.array(P); R=RB+OPT.get('frad',0.009); RP=RB+OPT.get('prad',0.013); best=None
    hb=PB['hand'+s]; L_=(hb.tail-hb.head).length; Q=np.array([((hb.head.lerp(hb.tail,t)-m).dot(u),(hb.head.lerp(hb.tail,t)-m).dot(w)) for t in np.linspace(0.3,1.0,8)])
    if OPT.get('fdbg'): print('FPTS',np.round(P*1000).astype(int).tolist())
    for cx in np.arange(-0.05,0.05,0.001):
        for cy in np.arange(0.0,0.07,0.001):
            d=np.hypot(P[:,0]-cx,P[:,1]-cy); dq=np.hypot(Q[:,0]-cx,Q[:,1]-cy); c=np.sum(np.clip(d-R,0,None)**2)*0.3+20*np.sum(np.clip(R-d,0,None)**2)+20*np.sum(np.clip(RP-dq,0,None)**2)+3*(np.min(dq)-RP)**2
            if best is None or c<best[0]: best=(c,cx,cy)
    return best[1],best[2]
      # bar centre from the knuckle row: along the hand, toward the palm; finger centre-line radius
def hand_frame(s):
    sgn=1 if s=='L' else -1
    ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); u=PB['hand'+s].tail-PB['hand'+s].head; u=(u-u.dot(ka)*ka).normalized()
    w=(Matrix.Rotation(-sgn*math.pi/2,3,ka)@u).normalized()      # toward the palm (the way fingers curl)
    return ka,u,w
def bar_axis_point(s):
    ka,u,w=hand_frame(s); m=sum((PB['%s0%s'%(f,s)].head for f in FING),Vector())/4
    return m+u*WRAP[0]+w*WRAP[1]
_WRAPC={}
def wrap_fingers(s):
    """power grip: anatomical finger flexion, fingers held together; the bar axis is then fitted inside the curl"""
    sgn=1 if s=='L' else -1; ka,u,w=hand_frame(s)
    for f in FING:
        prev=0.0
        for k in range(3):      # target flexion of each joint measured from a straight finger, minus what the rest pose already has
            b=PB['%s%d%s'%(f,k,s)]; d=b.tail-b.head; a=math.atan2(d.dot(w),d.dot(u)); cur=a-prev
            rot('%s%d%s'%(f,k,s),-sgn*(math.radians(FT[f][k])-cur),ka); upd()
            b=PB['%s%d%s'%(f,k,s)]; d=b.tail-b.head; prev=math.atan2(d.dot(w),d.dot(u))
            if OPT.get('fdbg'): print('JOINT',s,f,k,'rest %.0f -> %.0f'%(math.degrees(cur),math.degrees(prev-(a-cur))))
    if 'c' not in FITC: FITC['c']=_fit_bar(s); print('BARFIT',[round(x,4) for x in FITC['c']])
    WRAP[0],WRAP[1]=FITC['c']; WRAP[2]=RB+0.016
def palm_gap(s,c,R,pt=None):
    """smallest distance from the palm surface to a ball (centre c, radius R); <0 = palm inside the ball"""
    pt=OPT.get('bpt',0.016) if pt is None else pt; upd(); ka,u,w=hand_frame(s); hb=PB['hand'+s]; c=Vector(c); best=None
    for t in (0.35,0.55,0.75,0.95):
        q=hb.head.lerp(hb.tail,t)+w*pt; d=(q-c).length-R
        if best is None or d<best[0]: best=(d,(q-c).normalized())
    return best
def cup_ball(s,c,R,ft=None):
    """open hand on a ball: each phalanx flexes about the knuckle axis until it touches the surface (never into it)"""
    sgn=1 if s=='L' else -1; c=Vector(c); ft=OPT.get('bft',0.0085) if ft is None else ft; T=R+ft
    def solve(bn,ax,lo=-0.25,hi=1.65,sg=1.0):
        upd(); b=PB[bn]; h=b.head.copy(); d=b.tail-b.head
        dist=lambda t:(h+Matrix.Rotation(sg*t,3,ax)@d-c).length
        ts=[lo+(hi-lo)*i/80 for i in range(81)]; ds=[dist(t) for t in ts]
        k=next((i for i,v in enumerate(ds) if v<=T),None)
        if k is None: t=ts[min(range(81),key=lambda i:ds[i])]      # never reaches the ball: closest approach
        elif k==0: t=lo
        else:
            a,b_=ts[k-1],ts[k]
            for _ in range(25):
                m=(a+b_)/2
                if dist(m)>T: a=m
                else: b_=m
            t=a
        rot(bn,sg*t,ax)
    for f in FING:
        for k in range(3):
            ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); solve('%s%d%s'%(f,k,s),ka,sg=-sgn)
    for k in (0,1,2):      # thumb: the base (thenar pad, ~16 mm thick) swings out of the ball, the tip bends onto it
        upd(); b=PB['thumb%d%s'%(k,s)]; d=b.tail-b.head; ax=d.cross(c-b.head)
        if ax.length>1e-6:
            if k==0: T0=T; T=R+OPT.get('bthen',0.020)
            solve('thumb%d%s'%(k,s),ax.normalized(),lo=(-0.7 if k==0 else -0.3),hi=1.2)
            if k==0: T=T0
    if OPT.get('bdbg')==2:
        upd(); print('GAPS',s,{f:[round(((PB['%s%d%s'%(f,k,s)].tail-c).length-R)*1000) for k in range(3)] for f in FING+('thumb',)})
    if OPT.get('bdbg'):
        upd(); g=min(((PB['%s%d%s'%(f,k,s)].tail-c).length-R for f in FING+('thumb',) for k in ((0,1,2) if f!='thumb' else (1,2))))
        print('CUP',s,'min finger-tail gap %.1f mm'%(g*1000),'palm %.1f mm'%(palm_gap(s,c,R)[0]*1000))
def cup_shape(s,dist,ft=None,then=None):
    """open hand on any rigid shape: dist(point) = distance from the surface (negative inside); each phalanx flexes about the knuckle axis until it touches"""
    sgn=1 if s=='L' else -1; ft=OPT.get('bft',0.0085) if ft is None else ft
    def solve(bn,ax,T,lo=-0.25,hi=1.65,sg=1.0):
        upd(); b=PB[bn]; h=b.head.copy(); d=b.tail-b.head
        f=lambda t:dist(h+Matrix.Rotation(sg*t,3,ax)@d)
        ts=[lo+(hi-lo)*i/80 for i in range(81)]; ds=[f(t) for t in ts]
        k=next((i for i,v in enumerate(ds) if v<=T),None)
        if k is None: t=ts[min(range(81),key=lambda i:ds[i])]
        elif k==0: t=lo
        else:
            a,b_=ts[k-1],ts[k]
            for _ in range(25):
                m=(a+b_)/2
                if f(m)>T: a=m
                else: b_=m
            t=a
        rot(bn,sg*t,ax)
    for f_ in FING:
        for k in range(3):
            ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); solve('%s%d%s'%(f_,k,s),ka,ft,sg=-sgn)
    for k in (0,1,2):      # thumb: a bone whose tail is inside the shape swings straight out along the surface gradient
        upd(); b=PB['thumb%d%s'%(k,s)]; h=b.head.copy(); tl=b.tail.copy(); T=ft+(0.012 if k==0 else 0.0)
        if dist(tl)>=T: continue
        e_=1e-3; gr=Vector((dist(tl+Vector((e_,0,0)))-dist(tl-Vector((e_,0,0))),dist(tl+Vector((0,e_,0)))-dist(tl-Vector((0,e_,0))),dist(tl+Vector((0,0,e_)))-dist(tl-Vector((0,0,e_)))))
        ax=(tl-h).cross(gr)
        if ax.length<1e-9: continue
        ax.normalize(); d=tl-h; t=0.0
        for _ in range(40):
            t+=0.03
            if dist(h+Matrix.Rotation(t,3,ax)@d)>=T: break
        rot('thumb%d%s'%(k,s),t,ax)
    if then: then()
def close_fingers(s,k=0.7):
    """pull index, ring and little finger toward the middle finger in the palm plane (k = share of the gap closed).
    The rest pose fans the fingers out; in a cupped hold (goblet) they read as a splayed claw instead of a grip."""
    upd(); ka,u,w=hand_frame(s); m=(PB['middle0'+s].tail-PB['middle0'+s].head); m=(m-m.dot(w)*w).normalized()
    for f in ('index','ring','little'):
        b=PB[f+'0'+s]; d=b.tail-b.head; d=(d-d.dot(w)*w).normalized()
        rot(f+'0'+s,k*math.atan2(w.dot(d.cross(m)),d.dot(m)),w)
def palm_dist(s,dist,pt=None):
    pt=OPT.get('bpt',0.016) if pt is None else pt; upd(); ka,u,w=hand_frame(s); hb=PB['hand'+s]
    return min(dist(hb.head.lerp(hb.tail,t)+w*pt) for t in (0.35,0.55,0.75,0.95))
def arm(s,sgn,gp,pole,pdir,curl=None,sq=0.0,grab=True,tw=None,bar=None,via=None,roll=0.0,hinge=None):
    if hinge is None: hinge=OPT.get('hinge',0)
    if curl is None: curl=CURL_RING if grab else CURL
    RING['on']=grab and curl is CURL_RING
    if RING['on']: sq=0.0
    """IK the arm so the closed fist (or the wrist, grab=False) sits at gp; the palm faces pdir."""
    sh=PB['upper'+s].head.copy(); lu=PB['upper'+s].bone.length; lf=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
    gp=Vector(gp); wr=gp-(gp-sh).normalized()*0.07 if grab else gp.copy(); err=Vector((0,0,0))
    names=('fore1','fore2','fore3','hand')+tuple('%s%d'%(f,k) for f in FING+('thumb',) for k in range(3))
    for it in range(8):
        for b in names: PB[b+s].matrix_basis=Matrix.Identity(4)
        e=ik2(sh,wr,lu,lf,pole)
        if via is not None and it==0: aim('upper'+s,via)      # swing through 'via' so a large raise (e.g. overhead flexion) has no arbitrary humeral roll
        aim('upper'+s,e-sh)
        if roll and it==0: rot('upper'+s,sgn*math.radians(roll),e-sh)      # humeral rotation (e.g. external rotation when the arm is overhead)
        if hinge:      # humeral roll so the elbow hinge (anterior side of the upper arm) faces the way the forearm folds
            ud=(e-sh).normalized(); fdv=(wr-e).normalized(); bend=fdv-ud*fdv.dot(ud)
            if bend.length>0.05:
                bl=PB['upper'+s].bone; A_loc=(bl.matrix_local.to_3x3().inverted()@Vector((0,-1,0)))
                upd(); Ac=PB['upper'+s].matrix.to_3x3()@A_loc; Ac=(Ac-ud*Ac.dot(ud)).normalized(); bn=bend.normalized()
                ang_=math.atan2(ud.dot(Ac.cross(bn)),Ac.dot(bn)); k_=min(1.0,max(0.0,(bend.length-0.05)/0.3))
                rot('upper'+s,ang_*k_*hinge,ud)
                if OPT.get('adbg') and it==0: print('HINGE',s,'%.0f'%math.degrees(ang_),'k %.2f'%k_)
        aim('fore1'+s,wr-PB['fore1'+s].head)
        fd=(wr-PB['fore1'+s].head).normalized(); upd(); ka=(PB['index0'+s].head-PB['little0'+s].head).normalized()
        def _twist():
            pn=sgn*fd.cross(ka); pn=(pn-pn.dot(fd)*fd).normalized(); pd=Vector(pdir)
            if bar is not None:      # palm turned so the knuckle line runs along the bar: the bar lies across the palm, not through the fingers
                pb_=fd.cross(Vector(bar)).normalized(); pd=pb_ if pb_.dot(pd)>=0 else -pb_
            pd=(pd-pd.dot(fd)*fd).normalized()
            a=math.atan2(fd.dot(pn.cross(pd)),pn.dot(pd))
            if OPT.get('pronfix',0):      # rest pose is fully supinated: only pronation (sgn*a>0) is anatomical, never a big extra supination
                if sgn*a<-math.radians(OPT.get('supmax',30)): a=sgn*(sgn*a+2*math.pi)
            return a
        if tw is None:
            ang=_twist()
            PM=math.radians(OPT.get('pronmax',172))
            if OPT.get('pronfix',0) and sgn*ang>PM: ang=sgn*PM      # full pronation is the limit; the bar then lies a little diagonally across the palm
        else: ang=sgn*tw
        for b in ('fore1','fore2','fore3'): rot(b+s,ang/3,fd)
        if OPT.get('adbg') and it==0: print('TWIST',s,'%.0f'%math.degrees(ang))
        upd(); ka=(PB['index0'+s].head-PB['little0'+s].head).normalized()
        if not grab: break
        if bar is not None and RING['on']:      # radial/ulnar wrist deviation so the bar lies straight across the palm
            _k,_u,_w=hand_frame(s); bv=Vector(bar).normalized(); bp=bv-bv.dot(_w)*_w
            if bp.length>1e-3:
                bp.normalize(); bp=bp if bp.dot(_k)>=0 else -bp
                dv=math.atan2(_w.dot(_k.cross(bp)),_k.dot(bp)); dv=max(-math.radians(OPT.get('devmax',40)),min(math.radians(OPT.get('devmax',40)),dv))
                rot('hand'+s,dv,_w); upd(); ka=(PB['index0'+s].head-PB['little0'+s].head).normalized()
        if RING['on']: wrap_fingers(s)
        else:
            for f in FING:
                for kk in range(3): rot('%s%d%s'%(f,kk,s),-sgn*curl[kk]*(1+sq*(1.0 if f in ('ring','little') else 0.6)),ka)
        upd(); g_=grip(s); i1=PB['index1'+s]; tm=(i1.head+i1.tail)/2; T=tm+(tm-g_).normalized()*0.013
        if RING['on']:      # thumb tip lies on the index finger's middle phalanx, on the outside
            dT=(tm-g_); dT=dT-dT.dot(ka)*ka; T=g_+dT.normalized()*max(dT.length+OPT.get('tgap',0.017),OPT.get('tmin',0.030))+ka*((tm-g_).dot(ka)+OPT.get('tka',0.0))
        t0=PB['thumb0'+s]; d0=(t0.tail-t0.head).normalized(); aim('thumb0'+s,d0.lerp((T-t0.head).normalized(),OPT.get('t0w',0.5)))
        t1=PB['thumb1'+s]; S1=t1.head.copy()
        pl_=((S1+T)/2-g_) if RING['on'] else (S1-g_); pl_=pl_-pl_.dot(ka)*ka
        if RING['on']:      # the thumb goes round the open side of the bar, the other way from the fingers, toward the index fingertip
            _k,_u,_w=hand_frame(s); TAU=2*math.pi; Lt=t1.bone.length+PB['thumb2'+s].bone.length
            def _an(P): d=P-g_; return math.atan2(d.dot(_w),d.dot(_u))
            i0_=PB['index0'+s]; i2_=PB['index2'+s]; aS=_an(S1); aP=_an((i0_.head+i0_.tail)/2); aF=_an((i2_.head+i2_.tail)/2)
            i1m=PB['index1'+s]; aM=_an((i1m.head+i1m.tail)/2); dr=1 if (aM-aP)%TAU<(aF-aP)%TAU else -1   # fingers run P->M->F; keep going past F
            RT=RB+OPT.get('trad',0.015); kz=((PB['index0'+s].head+PB['middle0'+s].head)/2-g_).dot(ka)+OPT.get('tka',0.0)
            for kk in range(int(OPT.get('tstart',2)),72):
                at=aF+dr*math.radians(5*kk); T=g_+(_u*math.cos(at)+_w*math.sin(at))*RT+ka*kz
                if (T-S1).length<=0.97*Lt: break
            for _z in range(15):      # use the slack: slide the tip diagonally toward the middle finger so the thumb lies snug instead of bulging
                if (T-S1).length>=0.95*Lt: break
                T=T-ka*0.001
            mid=aS+((at-aS)%TAU)/2 if ((aP-aS)%TAU>(at-aS)%TAU) else aS-((aS-at)%TAU)/2
            pl_=_u*math.cos(mid)+_w*math.sin(mid)
            if OPT.get('tdbg'): print('KAZ',s,'S1 %.3f T %.3f mid %.3f idx %.3f'%((S1-g_).dot(ka),(T-g_).dot(ka),(PB['middle0'+s].head-g_).dot(ka),(PB['index0'+s].head-g_).dot(ka)))
            if OPT.get('tdbg'): print('THUMB',s,'reach %.3f/%.3f'%((T-S1).length,Lt),'angles S,P,F,T,mid',[round(math.degrees(x)) for x in (aS,aP,aF,at,mid)])
        e=ik2(S1,T,t1.bone.length,PB['thumb2'+s].bone.length,pl_); aim('thumb1'+s,e-S1); aim('thumb2'+s,T-PB['thumb2'+s].head)
        upd(); err=gp-grip(s)
        if err.length<0.001: break
        wr=wr+err
    KA[s]=ka; ERR[s]=err.length; upd()
    if OPT.get('kadbg') and bar is not None and grab:      # knuckle line vs the bar: the grip error only checks position; a hand turned across the bar has the bar through the palm
        k_=(PB['index0'+s].head-PB['little0'+s].head).normalized(); b_=Vector(bar).normalized(); print('KABAR',s,'%.0f'%math.degrees(math.acos(min(1.0,abs(k_.dot(b_))))))
    return grip(s) if grab else PB['hand'+s].head.copy()
FOOT_FLAT=(0,-0.93,-0.36)
HG={}
def leg(s,sgn,ank,pole=(0,0,1),foot=FOOT_FLAT,hinge=False):
    hipp=PB['thigh'+s].head.copy(); ank=Vector(ank)
    k=ik2(hipp,ank,PB['thigh'+s].bone.length,PB['shin'+s].bone.length,pole); aim('thigh'+s,k-hipp)
    if hinge or OPT.get('leghinge',1):      # roll the thigh about its own axis so the knee bends about its anatomical hinge: kneecap over the toes, no sideways-twisted knee
        upd(); M=PB['thigh'+s].matrix.to_3x3(); ax=(M@Vector((0,1,0))).normalized(); lx=(M@Vector((1,0,0))).normalized()
        hm_=math.radians(OPT.get('hingemax',30)); td=Vector((Vector(foot).x,Vector(foot).y,0.0)); vt=k-hipp; vs=ank-k
        if OPT.get('hingeref')=='legacy':      # old rule, kept only to reproduce old videos: the sign test picks the reversed knee when the roll needed exceeds 90 deg
            n=vt.cross(vs)
            if n.length>1e-5:
                n=(n-n.dot(ax)*ax).normalized(); n=n if n.dot(lx)>=0 else -n
                a_=math.atan2(ax.dot(lx.cross(n)),lx.dot(n)); rot('thigh'+s,max(-hm_,min(hm_,a_)),ax); HG[s]=(math.degrees(a_),math.degrees(max(-hm_,min(hm_,a_))))
        else:
            # hinge axis with a FIXED orientation: the knee lies in front of the hip-ankle line, so (hip->knee) x (knee->ankle) is the
            # anatomical hinge (+X at rest = the thigh's local x). The old sign test (n.lx >= 0) flipped between the knee and its mirror
            # image whenever the roll passed 90 deg: in the sumo the thigh snapped ~120 deg mid-lift with the quads facing backward
            # ("muscles jump and vanish"). With an almost straight knee (< 3 deg) the plane is noise, so keep the old choice there
            # (it is what every other video was rendered with; tools/hgcheck.sh found no other exercise past 90 deg).
            n=vt.cross(vs); ka_=math.degrees(vt.angle(vs)) if vt.length>1e-6 and vs.length>1e-6 else 0.0
            if n.length>1e-7:
                n=n-n.dot(ax)*ax
                if n.length>1e-7:
                    n.normalize()
                    if ka_<3.0 and n.dot(lx)<0: n=-n
                    a_=math.atan2(ax.dot(lx.cross(n)),lx.dot(n)); rot('thigh'+s,max(-hm_,min(hm_,a_)),ax); HG[s]=(math.degrees(a_),math.degrees(max(-hm_,min(hm_,a_))))
    aim('shin'+s,ank-PB['shin'+s].head); aim('foot'+s,foot)
def knee_over_toes(s,sgn,ank,toe_deg,pz=0.05):
    """knee pole that puts the knee over the toes (top view: knee straight out from the ankle along the foot) at every depth.
    A fixed pole let the sumo knees cave in on the way up (-20 deg) and pushed them past the feet at the bottom."""
    hipp=PB['thigh'+s].head.copy(); ank=Vector(ank); l1=PB['thigh'+s].bone.length; l2=PB['shin'+s].bone.length; toe=math.radians(toe_deg)
    def f(a):
        k=ik2(hipp,ank,l1,l2,(sgn*math.sin(a),-math.cos(a),pz)); return math.atan2(sgn*(k.x-ank.x),ank.y-k.y)-toe
    lo,hi=math.radians(5),math.radians(88)
    if f(lo)>0: hi=lo
    elif f(hi)<0: lo=hi
    for _ in range(30):
        m=(lo+hi)/2
        if f(m)<0: lo=m
        else: hi=m
    a=(lo+hi)/2; pk=Vector((sgn*math.sin(a),-math.cos(a),pz))
    # near full extension "knee over the toes, seen from above" is ill-posed (the knee sits on the hip-ankle line) and the search
    # ran into its limit: the bend plane turned sideways and the kneecaps faced out 90 deg at lockout. There the pole is the toe
    # direction square to the hip-ankle line, so the kneecap points at the toes; blend between 45 and 65 deg of knee flexion.
    u=(ank-hipp).normalized(); L=min((ank-hipp).length,l1+l2-1e-4); th=math.degrees(math.acos(max(-1,min(1,(L*L-l1*l1-l2*l2)/(2*l1*l2)))))
    td=Vector((sgn*math.sin(toe),-math.cos(toe),0.0)); pt=td-td.dot(u)*u; pk=pk-pk.dot(u)*u
    if pt.length<1e-6: return tuple(pk)
    pt.normalize(); pk.normalize(); w=max(0.0,min(1.0,(th-45.0)/20.0)); w=w*w*(3-2*w)      # the search has no solution below ~45 deg
    return tuple((pk*w+pt*(1-w)).normalized())
def spine(deg,w=(0.45,0.18,0.18,0.19)):
    for b,k in zip(('pelvis','spine1','spine2','spine3'),w): rot(b,R(deg*k),'X')
_ARM=('biceps brachii','triceps brachii','brachialis','brachioradialis','anconeus','deltoid','coracobrachialis','flexor','extensor','pronator','supinator','palmaris')
ONESIDE={e:_ARM+('pectoralis',) for e in ('one_arm_db_tri_ext','banded_overhead_triceps','standing_low_pulley_one_arm_tri_ext','one_arm_db_bench','one_arm_db_preacher','one_arm_flat_fly')}; ONESIDE.update({'one_arm_kettlebell_'+e:_ARM for e in ('jerk','snatch','split_snatch','clean_and_jerk','split_jerk')})
def activate(prim,sec,through=None,tdist=0.028,tlev=0.95):
    pid=np.zeros(len(body.data.vertices),np.int32); body.data.attributes['pid'].data.foreach_get('value',pid)
    def hit(n,keys): return any(all(t in n for t in k.split('&')) for k in keys)
    lv=np.zeros(len(meta['parts']),np.float32)
    for i,n in enumerate(meta['parts']):
        if n.startswith('core_') or n in ('filler','shorts'): continue
        if EX in ONESIDE and 'right' in n and any(k in n for k in ONESIDE[EX]): continue      # the resting right arm does not light up
        if hit(n,prim): lv[i]=1.0
        elif hit(n,sec): lv[i]=0.5
    av=lv[pid]
    try:      # shorts take the glow of the muscle right under them
        up=np.load(sys.argv[1].rsplit('/',1)[0]+'/model.npz')['upid']
        if len(up)==len(av): m_=up>=0; av[m_]=np.maximum(av[m_],lv[up[m_]]*0.85)
    except Exception as e_: print('upid',e_)
    if through:
        from scipy.spatial import cKDTree
        n_=len(pid); co=np.empty(n_*3); body.data.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        kd=np.zeros(n_,np.float32); body.data.attributes['kind'].data.foreach_get('value',kd)
        deep=np.array([hit(n,through) for n in meta['parts']])[pid]; core=np.array([n.startswith('core_') or n in ('filler','shorts') for n in meta['parts']])[pid]
        cand=np.where((~deep)&(~core)&(kd<1.5)&(av<0.99))[0]; d,j=cKDTree(co[deep]).query(co[cand],distance_upper_bound=tdist)
        ok=np.isfinite(d); cand=cand[ok]; d=d[ok]; q=co[deep][j[ok]]; behind=co[cand][:,1]>q[:,1]-0.002      # the covering layer lies behind (toward the back)
        t=np.clip((tdist-d)/(tdist*0.45),0,1)*np.clip((1.33-co[cand][:,2])/0.07,0,1); av[cand]=np.maximum(av[cand],np.where(behind,tlev*t*t*(3-2*t),0)).astype(np.float32)
    body.data.attributes['act'].data.foreach_set('value',av)
# ------------------------------------------------------------------ scene helpers
def mat(name,col,rough=0.5,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
STEEL=mat('steel',(0.62,0.63,0.65),0.35,0.85); PAD=mat('pad',(0.02,0.02,0.022),0.55); PLATE=mat('plate',(0.045,0.045,0.05),0.4,0.6)
FLOOR=mat('floor',(0.80,0.80,0.80),0.6); CAB=mat('cable',(0.02,0.02,0.02),0.5); REDM=mat('pin',(0.8,0.1,0.05),0.4)
BOLT=mat('bolt',(0.18,0.18,0.19),0.3,0.9); RUB=mat('rub',(0.03,0.03,0.03),0.8); GREY=mat('fpm',(0.42,0.43,0.45),0.5,0.3); MATM=mat('mat',(0.10,0.16,0.20),0.8)
def box(name,c,size,m,rot_=None,bev=0.008):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.name=name; o.scale=size
    if rot_: o.rotation_euler=rot_
    o.data.materials.append(m); bv=o.modifiers.new('b','BEVEL'); bv.width=bev; bv.segments=2; return o
def cyl(name,a,b,r,m):
    a=Vector(a); b=Vector(b); d=b-a
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=max(d.length,1e-4),location=(a+b)/2,vertices=24); o=bpy.context.object; o.name=name
    o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(m); o['len0']=max(d.length,1e-4)
    for pl in o.data.polygons: pl.use_smooth=True
    return o
def setcyl(o,a,b):
    a=Vector(a); b=Vector(b); d=b-a; o.location=(a+b)/2; o.scale=(1,1,max(d.length,1e-4)/o['len0']); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
def beam(name,a,b,w,m):
    """square tube between two points"""
    a=Vector(a); b=Vector(b); d=b-a; o=box(name,(a+b)/2,(w,w,d.length),m); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o['len0']=d.length; return o
_ROLL0={}
def setbeam(o,a,b,up=None):
    """up: a direction the tube's local x keeps (e.g. a lever's rotation axis). Without it to_track_quat rolls the tube
    about its own axis whenever it passes near vertical (user: the chest-press levers twisted)"""
    a=Vector(a); b=Vector(b); d=b-a; o.location=(a+b)/2; o.scale=(o.scale[0],o.scale[1],d.length)
    if up is None:
        o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
        if OPT.get('rolldbg'):
            x=o.rotation_euler.to_matrix().col[0]; r0=_ROLL0.setdefault(o.name,(d.normalized(),x.copy())); xr=r0[0].rotation_difference(d.normalized())@r0[1]
            print('ROLL0',o.name,round(math.degrees(xr.angle(x)),1))
        return
    z=d.normalized(); u=Vector(up); x=(u-z*z.dot(u)).normalized(); y=z.cross(x); o.rotation_euler=Matrix((x,y,z)).transposed().to_euler()
    if OPT.get('rolldbg'): q=d.to_track_quat('Z','Y').to_matrix().col[0]; print('ROLL',o.name,round(math.degrees(q.angle(x)),1))
def bolt(p,ax=(1,0,0),r=0.013):
    p=Vector(p); a=Vector(ax).normalized()*0.008; cyl('bolt',p-a,p+a,r,BOLT)
def pulley(c,r=0.055):
    c=Vector(c); cyl('pul',c+Vector((-0.02,0,0)),c+Vector((0.02,0,0)),r,STEEL); cyl('hub',c+Vector((-0.032,0,0)),c+Vector((0.032,0,0)),0.014,BOLT)
class Stack:
    """weight-stack tower at (x0,ty); set(lift) raises the selected plates"""
    def __init__(s,ty,F,H=1.95,x0=0.0,NPL=12,MOV=5):
        s.F=F; s.ty=ty; s.x0=x0; s.NPL=NPL; s.MOV=MOV; s.PH=0.042; s.H=H
        for sx in(1,-1):
            cyl('up',(x0+sx*0.22,ty,F),(x0+sx*0.22,ty,F+H),0.028,STEEL); cyl('rod',(x0+sx*0.09,ty,F+0.1),(x0+sx*0.09,ty,F+H-0.05),0.01,STEEL)
            bolt((x0+sx*0.25,ty,F+H),(1,0,0)); bolt((x0+sx*0.25,ty,F+0.05),(1,0,0))
        box('top',(x0,ty,F+H),(0.54,0.12,0.07),STEEL); box('base',(x0,ty,F+0.05),(0.54,0.2,0.1),STEEL)
        s.plates=[box('pl',(x0,ty,F+0.12+s.PH*i+s.PH/2),(0.3,0.13,s.PH-0.006),PLATE) for i in range(NPL)]
        z=F+0.12+s.PH*(NPL-MOV)+s.PH/2; s.pin=cyl('pin',(x0+0.15,ty,z),(x0+0.21,ty,z),0.012,REDM)
        s.pz=F+H-0.11; pulley((x0,ty,s.pz)); s.c=cyl('c3',(0,0,0),(0,0,1),0.005,CAB); s.set(0)
    def set(s,lift):
        for k,o in enumerate(s.plates):
            if k>=s.NPL-s.MOV: o.location.z=s.F+0.12+s.PH*k+s.PH/2+lift
        s.pin.location.z=s.F+0.12+s.PH*(s.NPL-s.MOV)+s.PH/2+lift
        setcyl(s.c,(s.x0,s.ty,s.pz-0.055),(s.x0,s.ty,s.F+0.12+s.PH*s.NPL+lift))
def cable(a,b,r=0.005): return cyl('cab',a,b,r,CAB)
def look(o,frm,to): o.location=frm; o.rotation_euler=(Vector(to)-Vector(frm)).to_track_quat('-Z','Y').to_euler()
def light(frm,to,e,size):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=size; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); look(o,frm,to)
def stage(F,cam_from,cam_to,lens,tgt=None,flip=1):
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,F)); bpy.context.object.data.materials.append(FLOOR); bpy.context.object.is_shadow_catcher=True; S.render.film_transparent=True
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=OPT.get('world',0.34)
    tgt=Vector(tgt if tgt else cam_to); cf=Vector(cam_from); d=(cf-tgt); d.z=0; d.normalize(); sd=Vector((-d.y,d.x,0))
    light(tgt+d*2.6+sd*1.6+Vector((0,0,2.2)),tgt,OPT.get('key',105),0.9); light(tgt-d*2.2-sd*2.4+Vector((0,0,1.8)),tgt,15,3)
    light(tgt+d*0.8+Vector((0,0,2.8)),tgt,55,1.2); light(tgt-d*2.0+sd*2.6+Vector((0,0,1.2)),tgt+Vector((0,0,0.2)),OPT.get('rim',110),0.9)
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.lens=OPT.get('lens',lens); look(co,cam_from,cam_to)
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SAMPLES; S.cycles.use_denoising=True; S.cycles.transparent_max_bounces=64; S.cycles.max_bounces=4
    S.render.resolution_x=640; S.render.resolution_y=420; S.view_settings.view_transform='Standard'
EXS={}
def ex(f): EXS[f.__name__]=f; return f
# ================================================================== exercises
@ex
def lat_pulldown():
    F=ZH-0.445; ty=Y0-1.05; H=2.25
    activate(('latissimus dorsi','teres major','rhomboid','ascending part of&trapezius','transverse part of&trapezius'),
             ('biceps brachii','brachialis','brachioradialis','spinal part of&deltoid','infraspinatus','teres minor'))
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('piping',(0,Y0+0.03,F+0.31),(0.368,0.408,0.012),mat('pip',(0.09,0.09,0.10),0.5))
    box('rail',(0,Y0-0.50,F+0.04),(0.08,1.30,0.06),STEEL)
    for y in (0.20,-1.05): box('foot',(0,Y0+y,F+0.025),(0.62,0.07,0.05),STEEL); [box('cap',(sx*0.31,Y0+y,F+0.025),(0.045,0.08,0.056),RUB) for sx in (1,-1)]
    for sx in (1,-1): cyl('roll',(sx*0.05,Y0-0.27,ZH+0.115),(sx*0.26,Y0-0.27,ZH+0.115),0.055,PAD)
    cyl('rollbar',(-0.26,Y0-0.27,ZH+0.115),(0.26,Y0-0.27,ZH+0.115),0.014,STEEL); box('rollpost',(0,Y0-0.27,(F+0.07+ZH+0.115)/2),(0.05,0.05,ZH+0.115-F-0.07),STEEL)
    st=Stack(ty,F,H); py=Y0-0.06; pz=F+H-0.11
    beam('arm',(0,ty,F+H),(0,py+0.10,F+H),0.07,STEEL); pulley((0,py,pz)); cable((0,py+0.055,pz+0.055),(0,ty,pz+0.055))
    bar=cyl('bar',(-0.62,0,0),(0.62,0,0),RB,STEEL); gL=cyl('gl',(0,0,0),(0.14,0,0),RB,PAD); gR=cyl('gr',(0,0,0),(0.14,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    Z0=ZH+1.02; Z1=ZH+0.44; HX=OPT.get('lp_hx',0.37)
    def pose(p):
        reset(); spine(-(5+9*p)); rot('chest',R(-5*p),'X'); rot('neck',R(4+3*p),'X'); rot('head',R(-10*(1-p)+4),'X')
        bz=Z0+(Z1-Z0)*p; by=Y0-0.02-0.20*p-0.05*math.sin(math.pi*p); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(14-22*p)),'Y'); rot('clav'+s,R(sgn*(4*p)),'Z')
            leg(s,sgn,(sgn*0.12,Y0-0.40,F+0.065),(0,0,1))
            g[s]=arm(s,sgn,(sgn*HX,by,bz),(sgn*OPT.get('lp_px',1.0),0.35+0.25*p,-0.25-0.45*p),(0,-1,0),sq=0.05*p,bar=(1,0,0))
        return dict(g=g,b=(g['L']+g['R'])/2)
    z_top=[None]
    def update(st_,p):
        b=st_['b']; gl,gr=st_['g']['L'],st_['g']['R']; ax=(gl-gr).normalized()
        setcyl(bar,b-ax*0.62,b+ax*0.62); setcyl(gL,gl-ax*0.07,gl+ax*0.07); setcyl(gR,gr-ax*0.07,gr+ax*0.07); setcyl(c1,b,(0,py,pz-0.0))
        if z_top[0] is None: z_top[0]=b.z
        st.set(max(0.0,z_top[0]-b.z))
    return dict(F=F,pose=pose,update=update,cam=((2.45,Y0+2.55,F+1.75),(0.0,Y0-0.30,F+1.02),49),p0=0.0)

def tf(b): return PB[b].matrix@PB[b].bone.matrix_local.inverted()
def seat_back(F,recl=0.0):
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('back',(0,Y0+0.175,ZH+0.34),(0.30,0.07,0.66),PAD); box('backpost',(0,Y0+0.24,(F+ZH+0.6)/2),(0.06,0.06,ZH+0.6-F),STEEL)
    box('rail',(0,Y0+0.30,F+0.04),(0.08,1.30,0.06),STEEL)
    for y in (-0.30,0.92): box('foot',(0,Y0+y,F+0.025),(0.70,0.07,0.05),STEEL); [box('cap',(sx*0.35,Y0+y,F+0.025),(0.045,0.08,0.056),RUB) for sx in (1,-1)]
def sit(F):
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,Y0-0.40,F+0.065),(0,0,1))
def _lever_piv(oa,ob,Pd,k):
    """pivot for a rigid lever whose end runs from oa to ob: Pd with its coordinate k (1=y, 2=z) moved onto the bisector plane of the chord,
    so both ends sit at one radius (a lever drawn to a fixed pivot from a straight-line handle path stretches)"""
    m=(oa+ob)/2; u=(ob-oa).normalized(); P=Pd.copy(); r=sum((P[j]-m[j])*u[j] for j in range(3) if j!=k); P[k]=m[k]-r/u[k]; return P

def _lever_at(P,oa,ob,e):
    va=oa-P; vb=ob-P; ax=va.cross(vb)
    return P+Matrix.Rotation(va.angle(vb)*e,3,ax.normalized())@va

@ex
def chest_press():
    F=ZH-0.445; seat_back(F); st=Stack(Y0+0.92,F,1.85)
    activate(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','serratus anterior'))
    ends={sgn:(Vector((sgn*(0.31+0.115),Y0-0.13,ZH+0.40)),Vector((sgn*(0.23+0.115),Y0-0.49,ZH+0.43))) for sgn in (1,-1)}      # link ends at p=0 and p=1
    piv={s:_lever_piv(*ends[sgn],Vector((sgn*0.43,Y0+0.24,ZH+OPT.get('cp_pz',1.30))),1) for sgn,s in ((1,'L'),(-1,'R'))}      # rigid levers hanging from pivots overhead (review: the levers stretched)
    PL=piv['L']; box('yoke',(0,PL.y,PL.z),(0.94,0.06,0.06),STEEL); beam('yarm',(0,PL.y,PL.z),(0,Y0+0.30,PL.z),0.06,STEEL); box('ypost',(0,Y0+0.30,(ZH+0.60+PL.z)/2),(0.06,0.06,PL.z-ZH-0.60),STEEL)
    lax={s:(ends[sgn][0]-piv[s]).cross(ends[sgn][1]-piv[s]).normalized() for sgn,s in ((1,'L'),(-1,'R'))}      # each lever's rotation axis keeps the tube's roll fixed
    hd={s:cyl('h'+s,(0,0,0),(0.15,0,0),RB,PAD) for s in 'LR'}; lv={s:beam('lv'+s,(0,0,0),(0,0,1),0.045,STEEL) for s in 'LR'}; lk={s:cyl('k'+s,(0,0,0),(0.1,0,0),0.014,STEEL) for s in 'LR'}
    def pose(p):
        reset(); spine(-4); rot('chest',R(-3),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*(8-16*p)),'Z'); o=_lever_at(piv[s],*ends[sgn],p)
            g[s]=arm(s,sgn,o-Vector((sgn*0.115,0,0)),(sgn*1.0,0.45,-0.25),(0,0,-1),sq=0.05*p)
        sit(F); return dict(g=g)
    y0=[None]
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            g=st_['g'][s]; ax=Vector((1,0,0)); setcyl(hd[s],g-ax*0.075,g+ax*0.075); o=g+Vector((sgn*0.115,0,0)); setcyl(lk[s],g+ax*sgn*0.07,o); setbeam(lv[s],piv[s],o,lax[s])
        y=st_['g']['L'].y
        if y0[0] is None: y0[0]=y
        st.set(max(0.0,(y0[0]-y)*0.8))
    return dict(F=F,pose=pose,update=update,cam=((OPT.get('cp_cx',-1.25),Y0-OPT.get('cp_cy',3.35),F+OPT.get('cp_cz',1.30)),(0.0,Y0-0.05,F+0.88),OPT.get('cp_lens',60)))
@ex
def shoulder_press():
    F=ZH-0.445; seat_back(F); st=Stack(Y0+0.92,F,2.0)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior','spinal part of&deltoid'))
    ends={sgn:(Vector((sgn*(0.31+0.115),Y0-0.07,ZH+0.55)),Vector((sgn*(0.24+0.115),Y0-0.05,ZH+1.01))) for sgn in (1,-1)}
    piv={s:_lever_piv(*ends[sgn],Vector((sgn*0.40,Y0+0.36,ZH+0.72)),2) for sgn,s in ((1,'L'),(-1,'R'))}      # rigid levers, pivot height on the chord bisector (review: the levers stretched)
    PL=piv['L']; box('yoke',(0,PL.y,PL.z),(0.88,0.06,0.06),STEEL); box('ypost',(0,Y0+0.30,PL.z-0.06),(0.06,0.14,0.06),STEEL)
    lax={s:(ends[sgn][0]-piv[s]).cross(ends[sgn][1]-piv[s]).normalized() for sgn,s in ((1,'L'),(-1,'R'))}      # each lever's rotation axis keeps the tube's roll fixed
    hd={s:cyl('h'+s,(0,0,0),(0.15,0,0),RB,PAD) for s in 'LR'}; lv={s:beam('lv'+s,(0,0,0),(0,0,1),0.045,STEEL) for s in 'LR'}; lk={s:cyl('k'+s,(0,0,0),(0.1,0,0),0.014,STEEL) for s in 'LR'}
    def pose(p):
        reset(); spine(-3); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(2+16*p)),'Y'); o=_lever_at(piv[s],*ends[sgn],p)
            g[s]=arm(s,sgn,o-Vector((sgn*0.115,0,0)),(sgn*1.0,0.15,-0.9+0.5*p),(0,-1,0),sq=0.05*p)
        rot('head',R(3),'X'); sit(F); return dict(g=g)
    z0=[None]
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            g=st_['g'][s]; ax=Vector((1,0,0)); setcyl(hd[s],g-ax*0.075,g+ax*0.075); o=g+Vector((sgn*0.115,0,0)); setcyl(lk[s],g+ax*sgn*0.07,o); setbeam(lv[s],piv[s],o,lax[s])
        z=st_['g']['L'].z
        if z0[0] is None: z0[0]=z
        st.set(max(0.0,(z-z0[0])*0.8))
    return dict(F=F,pose=pose,update=update,cam=((-2.5,Y0-2.9,F+1.75),(0.0,Y0+0.08,F+1.03),56))
@ex
def leg_press():
    F=ZH-0.40; c,sn=math.cos(R(20)),math.sin(R(20)); A=Vector((0,-c,sn)); U=Vector((0,sn,c))
    activate(('rectus femoris','vastus','gluteus maximus'),('biceps femoris','semitendinosus','semimembranosus','gastrocnemius','soleus','adductor magnus'))
    rt=Vector((0,Y0,ZH)); T=Vector((0,0.5,0.866)); N=Vector((0,0.866,-0.5))
    box('back',rt+T*0.36+N*0.17,(0.34,0.07,0.74),PAD,(R(-30),0,0)); box('seat',rt+Vector((0,-0.13,-0.135)),(0.36,0.42,0.07),PAD,(R(8),0,0))
    box('frame',(0,Y0-0.45,F+0.05),(0.60,1.9,0.08),STEEL); box('sp',rt+Vector((0,0.05,-0.26)),(0.08,0.30,0.18),STEEL)
    for sx in (1,-1):
        beam('rl',Vector((sx*0.30,Y0-0.30,F+0.10)),Vector((sx*0.30,Y0-0.30,F+0.10))+A*1.25,0.05,STEEL); cyl('hh',(sx*0.29,Y0-0.17,ZH-OPT.get('lp2_hz',0.045)),(sx*0.29,Y0+0.07,ZH-OPT.get('lp2_hz',0.045)),RB,PAD); box('hhp',(sx*0.29,Y0+0.075,(F+0.09+ZH-OPT.get('lp2_hz',0.045))/2),(0.03,0.03,ZH-OPT.get('lp2_hz',0.045)-F-0.09),STEEL)      # side handles run forward, post at the back end
    st=Stack(Y0-1.75,F,1.6); plate=box('plate',(0,0,0),(0.52,0.03,0.42),GREY,(R(-20),0,0)); car=box('car',(0,0,0),(0.66,0.10,0.10),STEEL,(R(-20),0,0))
    def pose(p):
        reset(); spine(-30,(0.7,0.1,0.1,0.1)); rot('neck',R(12),'X'); rot('head',R(10),'X'); d=0.43+0.29*p; g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hp=PB['thigh'+s].head.copy(); leg(s,sgn,hp+A*d+Vector((sgn*0.03,0,-0.02)),(sgn*0.25,0,1),tuple(U))
            arm(s,sgn,(sgn*OPT.get('lp2_hx',0.29),Y0-0.06,ZH-OPT.get('lp2_hz',0.045)),(0,1,0.3),(-sgn,0,0),bar=(0,1,0))
        return dict(d=d,a=(PB['shinL'].tail+PB['shinR'].tail)/2)
    d0=[None]
    def update(st_,p):
        a=st_['a']; plate.location=a+A*0.085+U*0.07; car.location=a+A*0.15-U*0.20
        if d0[0] is None: d0[0]=st_['d']
        st.set((st_['d']-d0[0])*0.9)
    return dict(F=F,pose=pose,update=update,cam=((3.5,Y0-1.05,F+1.35),(0.0,Y0-0.42,F+0.52),66))
@ex
def face_pull():
    F=-0.005; ty=Y0-1.40; st=Stack(ty,F,2.15); pp=Vector((0,ty+0.09,1.72)); box('car',(0,ty,1.72),(0.12,0.10,0.14),STEEL); pulley(pp)
    activate(('spinal part of&deltoid','transverse part of&trapezius','rhomboid','infraspinatus','teres minor'),('ascending part of&trapezius','descending part of&trapezius','biceps brachii','brachialis','acromial part of&deltoid'))
    rope={s:cyl('rp'+s,(0,0,0),(0,0,0.2),0.011,mat('rope',(0.05,0.05,0.05),0.9)) for s in 'LR'}; c1=cable((0,0,0),(0,0,1))
    def pose(p):
        reset(); spine(-5); rot('chest',R(-3*p),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*(-7+19*p)),'Z'); rot('clav'+s,R(-sgn*4),'Y')
            leg(s,sgn,(sgn*0.14,Y0+(0.10 if s=='R' else -0.12),0.062),(0,-1,0.2))
            g[s]=arm(s,sgn,(sgn*(0.07+0.15*p),Y0-0.50+0.40*p,1.50+0.04*p),(sgn*1.0,0.2,0.15+0.25*p),(0,0,-1),sq=0.05*p)
        return dict(g=g)
    L0=[None]
    def update(st_,p):
        gl,gr=st_['g']['L'],st_['g']['R']; m=(gl+gr)/2; j=m+(pp-m).normalized()*0.16
        setcyl(rope['L'],gl,j); setcyl(rope['R'],gr,j); setcyl(c1,j,pp); L=(pp-j).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=F,pose=pose,update=update,cam=((2.35,Y0+2.75,1.95),(0.0,Y0-0.40,1.02),42))
@ex
def biceps_curl():
    F=-0.005; ty=Y0-1.05; st=Stack(ty,F,1.9); pp=Vector((0,ty+0.16,0.13)); pulley(pp); box('lowarm',(0,ty+0.08,0.06),(0.06,0.26,0.05),STEEL)
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres','clavicular part of&deltoid'))
    bar=cyl('bar',(-0.27,0,0),(0.27,0,0),RB,STEEL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        reset(); spine(4); th=math.pi*0.93*p; g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.14,Y0-0.02,0.062),(0,-1,0.2))
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.022,-0.025,-PB['upper'+s].bone.length)); th=R(24+114*p)   # elbows stay pinned to the sides
            g[s]=arm(s,sgn,E_+Vector((0,-math.sin(th),-math.cos(th)))*0.30,(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),sq=0.05*p,bar=(1,0,0))
        return dict(g=g)
    L0=[None]
    def update(st_,p):
        gl,gr=st_['g']['L'],st_['g']['R']; m=(gl+gr)/2; ax=(gl-gr).normalized(); setcyl(bar,m-ax*0.27,m+ax*0.27); setcyl(c1,m,pp); L=(pp-m).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=F,pose=pose,update=update,cam=((-3.3,Y0-1.75,1.6),(0.0,Y0-0.38,0.98),47))
@ex
def triceps_pushdown():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    F=-0.005; ty=Y0-0.95; st=Stack(ty,F,2.25); pp=Vector((0,Y0-0.50,2.02)); pulley(pp); beam('arm',(0,ty,2.14),(0,pp.y+0.1,2.14),0.07,STEEL); cable((0,pp.y+0.055,2.075),(0,ty,2.085+0.055-0.055))
    activate(('triceps brachii','anconeus'),('extensor carpi ulnaris','spinal part of&deltoid'))
    bar=cyl('bar',(-0.24,0,0),(0.24,0,0),RB,STEEL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        reset(); spine(16); rot('neck',R(-9),'X'); a=R(45+135*p); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.14,Y0+0.03,0.062),(0,-1,0.2))
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,0.0,-PB['upper'+s].bone.length)); th=R(108-96*p)   # elbows stay pinned to the sides
            g[s]=arm(s,sgn,E_+Vector((-sgn*0.045,-math.sin(th)*0.297,-math.cos(th)*0.297)),(sgn*0.1,1,-0.5),(0,math.cos(th),-math.sin(th)),sq=0.05*p,bar=(1,0,0))
        return dict(g=g)
    L0=[None]
    def update(st_,p):
        gl,gr=st_['g']['L'],st_['g']['R']; m=(gl+gr)/2; ax=(gl-gr).normalized(); setcyl(bar,m-ax*0.24,m+ax*0.24); setcyl(c1,m,pp); L=(pp-m).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=F,pose=pose,update=update,cam=((2.9,Y0+1.9,1.65),(0.0,Y0-0.30,1.02),42))
@ex
def back_extension():
    F=ZH-0.86; D=Vector((0,0.7071,-0.7071)); FN=Vector((0,-0.7071,-0.7071)); rt=Vector((0,Y0,ZH))
    activate(('longissimus','iliocostalis','spinalis','multifidus','gluteus maximus'),('biceps femoris','semitendinosus','semimembranosus','quadratus lumborum'),through=('longissimus thoracis','iliocostalis lumborum','iliocostalis thoracis','spinalis thoracis','multifidus lumborum'))
    box('pad',rt+D*0.15+FN*0.212,(0.46,0.09,0.30),PAD,(R(45),0,0)); beam('padpost',rt+D*0.15+FN*0.247,Vector((0,Y0-0.26,F+0.05)),0.06,STEEL)
    ak=rt+D*0.70; cyl('roll',ak-FN*0.085+Vector((-0.26,0,0)),ak-FN*0.085+Vector((0.26,0,0)),0.05,PAD); box('fplate',ak+D*0.085+FN*0.07,(0.44,0.03,0.30),GREY,(R(-45),0,0))
    beam('main',Vector((0,Y0-0.26,F+0.05)),ak+D*0.12+FN*0.02,0.06,STEEL); beam('rollpost',ak-FN*0.085,ak+D*0.12+FN*0.02,0.045,STEEL)
    box('base1',(0,Y0-0.30,F+0.03),(0.60,0.07,0.05),STEEL); box('base2',(0,Y0+0.72,F+0.03),(0.60,0.07,0.05),STEEL); box('base3',(0,Y0+0.21,F+0.03),(0.07,1.05,0.05),STEEL)
    WF=OPT.get('wf',40)
    def pose(p):
        reset(); fl=62*(1-p)-4*p; rot('pelvis',R(45+fl),'X')
        for b,k in (('spine1',0.06),('spine2',0.06),('spine3',0.05)): rot(b,R(fl*k),'X')
        rot('neck',R(-8*p),'X'); rot('head',R(-6*p),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,rt+D*0.70+Vector((sgn*0.11,0,0)),tuple(FN),tuple(FN))
        Tc=tf('chest'); Rc=Tc.to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            lo_=s=='R'      # right forearm lies on the chest, the left one crosses over it
            arm(s,sgn,Tc@Vector((-sgn*0.09,(-0.275 if lo_ else -0.322)-0.028*(1-p),1.24 if lo_ else 1.30)),Rc@Vector((sgn*0.30,-0.8,-1.0)),Rc@Vector((0,1,0)),grab=False)
            upd(); ka_=(PB['index0'+s].head-PB['little0'+s].head).normalized(); rot('hand'+s,-sgn*R(WF),ka_)      # wrist bent so the palm lies on the chest
        return {}
    def update(st_,p): pass
    return dict(F=F,pose=pose,update=update,cam=((2.75,Y0+2.15,F+1.75),(0.0,Y0-0.22,F+0.72),50))
@ex
def leg_curl():
    F=0.0; BT=0.50; rz=BT+0.115
    activate(('biceps femoris','semitendinosus','semimembranosus'),('gastrocnemius','gracilis','sartorius','popliteus'))
    box('bench',(0,Y0-0.12,BT-0.04),(0.42,0.98,0.08),PAD); box('bpost1',(0,Y0-0.45,(BT-0.08)/2),(0.07,0.07,BT-0.08),STEEL); box('bpost2',(0,Y0+0.20,(BT-0.08)/2),(0.07,0.07,BT-0.08),STEEL)
    box('base',(0,Y0+0.25,0.03),(0.08,2.1,0.05),STEEL)
    for y in (-0.75,1.25): box('foot',(0,Y0+y,0.025),(0.70,0.07,0.05),STEEL)
    st=Stack(Y0+1.30,F,1.5); kx=Vector((0,Y0+0.406,rz-0.01))
    for sx in (1,-1): cyl('hh',(sx*0.25,Y0-0.78,BT-0.20),(sx*0.25,Y0-0.55,BT-0.20),RB,PAD); box('hpost',(sx*0.25,Y0-0.545,BT-0.14),(0.03,0.03,0.13),STEEL)      # handles run forward under the bench front; cyl('pv',(sx*0.24,kx.y,kx.z),(sx*0.32,kx.y,kx.z),0.03,BOLT)
    roll=cyl('roll',(-0.24,0,0),(0.24,0,0),0.05,PAD); lv={s:beam('lv'+s,(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}
    def pose(p):
        reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,Y0,rz)); rot('neck',R(-10),'X'); rot('head',R(-8),'X'); ph=R(8+OPT.get('lcmax',98)*p); sd=Vector((0,math.cos(ph),math.sin(ph))); an=Vector((0,math.sin(ph),-math.cos(ph)))
        for sgn,s in ((1,'L'),(-1,'R')):      # knees and shins slightly apart so the calves never touch; flexion stops before calf meets hamstring
            aim('thigh'+s,(sgn*OPT.get('lcx',0.05),1,-0.02)); aim('shin'+s,sd+Vector((sgn*OPT.get('lcs',0.06),0,0))); aim('foot'+s,an+sd*0.35)
            if OPT.get('ldbg'): print('LEG',s,'knee x %.3f ankle x %.3f'%(PB['shin'+s].head.x,PB['shin'+s].tail.x))
            arm(s,sgn,(sgn*0.25,Y0-0.67,BT-0.20),(sgn*1.0,0,0.3),(-sgn,0,0),bar=(0,1,0))
        return dict(a=(PB['shinL'].tail+PB['shinR'].tail)/2,an=an,sd=sd,ph=ph)
    def update(st_,p):
        c=st_['a']-st_['an']*0.085-st_['sd']*0.02; setcyl(roll,c+Vector((-0.24,0,0)),c+Vector((0.24,0,0)))
        for sgn,s in ((1,'L'),(-1,'R')): setbeam(lv[s],Vector((sgn*0.28,kx.y,kx.z)),c+Vector((sgn*0.28,0,0)))
        st.set(0.30*(st_['ph']-R(8))/R(108))
    return dict(F=F,pose=pose,update=update,cam=((2.55,Y0+2.35,1.75),(0.0,Y0+0.02,0.60),52))
@ex
def plank():
    OPT.setdefault('pronfix',1)      # forearm on the pronation side only (tools/twcheck.sh)
    F=0.0; box('mat',(0,Y0-0.25,0.006),(0.66,1.95,0.012),MATM,None,0.003)
    activate(('rectus abdominis','external oblique'),('serratus anterior','gluteus maximus','rectus femoris','vastus','clavicular part of&deltoid','acromial part of&deltoid','pectoralis major'))
    def pose(p):
        reset(); rot('pelvis',R(80+0.6*p),'X'); move('pelvis',(0,Y0,0.238-0.004*p)); rot('neck',R(-10),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('foot'+s,(0,-0.22,-0.97)); aim('toe'+s,(0,-1,0.12)); rot('clav'+s,R(sgn*-6),'Z')
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.15,sh.y-0.225,0.045),(sgn*0.2,1,-1),(0,0,-1),grab=False)
        return {}
    def update(st_,p): pass
    return dict(F=F,pose=pose,update=update,cam=((2.75,Y0-1.75,0.95),(0.0,Y0-0.12,0.26),58),glowf=lambda q:0.55+0.25*q,breathf=lambda q:q)
exec(open(sys.argv[1].rsplit('/',1)[0]+'/ex_more.py').read())
import glob as _glob
for _bf in sorted(_glob.glob(sys.argv[1].rsplit('/',1)[0]+'/ex_b[0-9]*.py')): exec(open(_bf).read())      # batch files ex_b6.py, ex_b7.py, ...
# ================================================================== run
MODEL_DIR=sys.argv[1].rsplit('/',1)[0]
if OPT.get('check'): exec(open(MODEL_DIR+'/collide.py').read())
CALF={}
def calf_weights():
    """anat.blend carries a stray island of thigh weight (up to 0.25) on the calves at z 0.253..0.275: the calf tore open there whenever the knee bent. Give it back to the shin"""
    me=body.data; n=len(me.vertices); co=np.zeros(n*3,np.float32); me.vertices.foreach_get('co',co); z=co[2::3]
    for s_ in 'LR':
        gt=body.vertex_groups['thigh'+s_]; gs=body.vertex_groups['shin'+s_]; T=gt.index; add={}; rem=[]
        for i in np.nonzero((z>0.24)&(z<0.30))[0].tolist():
            t_=[g.weight for g in me.vertices[i].groups if g.group==T]
            if t_: rem.append(i); add.setdefault(round(t_[0],3),[]).append(i)
        for w_,ids in add.items(): gs.add(ids,w_,'ADD')
        if rem: gt.remove(rem); CALF[s_]=(np.array([i for l_ in add.values() for i in l_]),np.array([w_ for w_,l_ in add.items() for _ in l_]))
if OPT.get('calffix',1): calf_weights()
E=EXS[EX](); _c=OPT.get('cam'); _d=OPT.get('camd')
if 'pv' in OPT: body.modifiers['arm'].use_deform_preserve_volume=bool(OPT['pv'])      # dual-quaternion skinning on/off (test)
def shoulder_lbs(r0=0.09,r1=0.20):
    """dual-quaternion skinning bulges the armpit when the arm goes overhead: blend to linear skinning around the shoulders"""
    me=body.data; n=len(me.vertices); co=np.zeros(n*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    d=np.full(n,9.0,np.float32)
    if OPT.get('shr'):      # custom linear/DQS radii for one exercise: drop the baked group and rebuild it
        r0,r1=OPT['shr']; g_=body.vertex_groups.get('dqs')
        if g_ is not None: body.vertex_groups.remove(g_)
    if body.vertex_groups.get('dqs') is not None: co=co[:1]
    for s_ in 'LR':
        J=np.array(rig.data.bones['upper'+s_].head_local,np.float32); d=np.minimum(d,np.linalg.norm(co-J,axis=1))
    t=np.clip((d-r0)/(r1-r0),0,1); w=t*t*(3-2*t)
    vg=body.vertex_groups.get('dqs')
    if vg is None:      # anat.blend carries the group (tools/shlbs_group.py); computing it here costs ~16 s
        vg=body.vertex_groups.new(name='dqs'); q=np.round(w*20).astype(int)
        for k in range(21):
            idx=np.nonzero(q==k)[0].tolist()
            if idx: vg.add(idx,k/20.0,'REPLACE')
    m1=body.modifiers['arm']; m1.use_deform_preserve_volume=False
    m2=body.modifiers.new('armDQS','ARMATURE'); m2.object=m1.object; m2.use_deform_preserve_volume=True; m2.use_multi_modifier=True; m2.vertex_group=OPT.get('dqg','dqt' if body.vertex_groups.get('dqt') is not None else 'dqs')
    m2.show_viewport=bool(OPT.get('check') or OPT.get('bulge') or OPT.get('save') or OPT.get('thick')); m2.show_render=True      # posing only needs bones: the second deform pass runs at render time only
    i1=list(body.modifiers).index(m1)
    while list(body.modifiers).index(m2)>i1+1: bpy.ops.object.modifier_move_up({'object':body},modifier='armDQS') if False else body.modifiers.move(list(body.modifiers).index(m2),list(body.modifiers).index(m2)-1)
if OPT.get('hb',1) and not (OPT.get('bulge') or OPT.get('save') or OPT.get('thick')): body.hide_viewport=True      # posing reads bones only: skip evaluating the 1.1M-vertex mesh on every update (final render ignores hide_viewport)
if OPT.get('shlbs',1): shoulder_lbs()      # default: linear skinning around the shoulders (no dual-quaternion bulge with the arm overhead)
if PART: _partner_body()      # second figure (ex_b77.py): copies the finished modifier stack of the athlete
if OPT.get('hide'):
    _p=np.zeros(len(body.data.vertices),np.int32); body.data.attributes['pid'].data.foreach_get('value',_p); _cf=np.zeros(len(_p),np.float32); body.data.attributes['cuff'].data.foreach_get('value',_cf)
    _h=np.array([any(k in n for k in OPT['hide']) for n in meta['parts']]); _cf[_h[_p]]=1.0; body.data.attributes['cuff'].data.foreach_set('value',_cf)
if E.get('nape'):      # take the skin of the nape off up to the hairline (z, y where it starts, y where it is complete): the edge of the skin across the neck looked like a mark left by the roller
    _n=len(body.data.vertices); _k=np.zeros(_n,np.float32); body.data.attributes['kind'].data.foreach_get('value',_k); _cf=np.zeros(_n,np.float32); body.data.attributes['cuff'].data.foreach_get('value',_cf); _co=np.zeros(_n*3,np.float32); body.data.vertices.foreach_get('co',_co); _co=_co.reshape(-1,3)
    _z1,_y0,_y1=E['nape']; _t=np.clip((_co[:,1]-_y0)/(_y1-_y0),0,1); _zc=1.425+(_z1-1.425)*_t*_t*(3-2*_t); _w=np.clip((_zc-_co[:,2])/0.010+0.5,0,1)*(_k>2.5)*(_k<3.5)*(np.abs(_co[:,0])<0.12); body.data.attributes['cuff'].data.foreach_set('value',np.maximum(_cf,_w))
if _d: E['cam']=(E['cam'][0],tuple(Vector(E['cam'][1])+Vector(_d[0])),E['cam'][2]*_d[1])
print('Y0=%.4f ZH=%.4f'%(Y0,ZH)) if OPT.get('y0dbg') else None
stage(E['F'],*((tuple(_c[0]),tuple(_c[1]),_c[2]) if _c else E['cam']))
glow=body.data.materials[0].node_tree.nodes['glow']
if EX in LEGTRACK and OPT.get('legs2',1): _leg_track(E)
if EX in ARMTRACK and OPT.get('arms2',1): _arm_track(E); E['pose'](E.get('p0',0.0))      # ex_b79.py
def _capdump(i,p):
    upd(); Q={}
    for s_ in 'LR':
        for b in ('upper','fore1','hand','thigh','shin','foot'): Q[b+s_]=PB[b+s_].head
        Q['kn'+s_]=PB['middle1'+s_].head; Q['tip'+s_]=PB['middle2'+s_].tail; Q['toe'+s_]=PB['toe'+s_].head
        for b in ('upper','fore3','hand','thigh','shin','foot'): Q['q'+b+s_]=PB[b+s_].matrix.to_quaternion()
    for b,z in (('pelvis',0.90),('spine1',1.05),('spine3',1.20),('chest',1.33)):
        T=tf(b)
        for sx,s_ in ((1,'l'),(-1,'r')): Q[b+s_]=T@Vector((sx*0.075,-0.075,z))
    Q['headc']=tf('head')@Vector((0,-0.085,1.62)); Q['neckc']=tf('neck')@Vector((0,-0.05,1.48)); print('CAP',i,'%.4f'%p,json.dumps({k:[round(c,4) for c in v] for k,v in Q.items()}))
E['update'](E['pose'](E.get('p0',0.0)),E.get('p0',0.0))
import glob
CYC=OPT.get('cyc',any(l.split('|')[0]==EX and 'cycle' in l for f in glob.glob('b[0-9]*.txt') for l in open(f)))      # a looped exercise: glow and breathing must come back before the loop closes, or the muscles jump between the last frame and the first
def _loopq(p): return p if not CYC or p<0.82 else 0.82*smooth((1-p)/0.18)
for i,p in enumerate(PS):
    st_=E['pose'](p)
    if _LT: _leg_apply(p)
    if _AT: _arm_apply(p)
    E['update'](st_,p)
    glow.outputs[0].default_value=OPT.get('glow',0.07)*E.get('glowf',lambda q:q)(_loopq(p))
    if 'breath' in body.modifiers: body.modifiers['breath'].strength=OPT.get('breath',0.0045)*E.get('breathf',lambda q:1-q)(_loopq(p))
    print('frame',i,p,'grip err',{k:round(v,4) for k,v in ERR.items()})
    if OPT.get('dqdbg'):      # total turn of the upper arm against the chest and the collarbone: when it passes 180 deg the dual quaternion skinning takes the other way round and the lat, the armpit and the chest jump
        upd(); print('DQ %.3f'%p,{s_:tuple(round(math.degrees(2*math.acos(max(-1,min(1,(M_.to_quaternion().w)))))) for M_ in [(PB[b_].matrix@PB[b_].bone.matrix_local.inverted()).to_3x3().inverted()@(PB['upper'+s_].matrix@PB['upper'+s_].bone.matrix_local.inverted()).to_3x3() for b_ in ('chest','clav'+s_)]) for s_ in 'LR'},[tuple(round(c,2) for c in ((PB['chest'].matrix@PB['chest'].bone.matrix_local.inverted()).to_3x3().inverted()@(PB['upper'+s_].matrix@PB['upper'+s_].bone.matrix_local.inverted()).to_3x3()).to_quaternion()) for s_ in 'LR'])
    if OPT.get('capdbg'): _capdump(i,p)      # tools/capaudit.py: limbs inside the body, sudden turns of the arm bones
    if OPT.get('ka'): print('KA',i,{k:tuple(round(c,2) for c in v) for k,v in KA.items()})
    if OPT.get('hddbg'): print('HD',i,round(p,4),{s_:(tuple(round(x,3) for x in PB['hand'+s_].head),tuple(round(x,3) for x in PB['middle1'+s_].head),tuple(round(x,3) for x in PB['index0'+s_].head)) for s_ in 'LR'})      # wrist, middle knuckle, index base: hands sliding
    if OPT.get('shdbg'): print('SH',i,round(p,4),tuple(round(x,3) for x in PB['upperL'].head),tuple(round(x,3) for x in PB['pelvis'].head),tuple(round(x,3) for x in PB['head'].head))
    if OPT.get('jdbg'): print('JT',i,round(p,4),{s_:(tuple(round(x,3) for x in PB['fore1'+s_].head),tuple(round(x,3) for x in PB['hand'+s_].head),tuple(round(x,3) for x in PB['shin'+s_].head),tuple(round(x,3) for x in PB['foot'+s_].head)) for s_ in 'LR'})      # elbow, wrist, knee, ankle per frame: find sudden jumps
    if OPT.get('jdbg'): print('EL %.2f'%p,{s_:round(180-math.degrees((PB['fore1'+s_].head-PB['upper'+s_].head).angle(PB['hand'+s_].head-PB['fore1'+s_].head))) for s_ in 'LR'})      # elbow angle, 180 = straight
    if OPT.get('ftdbg'): print('FT',i,p,{s_:(round(PB['foot'+s_].head.z,3),round(PB['toe'+s_].head.z,3),round(PB['toe'+s_].tail.z,3)) for s_ in 'LR'})      # ankle, ball, toe-tip heights: feet lifting off the floor
    if OPT.get('jdbg')==2:
        upd(); M=rig.matrix_world
        for s_ in 'LR':
            th=PB['thigh'+s_]; sh=PB['shin'+s_]; ft=PB['foot'+s_]
            vt=(th.tail-th.head).normalized(); vs=(sh.tail-sh.head).normalized(); vf=(ft.tail-ft.head).normalized()
            kx=(th.matrix.to_3x3()@Vector((1,0,0))).normalized(); bend=vt.cross(vs)
            side=math.degrees(math.asin(max(-1,min(1,bend.normalized().dot((th.matrix.to_3x3()@Vector((0,0,1))).normalized()))))) if bend.length>1e-4 else 0
            print('LEG %.2f %s knee %.0f ankle %.0f hingeoff %.0f'%(p,s_,math.degrees(vt.angle(vs)),math.degrees(vs.angle(vf)),side))
        tv=(PB['chest'].head-PB['pelvis'].head).normalized(); kL=PB['shinL'].head; tL=PB['toeL'].tail; aL=PB['footL'].head
        print('TORSO %.2f lean %.0f deg from vertical; knee-over-ankle dir %.0f deg out (toes %.0f), knee x %.3f ankle x %.3f; thighL below horizontal %.0f'%(p,math.degrees(math.acos(max(-1,min(1,tv.z)))),math.degrees(math.atan2(kL.x-aL.x,aL.y-kL.y)),math.degrees(math.atan2(tL.x-aL.x,aL.y-tL.y)),kL.x,aL.x,math.degrees(math.asin(max(-1,min(1,-(kL-PB['thighL'].head).normalized().z))))))
    if OPT.get('jdbg'): upd(); print('JZ %.2f'%p,{b:round((rig.matrix_world@PB[b].head).z,3) for b in ('thighL','shinL','shinR','footL','footR')},'toeL',round((rig.matrix_world@PB['toeL'].tail).z,3))
    if OPT.get('edbg'):
        upd(); M=rig.matrix_world
        for s_ in 'LR':
            S_=M@PB['upper'+s_].head; E__=M@PB['fore1'+s_].head; W_=M@PB['hand'+s_].head
            ua=(E__-S_).normalized(); fa=(W_-E__).normalized()
            print('ELB %.2f %s elev %.0f flex %.0f elbow-sh %+.3f elbow-wrist %+.3f wrist-fwd %.3f'%(p,s_,math.degrees(ua.angle(Vector((0,0,-1)))),math.degrees(ua.angle(fa)),E__.z-S_.z,E__.z-W_.z,S_.y-W_.y))
    if OPT.get('hdbg'): print('HINGE %.2f '%p+' '.join('%s need %.0f applied %.0f'%(k,v[0],v[1]) for k,v in sorted(HG.items())))
    if OPT.get('calfscore'):      # how visible the old calf tear was in this shot: sum of pixel shifts over the camera-facing torn vertices
        upd(); sc=0.0
        for s_ in 'LR':
            i_,w_=CALF[s_]; b1=PB['thigh'+s_]; b2=PB['shin'+s_]; M1=np.array(rig.matrix_world@b1.matrix@b1.bone.matrix_local.inverted()); M2=np.array(rig.matrix_world@b2.matrix@b2.bone.matrix_local.inverted())
            P_=np.array([tuple(body.data.vertices[int(i)].co)+(1,) for i in i_]); N_=np.array([tuple(body.data.vertices[int(i)].normal) for i in i_]); A_=P_@M1.T; B_=P_@M2.T; D_=(A_-B_)[:,:3]*w_[:,None]; n_=N_@M2[:3,:3].T
            v_=np.array(S.camera.matrix_world.translation)-B_[:,:3]; r_=np.linalg.norm(v_,axis=1); v_=v_/r_[:,None]; f_=np.maximum(0,(n_*v_).sum(1)); t_=D_-(D_*v_).sum(1)[:,None]*v_; sc+=float((f_*np.linalg.norm(t_,axis=1)/r_*S.camera.data.lens/36*640).sum())
        print('CALF %s %.2f %.0f'%(EX,p,sc)); continue
    if OPT.get('dry'): continue      # pose only (twist / grip diagnostics), no render, no collision pass
    if OPT.get('check'):
        hb_=body.hide_viewport; body.hide_viewport=False; upd(); collide('%s p=%.2f'%(EX,p)); OPT.get('box') and inbox(EX,*OPT['box']); OPT.get('hole') and fist_hole('%s p=%.2f'%(EX,p)); body.hide_viewport=hb_; continue      # check mode also poses with the body hidden (push-up palm solvers re-evaluate the mesh on every step) and shows it only for the collision pass
    if OPT.get('camhand'):
        RING['on']=True; g__=grip(OPT.get('hand','L')); S.camera.data.lens=OPT.get('hlens',70); look(S.camera,g__+Vector(OPT['camhand']),g__)
    if OPT.get('bulge'):     # how far dual-quaternion skinning pushes the shoulder skin away from linear skinning
        if 'armDQS' not in body.modifiers: shoulder_lbs()
        m1=body.modifiers['arm']; m2=body.modifiers['armDQS']
        def _co():
            upd(); dg=bpy.context.evaluated_depsgraph_get(); ev=body.evaluated_get(dg); me=ev.to_mesh(); a=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',a); ev.to_mesh_clear(); return a.reshape(-1,3)
        m1.use_deform_preserve_volume=True; m2.show_viewport=False; A=_co()
        m1.use_deform_preserve_volume=False; m2.show_viewport=True; B=_co()
        dd=np.linalg.norm(A-B,axis=1); print('BULGE %.2f %.1f cm'%(p,dd.max()*100), 'n>1.5cm',int((dd>0.015).sum())); continue
    if OPT.get('rolldbg'):   # upper-arm roll relative to the chest: a large swing over the movement twists the lat/pec/deltoid insertions
        upd(); Ci=tf('chest').to_3x3().inverted()
        for s_ in 'LR':
            u_=PB['upper'+s_]; f_=PB['fore1'+s_]; du=(u_.tail-u_.head).normalized(); df=(PB['fore3'+s_].tail-f_.head).normalized(); hx=du.cross(df)
            ux=(u_.matrix.to_3x3()@Vector((1,0,0))).normalized(); uz=(u_.matrix.to_3x3()@Vector((0,0,1))).normalized()
            print('ROLL %.2f %s dir %s  boneX %s  boneZ %s  hinge %s  elbow %.0f'%(p,s_,tuple(round(c,2) for c in Ci@du),tuple(round(c,2) for c in Ci@ux),tuple(round(c,2) for c in Ci@uz),tuple(round(c,2) for c in (Ci@hx).normalized()) if hx.length>1e-3 else '-',math.degrees(du.angle(df))))
        continue
    if OPT.get('thick'):     # limb thickness vs rest: catches skin/muscle collapsing at a twisted or deeply bent joint ("muscles disappear")
        upd(); dg=bpy.context.evaluated_depsgraph_get(); ev=body.evaluated_get(dg); me_=ev.to_mesh(); A_=np.zeros(len(me_.vertices)*3,np.float32); me_.vertices.foreach_get('co',A_); ev.to_mesh_clear(); A_=A_.reshape(-1,3)
        if 'TK' not in globals():
            co0=np.zeros(len(body.data.vertices)*3,np.float32); body.data.vertices.foreach_get('co',co0); co0=co0.reshape(-1,3); kd_=np.zeros(len(co0),np.float32); body.data.attributes['kind'].data.foreach_get('value',kd_)
            TK={}
            for b_ in OPT['thick']:
                h0=np.array(rig.data.bones[b_].head_local); t0=np.array(rig.data.bones[b_].tail_local); ax0=t0-h0; L0=np.linalg.norm(ax0); ax0/=L0
                rel=co0-h0; t_=rel@ax0/L0; r_=np.linalg.norm(rel-np.outer(rel@ax0,ax0),axis=1)
                oth=[x for x in OPT['thick'] if x!=b_]
                sel=(t_>0.05)&(t_<0.95)&(r_<0.13)&(kd_<1.5)
                for o_ in oth:
                    h1=np.array(rig.data.bones[o_].head_local); t1=np.array(rig.data.bones[o_].tail_local); a1=(t1-h1)/np.linalg.norm(t1-h1); rl=co0-h1; r1=np.linalg.norm(rl-np.outer(rl@a1,a1),axis=1); sel&=r_<r1
                idx=np.nonzero(sel)[0]; TK[b_]=(idx,t_[idx],r_[idx],L0)
        for b_,(idx,t0_,r0_,L0) in TK.items():
            pb_=PB[b_]; h=np.array(rig.matrix_world@pb_.head); t=np.array(rig.matrix_world@pb_.tail); ax=(t-h)/np.linalg.norm(t-h); rel=A_[idx]-h; r=np.linalg.norm(rel-np.outer(rel@ax,ax),axis=1); q=r/np.maximum(r0_,0.01)
            out=[]
            for lo_,hi_ in ((0.05,0.25),(0.25,0.45),(0.45,0.7),(0.7,0.95)):
                m_=(t0_>=lo_)&(t0_<hi_)&(r0_>0.03)
                if m_.any(): out.append('%.2f-%.2f mean %.2f p5 %.2f thin%% %.0f'%(lo_,hi_,q[m_].mean(),np.percentile(q[m_],5),100*(q[m_]<0.7).mean()))
            print('THICK %.2f %s | %s'%(p,b_,' | '.join(out)))
        continue
    if OPT.get('camb'):      # close-up of a joint: [bone, eye offset, lens]
        upd(); j__=rig.matrix_world@PB[OPT['camb'][0]].head; S.camera.data.lens=OPT['camb'][2]; look(S.camera,j__+Vector(OPT['camb'][1]),j__)
    if OPT.get('save'):      # hand the posed scene over as a .blend (no render)
        bpy.context.view_layer.update()
        try: bpy.ops.file.pack_all()
        except Exception as ex_: print('pack',ex_)
        bpy.ops.wm.save_as_mainfile(filepath=OPT['save'],compress=True); print('SAVED',OPT['save']); break
    S.render.filepath='%s/%s_%03d.png'%(OUT,EX,i); bpy.ops.render.render(write_still=True)
