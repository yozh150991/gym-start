# ======================= batch 6 (2026-12-11): exec'd by ex_an.py after ex_more.py
# seated_leg_curl, cable_crossover, split_squat_db, thigh_abductor, thigh_adductor,
# preacher_curl, concentration_curl, straight_arm_pulldown, reverse_crunch, smith_squat

def _seat56(YH,PZ,front=0.30):
    """machine seat with a slightly reclined back; the seat front edge sits `front` m ahead of the hips"""
    box('seat',(0,YH-front/2+0.08,PZ-OPT.get('s56_sz',0.155)),(0.38,front+0.16,0.08),PAD); box('back',(0,YH+0.19,PZ+0.30),(0.36,0.08,0.62),PAD,(R(-8),0,0))
    box('spost',(0,YH-0.06,(PZ-0.20)/2),(0.08,0.08,PZ-0.20),STEEL); box('bpost',(0,YH+0.27,(PZ+0.55)/2),(0.06,0.06,PZ+0.55),STEEL); box('base',(0,YH-0.10,0.03),(0.60,1.0,0.06),STEEL)
    HZ=PZ-OPT.get('s56_hz',0.075)      # handles: at PZ-0.10 the hands were 16 mm short of them
    for sx in (1,-1): cyl('hdl',(sx*0.25,YH-0.07,HZ),(sx*0.25,YH+0.16,HZ),RB,PAD); box('hpost',(sx*0.25,YH+0.135,HZ-0.07),(0.03,0.03,0.12),STEEL)
def _seat_hands(YH,PZ):
    for sgn,s in ((1,'L'),(-1,'R')): arm(s,sgn,(sgn*0.25,YH+0.035,PZ-OPT.get('s56_hz',0.075)),(sgn*1,0.3,-0.2),(-sgn,0,0),bar=(0,1,0))

@ex
def seated_leg_curl():
    PZ=0.56; YH=Y0; _seat56(YH,PZ,OPT.get('slc_front',0.24))
    activate(('long head of biceps femoris','short head of biceps femoris','semitendinosus','semimembranosus'),('gastrocnemius','gracilis','sartorius','popliteus'))
    tpad=box('tpad',(0,0,0),(0.40,0.12,0.08),PAD); tbar=beam('tbar',(0,0,0),(0,0,1),0.035,STEEL)
    roll=cyl('roll',(-0.22,0,0),(0.22,0,0),0.05,PAD); lv={sx:beam('lv',(0,0,0),(0,0,1),0.04,STEEL) for sx in (1,-1)}; st=Stack(YH+0.62,0.0,1.4,x0=0.55)
    kn={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,PZ)); ph=R(OPT.get('slc_a0',75)-OPT.get('slc_rng',92)*e)      # shin from forward (75) to behind vertical
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*0.03,-1,-0.03)); sd=Vector((0,-math.sin(ph),-math.cos(ph))); aim('shin'+s,sd+Vector((sgn*0.02,0,0))); aim('foot'+s,sd.cross(Vector((1,0,0)))+sd*0.35)
            kn[s]=PB['shin'+s].head.copy()
        _seat_hands(YH,PZ)
        a=(PB['shinL'].tail+PB['shinR'].tail)/2; n=Vector((0,-math.cos(ph),math.sin(ph)))
        return dict(a=a,n=n,ph=ph,sd=Vector((0,-math.sin(ph),-math.cos(ph))))
    def update(st_,p):
        c=st_['a']-st_['n']*0.07-st_['sd']*0.05      # pad behind the lower shin, just above the heel
        setcyl(roll,c+Vector((-0.22,0,0)),c+Vector((0.22,0,0))); kc=(kn['L']+kn['R'])/2
        for sx in (1,-1): setbeam(lv[sx],Vector((sx*0.24,kc.y,kc.z)),c+Vector((sx*0.24,0,0)))
        tp=kc+Vector((0,OPT.get('slc_ty',0.11),OPT.get('slc_tz',0.115))); tpad.location=tp; setbeam(tbar,tp+Vector((0.225,0,0)),Vector((0.30,tp.y,PZ-0.10)))      # hold-down pad on the lower thighs
        st.set(0.28*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((2.35,YH-1.85,1.35),(0.0,YH-0.25,0.55),44))

