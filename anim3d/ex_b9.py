# ex_b9.py — batch 9 (exec'd by ex_an.py after ex_b8.py; shares its globals: _rope, _rope_ends, _cr, _foot_vec, kettlebell, _place_axes ...)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md.

@ex
def rope_sa_pulldown():
    # Rope_Straight-Arm_Pulldown: high pulley in front, hip hinge, straight arms sweep from overhead-forward down to the thighs; neutral grip
    OPT.setdefault('pronfix',1)
    ty=Y0-0.95; H=2.25; st=Stack(ty,0.0,H); pz=H-0.11; PP=Vector((0,ty+0.13,pz))
    beam('arm',(0,ty,H),(0,ty+0.18,H),0.07,STEEL); pulley(tuple(PP))
    activate(('latissimus dorsi','teres major'),('long head of triceps brachii','spinal part of&deltoid','sternocostal head of pectoralis major','serratus anterior'))
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.05,ZH-0.05)); rot('pelvis',R(OPT.get('rs_hip',22)),'X'); spine(6); rot('neck',R(-14),'X')
        stand_legs(Y0-0.02); a=R(OPT.get('rs_a0',126)-OPT.get('rs_rng',112)*e); L=OPT.get('rs_l',0.58); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); x=OPT.get('rs_x0',0.08)+OPT.get('rs_dx',0.06)*e      # hands close at the top, a little apart at the thighs
            w=Vector((sgn*x,sh.y-math.sin(a)*L,sh.z-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.6,0.5,-0.6),Vector((-sgn,0,0)),sq=0.04,bar=(0,math.cos(a),-math.sin(a)))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(PP-m).normalized()*0.15
        _rope_ends(rp,g,kn); setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=0.0,pose=pose,update=update,cam=((2.95,Y0-1.15,1.55),(0.0,Y0-0.42,1.15),33))

@ex
def cable_rear_delt_fly():
    OPT.setdefault('pronfix',1)
    # Cable_Rear_Delt_Fly: pulleys above head height at the sides, cables crossed (right hand holds the left cable); straight arms open back and out to a T
    activate(('spinal part of&deltoid','acromial part of&deltoid'),('rhomboid','transverse part of&trapezius','infraspinatus','teres minor'))
    TX=1.05; ty=Y0-OPT.get('rd_ty',0.55)      # towers well in front: the crossed cables then pass in front of the face, not through the head
    stw={sx:Stack(ty,0.0,2.30,x0=sx*TX) for sx in (1,-1)}
    PT={sx:Vector((sx*(TX-0.14),ty-0.12,OPT.get('rd_pz',1.62))) for sx in (1,-1)}
    for sx in (1,-1): pulley(tuple(PT[sx])); beam('pbr',(sx*(TX-0.14),ty-0.02,PT[sx].z+0.075),PT[sx]+Vector((0,0,0.075)),0.03,STEEL)
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.0,ZH-0.04)); spine(4); rot('neck',R(-4),'X')
        stand_legs(Y0-0.02,0.15); g={}; th=R(OPT.get('rd_a0',-28)+OPT.get('rd_rng',122)*e); Rr=OPT.get('rd_r',0.56)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); dz=(0.035 if s=='L' else -0.035)*(1-e)      # crossed arms pass one above the other
            w=sh+Vector((sgn*math.sin(th)*Rr,-math.cos(th)*Rr,OPT.get('rd_z',-0.04)+dz))
            g[s]=arm(s,sgn,w,(sgn*0.2,0.6,-1.0),Vector((0,0,-1)),sq=0.04)
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); setcyl(cb[s],gp,PT[-sgn])      # crossed: each hand to the opposite pulley
            stw[-sgn].set(0.20*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((2.10,Y0+3.05,1.55),(0.0,Y0-0.05,1.15),36))

@ex
def incline_hammer_curl():
    # Incline_Hammer_Curls: incline bench, arms hang behind the torso line, neutral grip curl
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); t,n=incline_bench(PH,ST,OPT.get('ih_ang',55))
    activate(('brachioradialis','brachialis','long head of biceps brachii'),('short head of biceps brachii','extensor carpi radialis'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90+OPT.get('ih_ang',55)),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(12),'X'); rot('head',R(8),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.22,YH-0.48,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        g={}; D=Vector((0,0.06,-1)).normalized(); F_=Vector((0,-1,0.06)).normalized(); th=R(OPT.get('ih_t0',8)+OPT.get('ih_rng',110)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+(D+Vector((sgn*OPT.get('ih_ex',0.16),0,0))).normalized()*PB['upper'+s].bone.length
            Lx=Vector((sgn,0,0)); op=OPT.get('ih_open',0.30)*math.sin(th)*(1-0.6*smooth(min(1.0,max(0.0,(th-R(70))/R(55))))); f=(D*math.cos(th)+F_*math.sin(th)+Lx*op).normalized()
            lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; mid_=(sh+E_+f*lf_)/2
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,Vector((-sgn,0,0)),sq=0.04)      # palms in all the way
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.75,1.35),(0.0,YH+0.10,0.80),40))

