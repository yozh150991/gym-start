# batch 82: band exercises (library of 965, exercises added 2026-12-24); the band behind the back follows the outline of the trunk
_HM={}
def _hull_mask(kind):
    """skin vertices that can carry a band: 'trunk' = chest, spine, pelvis, collarbones; 'back' = trunk and upper arms; 'legs' adds the thighs and shins"""
    import numpy as np
    if kind not in _HM:
        me=body.data; K={'trunk':('chest','spine','pelvis'),'back':('chest','spine','pelvis','clav','upper'),'all':('chest','spine','pelvis','clav','upper','thigh','shin','neck'),'legs':('chest','spine','pelvis','thigh','shin','neck','head')}[kind]; ok={g.index for g in body.vertex_groups if g.name.startswith(K)}; w=np.zeros(len(me.vertices),np.float32)
        for v in me.vertices: w[v.index]=sum(g.weight for g in v.groups if g.group in ok)
        _HM[kind]=w>(0.5 if kind!='trunk' else 0.75)
    return _HM[kind]
def _hull_band(A,B,C,kind='trunk',half=0.018,off=0.008):
    """taut band from A to B round the body on the side of C: the shortest way outside the skin in the plane A, B, C. Returns the points A..B"""
    import numpy as np
    co=_skin_co(); m=_hull_mask(kind); V=co[m] if len(co)==len(m) else co; x=(B-A).normalized(); n=x.cross(C-A).normalized(); y=n.cross(x)
    if y.dot(C-A)<0: y=-y
    D=V-np.array(A[:],np.float32); D=D[np.abs(D@np.array(n[:],np.float32))<half]; P=np.stack([D@np.array(x[:],np.float32),D@np.array(y[:],np.float32)],1); L=(B-A).length; P=P[(P[:,1]>0.0)&(P[:,0]>0.002)&(P[:,0]<L-0.002)]; P[:,1]+=off; P=P.tolist()+[[0.0,0.0],[L,0.0]]; P.sort(); H=[]
    for q in P:      # upper hull, left to right
        while len(H)>1 and (H[-1][0]-H[-2][0])*(q[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(q[0]-H[-2][0])>=0: H.pop()
        H.append(q)
    i=next(k for k,q in enumerate(H) if abs(q[0])<1e-6 and abs(q[1])<1e-6); j=next(k for k,q in enumerate(H) if abs(q[0]-L)<1e-6 and abs(q[1])<1e-6); H=H[min(i,j):max(i,j)+1]
    return [A+x*a+y*b for a,b in H]
def _hull_even(Q,n=40):
    """the same line with evenly spaced points, so that the tube bends the same way in every frame"""
    d=[0.0]
    for a,b in zip(Q,Q[1:]): d.append(d[-1]+(b-a).length)
    out=[]; k=0
    for i in range(n):
        t=d[-1]*i/(n-1)
        while k<len(d)-2 and d[k+1]<t: k+=1
        out.append(Q[k].lerp(Q[k+1],(t-d[k])/max(1e-6,d[k+1]-d[k])))
    for _ in range(3): out=[out[0]]+[(a+b*2+c)/4 for a,b,c in zip(out,out[1:],out[2:])]+[out[-1]]
    return out
def _handles():
    return {s:dict(h=cyl('bh'+s,(0,0,0),(0,0,0.13),0.016,RUB),a=cyl('ba'+s,(0,0,0),(0,0,1),0.005,BANDM),b=cyl('bb'+s,(0,0,0),(0,0,1),0.005,BANDM),s=cyl('bs'+s,(0,0,0),(0,0,1),0.007,BANDM)) for s in 'LR'}
def _back_band(st_,H,tb,zc,kind='trunk'):
    """handles in both fists, the band between them round the upper back at chest height zc (rest pose)"""
    C=tf('chest')@Vector((0,Y0+0.20,zc)); A,B=st_['g']['L'],st_['g']['R']; Q=_hull_band(A,B,C,kind); Q=_hull_even(Q); J=[]
    for s,g,far in (('L',A,Q[6]),('R',B,Q[-7])): d=(far-g).normalized(); J.append(g+d*0.11); _trx_set(H[s],g,st_['ka'][s],g+d*0.13,0.09)
    _set_tube(tb,[J[0]]+[q for q in Q if (q-A).length>0.14 and (q-B).length>0.14]+[J[1]],rnd=0.01)
@ex
def banded_bulgarian_split_squat():
    # Banded_Bulgarian_Split_Squat: rear instep on a bench, the band under the front foot, its ends held at the chest
    r=_bare(split_squat_db,cam=tuple(OPT.get('bbs_cam',((2.45,Y0-1.95,1.30),(0.0,Y0+0.10,0.78),36)))); f0=r['pose']; B=_band_rig()
    def pose(p):
        f0(p); g={}; T3=tf('chest').to_3x3()
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,sh+T3@Vector((sgn*0.055,-0.185,-0.075)),T3@Vector((sgn*0.45,-0.25,-1)),T3@Vector((-sgn*0.45,0.75,0.0)),sq=0.04)
        a=PB['footL'].head; b=PB['toeL'].head; m=a.lerp(b,0.55); return dict(g=g,ka={s:KA[s].copy() for s in 'LR'},ft={'L':Vector((m.x+0.052,m.y,0.008)),'R':Vector((m.x-0.052,m.y,0.008))})
    r.update(pose=pose,update=lambda st_,p:_band_set(B,st_['g'],st_['ka'],st_['ft'])); return r
@ex
def banded_crunch():
    # Banded_Crunch: on the back with the knees a little bent, the band round the feet, its ends held close to the chest; the shoulder blades leave the mat
    OPT.setdefault('pronfix',1); YH=Y0; floor_mat(YH+0.02,2.1); activate(('rectus abdominis',),('external oblique','internal oblique')); H=_handles(); tb=_tube('bct',0.007,BANDM)
    def pose(p):
        e=smooth(p); supine(0.142,YH)
        for b,k in (('spine2',10),('spine3',13),('chest',10)): rot(b,R(k*e),'X')
        rot('neck',R(8+10*e),'X'); g={}
        for sgn,s in _XS: h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.085,h.y-0.735,0.083),(sgn*0.05,0,1),(sgn*0.04,-0.22,0.97))
        T3=tf('chest').to_3x3()
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,sh+T3@Vector((-sgn*0.085,-0.215,-0.135)),T3@Vector((sgn*0.75,0.15,-1)),T3@Vector((-sgn*0.55,0.45,0.55)),sq=0.04)
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'},ft={s:PB['foot'+s].head.lerp(PB['toe'+s].head,0.62) for s in 'LR'})
    def update(st_,p):
        F=st_['ft']; P=[F['L']+Vector((0.050,-0.030,0)),F['L']+Vector((0.0,-0.048,0)),F['R']+Vector((0.0,-0.048,0)),F['R']+Vector((-0.050,-0.030,0))]; J={}
        for s,q in (('L',P[0]),('R',P[3])): d=(q-st_['g'][s]).normalized(); _trx_set(H[s],st_['g'][s],st_['ka'][s],st_['g'][s]+d*0.13,0.09); J[s]=st_['g'][s]+d*0.11
        _set_tube(tb,[J['L']]+P+[J['R']],rnd=0.02)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bcr2_cam',((2.45,YH-1.55,1.35),(0.0,YH+0.0,0.24),43))))