@ex
def cable_crossover():
    activate(('sternocostal head of pectoralis major','clavicular head of pectoralis major'),('clavicular part of&deltoid','short head of biceps brachii','serratus anterior'))
    TX=1.05; ty=Y0+0.15
    stw={sx:Stack(ty,0.0,2.30,x0=sx*TX) for sx in (1,-1)}
    PT={sx:Vector((sx*(TX-0.14),ty-0.12,2.08)) for sx in (1,-1)}
    for sx in (1,-1): pulley(tuple(PT[sx])); beam('pbr',(sx*(TX-0.14),ty-0.02,PT[sx].z+0.075),PT[sx]+Vector((0,0,0.075)),0.03,STEEL)
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.0,ZH-0.04)); spine(OPT.get('cx_lean',14)); rot('neck',R(-8),'X')
        leg('L',1,(0.13,Y0-0.24,0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36)); leg('R',-1,(-0.13,Y0+0.24,0.068),(0,-1,0.15),(-0.06,-0.93,-0.36))
        g={}; th=R(OPT.get('cx_a0',84)-OPT.get('cx_rng',78)*e); Rr=OPT.get('cx_r',0.52)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*math.sin(th)*Rr,-math.cos(th)*Rr,OPT.get('cx_z0',0.02)-OPT.get('cx_dz',0.30)*e))
            pd=Vector((0,-1,0.15)).lerp(Vector((-sgn,0,-0.25)),e)
            g[s]=arm(s,sgn,w,(sgn*0.6,0.8,-0.5),pd,sq=0.04)
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); setcyl(cb[s],gp,PT[sgn])
            stw[sgn].set(0.22*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((2.15,Y0-3.05,1.55),(0.0,Y0-0.05,1.10),36))

@ex
def split_squat_db():
    BT=0.44; bench_x(0,Y0+OPT.get('ss_by',0.73),BT,0.90,0.30)      # bench front edge right behind the rear ankle
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','gluteus medius','long head of biceps femoris','semitendinosus','soleus'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); pz=OPT.get('ss_z0',0.70)-OPT.get('ss_dz',0.24)*e; move('pelvis',(0,Y0+0.08+0.03*e,pz)); spine(5+9*e); rot('neck',R(-5-6*e),'X'); g={}      # top low enough that the front foot stays planted (short legs: 0.76 m hip-to-ankle)
        leg('L',1,(0.11,Y0-OPT.get('ss_fy',0.32),0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36))      # front foot flat on the floor the whole time
        leg('R',-1,(-0.11,Y0+OPT.get('ss_ry',0.565),BT+OPT.get('ss_rz',0.058)),(0,-0.5,-1),(0,0.96,-0.22)); aim('toeR',(0,0.97,-0.15))      # rear instep lies along the bench top, ankle at its front edge (the shin went through the edge)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*OPT.get('ss_hx',0.27),sh.y+0.02,_hang_z(sh,sgn*OPT.get('ss_hx',0.27),sh.y+0.02)),(sgn*0.3,1,0),(-sgn,0,0),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.85,Y0-1.25,1.25),(0.0,Y0+0.12,0.75),34))