@ex
def preacher_hammer_curl():
    # Preacher_Hammer_Dumbbell_Curl: upper arms on the preacher pad, dumbbells in a neutral grip, curl to shoulder height
    PZ=0.60; YH=Y0
    activate(('brachialis','brachioradialis','biceps brachii'),('extensor carpi radialis','flexor carpi'))
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}; built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(OPT.get('ph_lean',14)); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        th=R(OPT.get('ph_t0',14)+OPT.get('ph_rng',112)*e); g={}; els={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.12,0,0))).normalized(); E_=sh+u*PB['upper'+s].bone.length
            f=U*math.cos(th)+V*math.sin(th); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; mid_=(sh+E_+f*lf_)/2
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,Vector((-sgn,0,0)),sq=0.04); els[s]=E_
        if 'pad' not in built:
            m=(els['L']+els['R'])/2; nd=Vector((0,0.69,-0.72)).normalized(); c=m-U*0.08+nd*OPT.get('ph_pad',0.085)
            box('ppad',tuple(c),(0.52,0.07,0.36),PAD,(R(-46),0,0))
            for sx in (1,-1): box('ppost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('pfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL); box('pstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)
            built['pad']=c
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.65,1.45),(0.0,YH-0.30,0.85),40))

@ex
def reverse_grip_pulldown():
    # Underhand_Cable_Pulldowns: lat-pulldown machine, supinated grip narrower than the shoulders, slight lean back, bar to the upper chest
    F=ZH-0.445; ty=Y0-1.05; H=2.25
    activate(('latissimus dorsi','teres major','biceps brachii'),('brachialis','rhomboid','ascending part of&trapezius','spinal part of&deltoid'))
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('rail',(0,Y0-0.50,F+0.04),(0.08,1.30,0.06),STEEL)
    for y in (0.20,-1.05): box('foot',(0,Y0+y,F+0.025),(0.62,0.07,0.05),STEEL); [box('cap',(sx*0.31,Y0+y,F+0.025),(0.045,0.08,0.056),RUB) for sx in (1,-1)]
    for sx in (1,-1): cyl('roll',(sx*0.05,Y0-0.27,ZH+0.115),(sx*0.26,Y0-0.27,ZH+0.115),0.055,PAD)
    cyl('rollbar',(-0.26,Y0-0.27,ZH+0.115),(0.26,Y0-0.27,ZH+0.115),0.014,STEEL); box('rollpost',(0,Y0-0.27,(F+0.07+ZH+0.115)/2),(0.05,0.05,ZH+0.115-F-0.07),STEEL)
    st=Stack(ty,F,H); py=Y0-0.06; pz=F+H-0.11
    beam('arm',(0,ty,F+H),(0,py+0.10,F+H),0.07,STEEL); pulley((0,py,pz)); cable((0,py+0.055,pz+0.055),(0,ty,pz+0.055))
    bar=cyl('bar',(-0.62,0,0),(0.62,0,0),RB,STEEL); c1=cable((0,0,0),(0,0,1)); z_top=[None]
    OPT.setdefault('devmax',50)      # narrow underhand grip: the bar lay 32 deg across the palms at the bottom (kadbg); more wrist deviation -> 24
    Z0=ZH+1.02; Z1=ZH+OPT.get('ug_z1',0.42); HX=OPT.get('ug_hx',0.16)
    def pose(p):
        e=smooth(p); reset(); spine(-(6+OPT.get('ug_lean',14)*e)); rot('chest',R(-5*e),'X'); rot('neck',R(4+3*e),'X'); rot('head',R(-10*(1-e)+4),'X')
        bz=Z0+(Z1-Z0)*e; by=Y0-0.02-0.16*e-0.05*math.sin(math.pi*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(14-22*e)),'Y')
            leg(s,sgn,(sgn*0.12,Y0-0.40,F+0.065),(0,0,1))
            g[s]=arm(s,sgn,(sgn*HX,by,bz),(sgn*0.6,-0.3-0.4*e,-0.6),(0,1,0),sq=0.05*e,bar=(1,0,0),roll=OPT.get('ug_roll',-70)*(1-e))      # palms toward the body; humeral external rotation overhead keeps the forearm out of impossible supination
        return dict(g=g,b=(g['L']+g['R'])/2)
    def update(st_,p):
        b=st_['b']; gl,gr=st_['g']['L'],st_['g']['R']; ax=(gl-gr).normalized()
        setcyl(bar,b-ax*0.62,b+ax*0.62); setcyl(c1,b,(0,py,pz))
        if z_top[0] is None: z_top[0]=b.z
        st.set(max(0.0,z_top[0]-b.z))
    return dict(F=F,pose=pose,update=update,cam=((2.65,Y0-2.35,F+1.55),(0.0,Y0-0.20,F+1.05),42))