@ex
def banded_floor_press():
    # Banded_Floor_Chest_Press: on the back with the band under the upper back; press the handles up and a little inward
    r=_bare(db_floor_press); f0=r['pose']; H=_handles(); tb=_tube('bfp',0.007,BANDM)
    def pose(p): st_=f0(p); st_['ka']={s:KA[s].copy() for s in 'LR'}; return st_
    r.update(pose=pose,update=lambda st_,p:_back_band(st_,H,tb,OPT.get('bfp_z',1.27))); return r
@ex
def banded_overhead_triceps():
    # Banded_Overhead_Triceps_Extension: standing on the band, its other end in the left hand behind the head; straighten the arm overhead
    OPT.setdefault('ot_rng',112); r=one_arm_db_tri_ext(); f0=r['pose']
    for o in [o for o in bpy.data.objects if o.name.split('.')[0] in ('dumbbell','dbh','dbhead')]: bpy.data.objects.remove(o,do_unlink=True)
    H=_handles()['L']; tb=_tube('bot',0.007,BANDM)
    for o in [o for o in bpy.data.objects if o.name in ('bhR','baR','bbR','bsR')]: bpy.data.objects.remove(o,do_unlink=True)
    def pose(p): st_=f0(1-p); st_['ka']=KA['L'].copy(); a=PB['footL'].head; st_['ft']=Vector((a.x+0.0,a.y+0.045,0.010)); return st_
    def update(st_,p):
        A=st_['g']['L']; B=st_['ft']; Q=_hull_even(_hull_band(A,B,(A+B)/2+Vector((0,1.0,0)),'legs')); d=(Q[7]-A).normalized(); _trx_set(H,A,st_['ka'],A+d*0.13,0.09); _set_tube(tb,[A+d*0.11]+[q for q in Q if (q-A).length>0.14]+[B+Vector((0,-0.10,0))],rnd=0.01)
    r.update(pose=pose,update=update,cam=tuple(OPT.get('bot_cam',((2.75,Y0+1.95,1.70),(0.0,Y0-0.02,1.00),35)))); return r