def _hip_machine(adduct):
    PZ=0.56; YH=Y0; _seat56(YH,PZ,0.30)
    if adduct: activate(('adductor longus','adductor brevis','adductor magnus'),('gracilis','pectineus'))
    else: activate(('gluteus medius','gluteus minimus','tensor fasciae'),('gluteus maximus','piriformis','sartorius'))
    pad={s:box('kpad',(0,0,0),(0.07,0.20,0.16),PAD) for s in 'LR'}; peg={s:box('peg',(0,0,0),(0.12,0.20,0.03),STEEL) for s in 'LR'}
    lv={s:beam('lv',(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}; la={s:beam('la',(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}; st=Stack(YH+0.62,0.0,1.4,x0=0.55)
    PV={sgn:Vector((sgn*0.05,YH-0.20,0.10)) for sgn in (1,-1)}      # low pivots under the seat front
    def pose(p):
        e=smooth(p); a=R(OPT.get('hm_lo',3 if not adduct else 8)+OPT.get('hm_rng',36)*(e if not adduct else 1-e))      # adductor: the two inner pads need room between the knees when closed
        reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,PZ)); out={}
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*math.sin(a),-math.cos(a),-0.06)); aim('shin'+s,(sgn*0.35*math.sin(a),-0.10,-1)); aim('foot'+s,(sgn*0.4*math.sin(a),-0.93,-0.30))
            out[s]=(PB['shin'+s].head.copy(),PB['foot'+s].head.copy(),a)
        _seat_hands(YH,PZ)
        return dict(o=out)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            kn,an,a=st_['o'][s]; side=Vector((sgn*math.cos(a),math.sin(a),0)).normalized()      # thigh's outward normal in the horizontal plane
            c=kn+side*(OPT.get('hm_off',0.11 if not adduct else 0.13)*(1 if not adduct else -1))+Vector((0,0.06,0)); pad[s].location=c; pad[s].rotation_euler=(0,0,sgn*a)
            pg=an+Vector((0,-0.04,-0.075)); peg[s].location=pg; peg[s].rotation_euler=(0,0,sgn*a)
            bot=Vector((c.x,c.y,0.10)); setbeam(lv[s],c+Vector((0,0,-0.08)),bot); setbeam(la[s],PV[sgn],bot)      # post straight down beside the shin, arm along the floor to the pivot
        st.set(0.26*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((1.75,YH-2.55,1.55),(0.0,YH-0.30,0.52),38))
@ex
def thigh_abductor(): return _hip_machine(False)
@ex
def thigh_adductor(): return _hip_machine(True)

@ex
def preacher_curl():
    PZ=0.60; YH=Y0
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    bb=barbell(0.12,0.62,1)
    for o in list(bb.children):
        if o.name.startswith('bar'): bpy.data.objects.remove(o,do_unlink=True)
    ez={k:cyl('ez'+k,(0,0,0),(0,0,0.1),RB,KNURL) for k in ('gL','gR','mid','oL','oR')}
    EZD=math.radians(OPT.get('pc_ezd',28)); built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized()      # upper arm down the pad; V = forward-up, square to it
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(OPT.get('pc_lean',14)); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        th=R(OPT.get('pc_t0',14)+OPT.get('pc_rng',112)*e); g={}; els={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.10,0,0))).normalized(); E_=sh+u*PB['upper'+s].bone.length
            f=U*math.cos(th)+V*math.sin(th); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
            bx=Matrix.Rotation(sgn*EZD,3,f)@Vector((1,0,0)); pd=V*math.cos(th)-U*math.sin(th); mid_=(sh+E_+f*lf_)/2
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,pd,sq=0.0,bar=bx,curl=CURL_RING); els[s]=E_
        if 'pad' not in built:      # the pad lies under the upper arms
            m=(els['L']+els['R'])/2; nd=Vector((0,0.69,-0.72)).normalized(); c=m-U*0.08+nd*OPT.get('pc_pad',0.085)      # nd: square to the upper arm, toward its underside; pad top = arm thickness below the bone line (the old offset ran ALONG the arm, so the arms went through the pad)
            box('ppad',tuple(c),(0.52,0.07,0.36),PAD,(R(-46),0,0))
            for sx in (1,-1): box('ppost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('pfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL)      # posts outside the legs, not through the body
            for sx in (1,-1): box('pstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)      # short stubs from the posts to the pad sides (a cross bar under the pad hit the elbows)
            built['pad']=c
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); place(bb,c,ax); ends={}
        for sgn,s in ((1,'L'),(-1,'R')):
            k=KA[s] if KA[s].dot(ax*sgn)>0 else -KA[s]; a=g[s]-k*0.095; b=g[s]+k*0.075
            setcyl(ez['g'+s],a,b); setcyl(ez['o'+s],b,c+ax*sgn*0.62*0.86); ends[s]=a
        setcyl(ez['mid'],ends['L'],ends['R'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.65,1.45),(0.0,YH-0.30,0.85),40))