@ex
def alt_hammer_curl():
    # Alternate_Hammer_Curl: standing, palms in; the left arm curls and lowers over p 0..0.5, then the right over 0.5..1 (cyclic, 'cycle2')
    activate(('brachioradialis','brachialis'),('long head of biceps brachii','short head of biceps brachii','extensor carpi radialis'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        t=p%1.0; reset(); stand_legs(); g={}
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            q=t-ph
            k=(1-math.cos(2*math.pi*q/0.5))/2 if 0<=q<0.5 else 0.0      # up and down within its half of the cycle
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.05,0.03,-PB['upper'+s].bone.length)); th=R(10+125*k)
            g[s]=arm(s,sgn,E_+Vector((sgn*0.06*(1-k),-math.sin(th)*0.30,-math.cos(th)*0.30)),(sgn*0.1,1,-0.6),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def barbell_lunge():
    # Barbell_Lunge: bar on the upper back; the left foot steps ~0.9 m forward and the body lowers until the rear knee is just off the floor
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','long head of biceps femoris','semitendinosus','soleus','gastrocnemius'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def ss(a,b,x): t=max(0.0,min(1.0,(x-a)/(b-a))); return t*t*(3-2*t)
    def pose(p):
        e=smooth(p); reset(); ky=ss(0.10,1.0,e); kz=ss(0.25,1.0,e); kf=ss(0.0,0.62,e)
        move('pelvis',(0,Y0-0.01-OPT.get('bl_dy',0.52)*ky,0.825-OPT.get('bl_dz',0.375)*kz)); rot('pelvis',R(-2*kz),'X'); g={}
        a0=Vector((0.12,Y0-0.02,0.068)); a1=Vector((0.12,Y0-OPT.get('bl_fwd',0.92),0.068)); a=a0.lerp(a1,kf)+Vector((0,0,0.07*math.sin(math.pi*kf)))
        leg('L',1,tuple(a),(0.15,-1,0.2),(0.07,-0.93,-0.36))
        ra=Vector((-0.12,Y0-0.02,0.068)).lerp(Vector((-0.12,Y0+0.01,0.105)),ss(0.3,0.8,e)); fd=Vector((-0.07,-0.93,-0.36)).lerp(Vector((0,-0.55,-0.83)),ss(0.3,0.8,e))
        leg('R',-1,tuple(ra),(0,-1,-0.6*kz+0.2*(1-kz)),tuple(fd)); aim('toeR',Vector((0,-1,-0.3)).lerp(Vector((0,-1,0.02)),ss(0.4,0.8,e)))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=((3.0,Y0-1.75,1.40),(0.0,Y0-0.40,0.82),35))

@ex
def standing_rope_crunch():
    # Standing_Rope_Crunch: back to the tower, rope over the shoulders held at the upper chest, crunch by flexing the spine
    ty=Y0+0.75; H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.20,H-0.10)); beam('arm',(0,ty,H),(0,ty-0.20,H),0.07,STEEL); pulley(tuple(PP))
    activate(('rectus abdominis',),('external oblique','internal oblique'))
    rmat=mat('rope',(0.05,0.05,0.06),0.8); rp={k:cyl('rp'+k,(0,0,0),(0,0,0.1),0.012,rmat) for k in ('L1','L2','R1','R2','Lt','Rt')}; c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0,ZH-0.05)); rot('pelvis',R(OPT.get('sc_hip',10)*e),'X')
        spine(OPT.get('sc_rng',46)*e,(0.0,0.34,0.34,0.32)); rot('neck',R(8+14*e),'X')
        leg('L',1,(0.13,Y0-0.12,0.068),(0.15,-1,0.2),(0.07,-0.93,-0.36)); leg('R',-1,(-0.13,Y0+0.12,0.068),(-0.15,-1,0.2),(-0.07,-0.93,-0.36))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}; ov={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Tc@Vector((sgn*OPT.get('sc_x',0.09),-OPT.get('sc_f',0.245),OPT.get('sc_z',1.31)))      # fists at the upper chest, below the collarbones
            g[s]=arm(s,sgn,w,T3@Vector((sgn*0.5,0.1,-1.0)),T3@Vector((0,1,0.3)),sq=0.04,bar=tuple(T3@Vector((sgn*0.3,0.0,1.0))))
            ov[s]=Tc@Vector((sgn*OPT.get('sc_ox',0.105),OPT.get('sc_oy',-0.01),OPT.get('sc_oz',1.45)))      # where the rope drapes over the top of the shoulder
        kn=Tc@Vector((0,OPT.get('sc_ky',0.16),OPT.get('sc_kz',1.50)))      # knot behind the neck
        return dict(g=g,ov=ov,kn=kn)
    def update(st_,p):
        g=st_['g']; ov=st_['ov']; kn=st_['kn']
        for s in 'LR':
            setcyl(rp[s+'1'],g[s],ov[s]); setcyl(rp[s+'2'],ov[s],kn); setcyl(rp[s+'t'],g[s],g[s]+(g[s]-ov[s]).normalized()*0.05)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=0.0,pose=pose,update=update,cam=((2.95,Y0-1.30,1.45),(0.0,Y0+0.15,1.05),36))