@ex
def banded_push_up():
    # Banded_Push_Up: the band lies across the upper back and its ends are held down under the palms; chest to the floor and back up
    r=push_up(); tb=_tube('bpu',0.010,BANDM)
    def update(st_,p):
        A,B=[PB['hand'+s].head.lerp(PB['hand'+s].tail,0.55)+Vector((0,0,0)) for s in 'LR']; A.z=B.z=0.020; C=tf('chest')@Vector((0,Y0+0.20,OPT.get('bpu_z',1.30))); _set_tube(tb,_hull_even(_hull_band(A,B,C,'back',half=0.022,off=0.010),48),rnd=0.01)
    r['update']=update; return r
@ex
def banded_seated_row():
    # Banded_Seated_Row: sitting on the floor, the band round the soles; pull the handles to the lower ribs, elbows back along the sides
    OPT.setdefault('pronfix',1); YH=Y0+0.16; floor_mat(YH-0.22,1.75); H=_handles(); tb=_tube('bsr',0.007,BANDM); activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','infraspinatus','ascending part of&trapezius'))
    def pose(p):
        e=smooth(p); _sit(YH,4-7*e,1,z=0.143); g={}
        for sgn,s in _XS: h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.095,h.y-0.715,0.085),(sgn*0.12,0,1),(sgn*0.04,-0.20,0.97)); rot('clav'+s,R(sgn*(-9+20*e)),'Z')
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); a=sh+Vector((-sgn*0.045,-0.535,-0.165)); b=Vector((sgn*0.215,YH-0.085,0.405)); g[s]=arm(s,sgn,a.lerp(b,e)+Vector((0,0,-0.03*math.sin(math.pi*e))),(sgn*0.35,1.0,-0.45),(-sgn,0,0),sq=0.04)
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'},ft={s:PB['foot'+s].head.lerp(PB['toe'+s].head,0.60) for s in 'LR'})
    def update(st_,p):
        F=st_['ft']; P=[F['L']+Vector((0.050,-0.030,0)),F['L']+Vector((0.0,-0.048,0)),F['R']+Vector((0.0,-0.048,0)),F['R']+Vector((-0.050,-0.030,0))]; J={}
        for s,q in (('L',P[0]),('R',P[3])): d=(q-st_['g'][s]).normalized(); _trx_set(H[s],st_['g'][s],st_['ka'][s],st_['g'][s]+d*0.13,0.09); J[s]=st_['g'][s]+d*0.11
        _set_tube(tb,[J['L']]+P+[J['R']],rnd=0.02)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bsr_cam',((2.35,YH+1.55,1.45),(0.0,YH-0.25,0.42),42))))
def _sweep(s,sgn,d0,d1,L0,L1,e,pole,sq=0.04,up=None):
    """straight-ish arm swept from direction d0 to d1 (unit vectors from the shoulder), the palm faces the way it moves"""
    d0=Vector(d0).normalized(); d1=Vector(d1).normalized(); w=d0.angle(d1); d=(d0*math.sin((1-e)*w)+d1*math.sin(e*w))/math.sin(w); m=(d1-d0*math.cos(w)).normalized(); v=(-d0*math.sin(e*w)+m*math.cos(e*w)); sh=PB['upper'+s].head.copy(); return arm(s,sgn,sh+d*(L0+(L1-L0)*e),pole if not callable(pole) else pole(d,v),v,sq=sq)