@ex
def concentration_curl():
    BT=OPT.get('cc_bt',0.40); YH=Y0; bench_x(0,YH+0.12,BT,1.00,0.30)      # low bench: this model's legs are short (thigh 0.41, shin 0.36)
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    db=dumbbell(0.05,0.06,0.07)
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('cc_fx',0.30),YH-OPT.get('cc_fy',0.32),0.068),(sgn*OPT.get('cc_kx',0.25),-0.4,1),(sgn*0.25,-0.90,-0.36))      # feet well forward: thighs near level so the braced elbow sits high enough
    def elbow():
        q=PB['thighR'].head.lerp(PB['shinR'].head,OPT.get('cc_t',0.74)); return q+Vector((OPT.get('cc_in',0.10),0.0,OPT.get('cc_up',0.11)))
    def at(lean):
        reset(); move('pelvis',(0,YH+0.06,BT+0.12)); spine(lean); rot('neck',R(-12),'X'); rot('clavR',R(-OPT.get('cc_dep',20)),'Y'); legs(); return (PB['upperR'].head-elbow()).length      # working shoulder drops toward the knee
    def pose(p):
        e=smooth(p); Lu=PB['upperR'].bone.length
        lo,hi=10.0,OPT.get('cc_lmax',66.0)
        for _ in range(22):      # lean so the right shoulder sits one upper-arm length above the braced elbow
            m=(lo+hi)/2
            if at(m)>Lu: lo=m
            else: hi=m
        if OPT.get('ccdbg') and p==0:
            for l in (40,50,60,70,80): at(l); print('LEAN',l,round(at(l),3),'sh',tuple(round(c,2) for c in PB['upperR'].head),'E',tuple(round(c,2) for c in elbow()),'hip',tuple(round(c,2) for c in PB['thighR'].head),'knee',tuple(round(c,2) for c in PB['shinR'].head),'ank',tuple(round(c,2) for c in PB['footR'].head),'Y0',round(Y0,3),'thL',round(PB['thighR'].bone.length,3),'shL',round(PB['shinR'].bone.length,3))
        at((lo+hi)/2); E_=elbow(); sh=PB['upperR'].head.copy()
        d0=Vector((OPT.get('cc_dx',0.55),-0.10,-1)).normalized(); w=(sh-E_); w=(w-w.dot(d0)*d0).normalized(); th=R(OPT.get('cc_t0',24)+OPT.get('cc_rng',92)*e)      # forearm hangs between the legs, not through the thigh
        f=d0*math.cos(th)+w*math.sin(th); lf_=(PB['fore3R'].bone.tail_local-PB['fore1R'].bone.head_local).length; mid_=(sh+E_+f*lf_)/2
        pd=w*math.cos(th)-d0*math.sin(th)
        gp_=E_+f*(lf_+0.075)
        if OPT.get('ccdbg'): print('CC p %.2f |sh-E| %.3f Lu %.3f |sh-gp| %.3f reach %.3f angUF %.0f'%(p,(sh-E_).length,Lu,(sh-gp_).length,Lu+lf_+0.075,math.degrees((E_-sh).angle(f))))
        g={'R':arm('R',-1,gp_,E_-mid_,pd,sq=0.04)}
        kL=PB['shinL'].head.copy(); arm('L',1,kL+Vector((-0.02,0.07,OPT.get('cc_lz',0.16))),tuple(OPT.get('cc_lpole',(1,0.6,0.3))),tuple(OPT.get('cc_lpd',(-0.6,0,-1))),curl=FLAT,grab=False,roll=OPT.get('cc_lroll',0)); flat_hand('L',(0.25,-0.9,-0.35))
        return dict(g=g)
    def update(st_,p): place(db,st_['g']['R'],KA['R'])
    return dict(F=0.0,pose=pose,update=update,cam=((-1.85,YH-2.45,1.35),(0.0,YH-0.25,0.70),40))