@ex
def kb_thruster():
    # Kettlebell_Thruster: two bells in the rack, squat, drive up and press overhead, lower back to the rack. Cyclic: squat 0..0.35,
    # rise and press 0.35..0.65, lower to the rack 0.65..1 ('cycle2', never played backward)
    OPT.setdefault('hingemax',45); OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid','rectus femoris','vastus'),('triceps brachii','gluteus maximus','descending part of&trapezius','serratus anterior'))
    kbs={s:kettlebell(0.075) for s in 'LR'}
    SQ=[(0.0,0.0),(0.35,1.0),(0.58,0.0),(1.0,0.0)]; PR=[(0.0,0.0),(0.40,0.0),(0.62,1.0),(0.72,1.0),(0.97,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; reset(); q=max(0.0,min(1.0,_cr(SQ,t))); pr=max(0.0,min(1.0,_cr(PR,t)))
        pz=0.815-0.315*q; py=Y0+0.02+0.14*q; rot('pelvis',R(3+24*q),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*q),'X'); rot('neck',R(-8*q),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.21,Y0-0.04,0.068),(sgn*0.5,-1,0.1),(sgn*0.30,-0.88,-0.36))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}; up=Vector((0,0,1))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); rack=sh+T3@Vector((-sgn*0.05,-OPT.get('kt_rf',0.20),-0.04)); top=sh+Vector((sgn*0.05,0.02,OPT.get('kt_top',0.565)))
            w=rack.lerp(top,pr); pd=(T3@Vector((-sgn,0,0))).lerp(Vector((-sgn*OPT.get('kb_pin',0.2),-1,0)),pr)      # palms stay in (neutral press); turning them forward overhead needed a 145 deg forearm spin
            pole=(T3@Vector((sgn*0.25,-0.3,-1.0))).lerp(Vector((sgn*1.0,0.2,0.0)),pr)
            g[s]=arm(s,sgn,w,pole,pd,sq=0.03)
        return dict(g=g)
    def update(st_,p):
        for s in 'LR':
            gp=st_['g'][s]; ka,u_,w_=hand_frame(s); _place_axes(kbs[s],gp-w_*OPT.get('kt_bo',0.135)-u_*0.04,ka,w_)      # bell on the back of the forearm/wrist, handle in the palm
    return dict(F=0.0,pose=pose,update=update,cam=((2.40,Y0-2.30,1.45),(0.0,Y0+0.0,1.00),36))

@ex
def kb_row_2arm():
    # Two-Arm_Kettlebell_Row: hinged ~55 deg with soft knees, two bells hang under the shoulders and are rowed to the stomach; palms in
    OPT.setdefault('hingemax',40)
    YH=Y0+0.12; PZ=0.75
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','longissimus','iliocostalis'))
    kbs={s:kettlebell(0.075) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('kr_hip',52)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-24),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,Y0-0.03,0.068),(sgn*0.25,-1,0.1),(sgn*0.12,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.20,1.04)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*0.20,sh.y-0.02,sh.z-0.58)); high=Vector((sgn*OPT.get('kr_hx',0.30),belly.y+0.06,belly.z))      # hands end outside the hips: the hanging bells pass beside the thighs (at 0.21 they sank 46 mm into them)
            g[s]=arm(s,sgn,low.lerp(high,e),(sgn*0.35,1.0,0.3),Vector((-sgn,0,0)),sq=0.04)
        return dict(g=g)
    def update(st_,p):
        for s in 'LR':
            gp=st_['g'][s]; ka=KA[s]; _place_axes(kbs[s],gp-Vector((0,0,0.128)),ka,(0,0,1))      # bells hang straight down from the handles
    return dict(F=0.0,pose=pose,update=update,cam=((2.35,Y0-1.65,1.40),(0.0,Y0+0.05,0.62),40))