@ex
def banded_chest_fly_low_high():
    # Banded_Standing_Chest_Fly_Low_To_High: standing wide on the band, arms low by the knees; sweep them up and in until the hands meet before the upper chest
    OPT.setdefault('pronfix',1); B=_band_rig(); activate(('clavicular head of pectoralis major','pectoralis major'),('clavicular part of&deltoid','coracobrachialis','serratus anterior','biceps brachii'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(13),'X'); move('pelvis',(0,Y0+0.05,ZH-0.035)); rot('neck',R(-9),'X'); g={}
        for sgn,s in _XS: leg(s,sgn,(sgn*0.235,Y0-0.03,0.068),(sgn*0.30,-1,0.1),(sgn*0.25,-0.90,-0.36))
        for sgn,s in _XS: g[s]=_sweep(s,sgn,(sgn*0.28,-0.10,-1.0),(-sgn*0.235,-0.90,0.16),0.560,0.515,e,lambda d,v:(-v*0.9+Vector((sgn*0.5,0.2,-0.2))))
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'},ft=_band_feet(False,0.055))
    return dict(F=0.0,pose=pose,update=lambda st_,p:_band_set(B,st_['g'],st_['ka'],st_['ft']),cam=tuple(OPT.get('bfl_cam',((1.85,Y0-2.75,1.45),(0.0,Y0-0.05,0.88),39))))
@ex
def banded_standing_chest_fly():
    # Banded_Standing_Chest_Fly: the band passes behind the back at chest height; the arms sweep from the sides to the front until the hands meet
    OPT.setdefault('pronfix',1); H=_handles(); tb=_tube('bsf',0.007,BANDM); activate(('pectoralis major',),('clavicular part of&deltoid','coracobrachialis','serratus anterior'))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(2); g={}
        for sgn,s in _XS: g[s]=_sweep(s,sgn,(sgn*1.0,-0.16,-0.16),(-sgn*0.245,-0.96,-0.12),0.545,0.530,e,lambda d,v:(-v*0.9+Vector((0,0,-0.6))))
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'})
    return dict(F=0.0,pose=pose,update=lambda st_,p:_back_band(st_,H,tb,OPT.get('bsf_z',1.27)),cam=tuple(OPT.get('bsf_cam',((1.75,Y0-2.75,1.65),(0.0,Y0-0.08,0.90),40))))
@ex
def banded_seated_face_pull():
    # Banded_Seated_Face_Pull: sitting upright on a bench, the band fixed in front at shoulder height; handles to the face, elbows out to the sides
    OPT.setdefault('pronfix',1); BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT); H=_handles(); AY=YH-1.35; AZ=1.10; _bpost(0,AY,1.35); box('bpr',(0,AY+0.05,AZ),(0.05,0.03,0.05),BOLT)
    activate(('spinal part of&deltoid','transverse part of&trapezius','rhomboid','infraspinatus','teres minor'),('ascending part of&trapezius','descending part of&trapezius','biceps brachii','brachialis','acromial part of&deltoid'))
    def pose(p):
        e=smooth(p); _seated(YH,BT); rot('pelvis',R(1-3*e),'X'); g={}
        for sgn,s in _XS: leg(s,sgn,(sgn*0.18,YH-0.40,0.068),(sgn*0.2,-0.4,1.0),(sgn*0.08,-0.93,-0.36)); rot('clav'+s,R(sgn*(-8+21*e)),'Z')      # legs again after the trunk turned: the soles stay on the floor
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); a=sh+Vector((-sgn*0.075,-0.545,0.0)); b=sh+Vector((sgn*0.045,-0.135,0.095)); q=a.lerp(b,e)+Vector((sgn*0.05*math.sin(math.pi*e),0,0)); g[s]=arm(s,sgn,q,(sgn*1.0,0.12+0.1*e,-0.35*(1-e)+0.02),Vector((-sgn*0.25*e,-0.25*e,-1+0.15*e)),sq=0.04)
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'})
    def update(st_,p):
        for sgn,s in _XS: _trx_set(H[s],st_['g'][s],st_['ka'][s],Vector((sgn*0.008,AY+0.06,AZ)),0.09)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bfc_cam',((2.45,YH+2.05,1.75),(0.0,YH-0.32,0.80),42))))
@ex
def kneeling_banded_overhead_triceps():
    # Kneeling_Banded_Overhead_Triceps_Extension: kneeling tall, the band under the shins, its end in both hands behind the head; straighten the arms overhead
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); floor_mat(Y0+0.20,1.3); tb=_tube('bko',0.009,BANDM); bar=cyl('bkb',(0,0,0),(0,0,1),0.012,BANDM); activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','rectus abdominis'))
    def pose(p):
        e=1-smooth(p); reset(); _kneel_tall(); rot('neck',R(8),'X'); g={}; Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized(); u=(up-fw*0.08).normalized(); bk=_behind(u,fw); th=R(20+100*e)
        for sgn,s in _XS: g[s]=_overhead_ext(s,sgn,u,bk,th,0.0,tw=R(184))
        return dict(g=g,an=(PB['footL'].head+PB['footR'].head)/2)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; x=(g['L']-g['R']).normalized(); w=(g['L']-g['R']).length/2+0.045; setcyl(bar,m-x*w,m+x*w); B=Vector((0,st_['an'].y-0.13,0.020)); Q=_hull_even(_hull_band(m,B,(m+B)/2+Vector((0,1.0,0)),'legs',half=0.03)); _set_tube(tb,Q,rnd=0.01)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bko_cam',((2.55,Y0+1.65,1.45),(0.0,Y0+0.05,0.78),38))))