@ex
def straight_arm_pulldown():
    OPT.setdefault('pronfix',1)
    ty=Y0-0.95; H=2.25; st=Stack(ty,0.0,H); pz=H-0.11; PP=Vector((0,ty+0.13,pz))
    beam('arm',(0,ty,H),(0,ty+0.18,H),0.07,STEEL); pulley(tuple(PP))
    activate(('latissimus dorsi','teres major'),('long head of triceps brachii','spinal part of&deltoid','sternocostal head of pectoralis major','serratus anterior'))
    bar=cyl('bar',(-0.36,0,0),(0.36,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1)); z0=[None]
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.05,ZH-0.05)); rot('pelvis',R(OPT.get('sp_hip',18)),'X'); spine(6); rot('neck',R(-14),'X')
        stand_legs(Y0-0.02); a=R(OPT.get('sp_a0',128)-OPT.get('sp_rng',112)*e); L=OPT.get('sp_l',0.58); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=Vector((sgn*0.25,sh.y-math.sin(a)*L,sh.z-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.6,0.5,-0.6),(0,math.cos(a),-math.sin(a)),sq=0.04,bar=(1,0,0),roll=OPT.get('sp_roll',20))
        return dict(g=g,b=(g['L']+g['R'])/2)
    def update(st_,p):
        b=st_['b']; setcyl(bar,b-Vector((0.36,0,0)),b+Vector((0.36,0,0))); setcyl(c1,b,PP)
        if z0[0] is None: z0[0]=b
        st.set(0.6*max(0.0,(b-PP).length-(z0[0]-PP).length))
    return dict(F=0.0,pose=pose,update=update,cam=((2.95,Y0-1.15,1.55),(0.0,Y0-0.42,1.15),33))

@ex
def reverse_crunch():
    OPT.setdefault('pronfix',1); YH=Y0; PZ=0.142; floor_mat(YH+0.10)
    activate(('rectus abdominis',),('external oblique','internal oblique','iliacus','psoas'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(8),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*0.03,-0.08,1)); aim('shin'+s,(0,-1,0.08)); aim('foot'+s,(0,-0.25,0.97)); aim('toe'+s,(0,-0.3,1))
        upd(); piv=PB[OPT.get('rc_piv','spine2')].head.copy(); c=-R(OPT.get('rc_ang',32))*e      # lower body rolls up about the mid-back; the upper back stays on the mat
        PB['pelvis'].matrix=Matrix.Translation(piv)@Matrix.Rotation(c,4,'X')@Matrix.Translation(-piv)@PB['pelvis'].matrix; upd()
        rot(OPT.get('rc_piv','spine2'),-c,'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.50,OPT.get('fh_z',0.05)),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))      # palms on the mat (were up to 18 mm under the floor)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,YH-1.65,1.15),(0.0,YH-0.05,0.38),40))

@ex
def smith_squat():
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','soleus','gastrocnemius'),through=ERECT)
    bb=barbell(0.225,1.05,1); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; built={}
    def body(py,e):
        reset(); pz=OPT.get('sm_z0',0.79)-OPT.get('sm_dz',0.36)*e      # top: knees soft and heels down (0.82 left the feet 2 cm off the floor); bottom: thighs about parallel
        rot('pelvis',R(4+OPT.get('sm_lean',24)*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-8*e),'X'); rot('head',R(-4*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.20,Y0-OPT.get('sm_fy',0.16),0.068),(sgn*0.45,-1,0.1),(sgn*0.30,-0.88,-0.36),hinge=True)
        Tc=tf('chest'); return Tc,Tc@Vector((0,0.045,1.395))
    def pose(p):
        e=smooth(p)
        if 'y' not in built: built['y']=body(Y0+OPT.get('sm_y0',0.02),0.0)[1].y
        lo,hi=Y0-0.10,Y0+0.40
        for _ in range(22):      # pelvis slides back until the bar sits over the same line as at the top: the smith bar only runs vertically
            m=(lo+hi)/2
            if body(m,e)[1].y<built['y']: lo=m
            else: hi=m
        Tc,c=body((lo+hi)/2,e); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if 'rails' not in built:
            for sx in (1,-1):
                for y in (-0.06,0.06): box('rail',(sx*0.66,c.y+y,1.10),(0.045,0.045,2.20),STEEL)
                box('rbase',(sx*0.66,c.y,0.03),(0.12,0.80,0.06),STEEL)
            box('top',(0,c.y,2.20),(1.45,0.18,0.07),STEEL); built['rails']=1
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p):
        place(bb,st_['c'],st_['ax'])
        for sx in (1,-1): sl[sx].location=(sx*0.66,st_['c'].y,st_['c'].z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,Y0-1.85,1.40),(0.0,Y0+0.08,0.85),40))
