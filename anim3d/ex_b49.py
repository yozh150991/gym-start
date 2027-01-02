# batch 50: kettlebell cleans (hang, two-arm, alternating, dead), one-arm kettlebell jerk, landmine linear jammers (two-hand, one-arm),
# glute-ham raise on the machine, one-arm chin-up with a towel, single-leg high box squat

def _kc_hand(sgn,s,k,T3,sh,h=1.0):
    """kettlebell clean, hand target / palm / elbow pole for progress k (0 = hanging between the legs, 1 = racked at the shoulder);
    h < 1: standing more upright, so the hanging bell is held in front of the thigh. Cubic Bezier path and a quadratic pole blend
    (Catmull-Rom keys made the hand slow down and the elbow stall at k 0.45-0.7: a visible hitch)"""
    h0=sh+Vector((-sgn*OPT.get('kc_hx',0.05),0.0,-0.585)).lerp(Vector((-sgn*0.02,-OPT.get('kc_sy',0.18),-0.55)),1-h)
    P3=_kb_rack(sgn,s,sh,T3); P1=h0+Vector((0,-OPT.get('kc_c1y',0.06),OPT.get('kc_c1z',0.30))); P2=P3+T3@Vector((sgn*0.02,-0.04,-OPT.get('kc_c2z',0.24)))
    u=k; w=h0*(1-u)**3+P1*(3*u*(1-u)**2)+P2*(3*u*u*(1-u))+P3*u**3
    q=smooth(max(0.0,min(1.0,(k-0.35)/0.6)))      # the wrist turns from palm-back to palm-in late, as the bell rolls onto the forearm
    pd=Vector((0,1,0)).lerp(T3@Vector((-sgn,0,0)),q).normalized()
    A=Vector((sgn*0.3,1.0,-0.1)); B=Vector((sgn*1.0,0.4,0.0)); C=T3@Vector((sgn*0.25,-0.3,-1.0))
    pole=A*(1-k)**2+B*(2*k*(1-k))+C*k*k
    return w,pd,pole,q

def _kc_upd(kbs):
    def update(st_,p):
        for s,kb in kbs.items():
            gp=st_['g'][s]; q=st_['q'][s]; ka,u_,w_=hand_frame(s); f=(gp-PB['fore1'+s].head).normalized()
            d=(f*(1-q)+(-w_-u_*OPT.get('kt_lo',0.0))*q); d=d.normalized() if d.length>1e-6 else -w_
            _place_axes(kb,gp+d*OPT.get('kt_bo',0.135)-u_*0.04*q,ka,-d)
    return update

def _kc_body(h,wx,dead=0.0):
    """hinge h (1 = hips back at the hang, 0 = standing); dead adds the knee bend to reach a bell on the floor"""
    reset(); hz=OPT.get('kc_hip',52)+OPT.get('kc_dhip',3)*dead
    rot('pelvis',R(hz*h),'X'); move('pelvis',(0,Y0+(0.14+OPT.get('kc_ddy',0.16)*dead)*h,0.815-(0.11+OPT.get('kc_ddz',0.235)*dead)*h)); rot('neck',R(-(22+10*dead)*h),'X')
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*wx,Y0-0.03,0.073),(sgn*0.45,-1,0.12),(sgn*0.22,-0.90,-0.36))

def _kb_clean(mode):
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',45)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus'),('clavicular part of&deltoid','descending part of&trapezius','biceps brachii','brachioradialis','longissimus'),through=ERECT)
    two=mode in ('two','alt'); kbs={s:kettlebell(0.075) for s in (('L','R') if two else ('L',))}; WX=0.26 if two else (OPT.get('kc_dwx',0.28) if mode=='dead' else 0.22)
    if mode=='dead': floor_mat(Y0-0.05)
    def pose(p):
        t=p%1.0
        if mode=='alt': kk={'L':(1-math.cos(2*math.pi*t/0.5))/2 if t<0.5 else 0.0,'R':(1-math.cos(2*math.pi*(t-0.5)/0.5))/2 if t>=0.5 else 0.0}
        else: kk={'L':smooth(p),'R':smooth(p)}
        km=max(kk.values()) if two else kk['L']; h=1-smooth(max(0.0,min(1.0,km/OPT.get('kc_hk',0.75))))
        dead=1.0 if mode=='dead' else 0.0
        _kc_body(h,WX,dead); T3=tf('chest').to_3x3(); g={}; q={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy()
            if s in kbs:
                w,pd,pole,q[s]=_kc_hand(sgn,s,kk[s],T3,sh,h)
                if two: w=w+Vector((sgn*OPT.get('kc_tx',0.07)*(1-smooth(min(1.0,kk[s]/0.5))),0,0))      # two bells side by side between the legs
                if dead:      # straight arm reaching for the handle on the floor between the feet, blending into the hang as the body rises
                    fp=Vector((sgn*0.03,Y0-OPT.get('kc_fy',0.06),0.215)); dv=fp-sh; wf=sh+dv.normalized()*min(dv.length,0.585); w=wf.lerp(w,smooth(min(1.0,kk[s]/0.45)))
                    w.x=sgn*0.02+(w.x-sgn*0.02)*smooth(max(0.0,min(1.0,(kk[s]-0.30)/0.30)))      # the bell rises between the thighs before swinging out
                g[s]=arm(s,sgn,w,pole,pd,sq=0.03)
            else:
                th_=PB['thigh'+s]; fw_=th_.head.lerp(th_.tail,OPT.get('kc_fk',0.55))+Vector((sgn*OPT.get('kc_fx',0.15),-0.01,0.0))
                arm(s,sgn,fw_,(sgn*0.4,1,0),(-sgn,0,0),curl=FLAT,grab=False); flat_hand(s,(th_.tail-th_.head).normalized())      # free hand resting on the outside of the thigh
        if OPT.get('kcdbg'): print('KC',round(p,3),{k_:tuple(round(x,3) for x in v) for k_,v in g.items()})
        return dict(g=g,q=q)
    return dict(F=0.0,pose=pose,update=_kc_upd(kbs),cam=tuple(OPT.get('kc_cam',((2.55,Y0-2.05,1.35),(0.0,Y0+0.0,0.85),38))))

@ex
def kettlebell_hang_clean():
    # Kettlebell_Hang_Clean: bell in the left hand hanging between the legs, hips back, eyes forward; extend the hips and knees and pull the bell
    # up close to the body, turning the wrist so it rolls onto the back of the forearm in the rack at the shoulder; lower back to the hang
    return _kb_clean('one')

@ex
def two_arm_kettlebell_clean():
    # Two-Arm_Kettlebell_Clean: two bells hanging between the legs, hips back; extend the legs and hips and clean both to the shoulders, wrists
    # turning as they rise; lower back to the hang
    return _kb_clean('two')

@ex
def alternating_hang_clean():
    # Alternating_Hang_Clean: two bells hanging between the legs; clean one to the shoulder while the other stays hanging, lower it, then clean
    # the other (cyclic, 'cycle2')
    return _kb_clean('alt')

@ex
def kettlebell_dead_clean():
    # Kettlebell_Dead_Clean: bell on the floor between the feet; hips back and knees bent, take the handle, extend the legs and hips and clean it
    # to the left shoulder, then lower it back to the floor keeping the back flat
    return _kb_clean('dead')

@ex
def one_arm_kettlebell_jerk():
    # One-Arm_Kettlebell_Jerk: bell in the left rack; one dip of the knees with the torso upright, drive through the flat feet and punch the
    # bell up, sinking a little under the locked arm, stand up, hold, lower the bell to the rack (cycle1, 96 frames: one calm rep per
    # video, the feet never leave the floor)
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid','triceps brachii'),('rectus femoris','vastus','gluteus maximus','medial head of gastrocnemius','descending part of&trapezius'))
    kbs={'L':kettlebell(0.075)}
    DZ=[(0.0,0.0),(0.06,0.0),(0.20,-0.09),(0.32,0.0),(0.42,-0.045),(0.56,0.0),(1.0,0.0)]
    AK=[(0.0,0.0),(0.24,0.0),(0.42,1.0),(0.68,1.0),(0.94,0.0),(1.0,0.0)]
    def seg(K,t):
        for (a,x),(b,y) in zip(K,K[1:]):
            if t<=b: return x+(y-x)*smooth((t-a)/(b-a))
        return K[-1][1]
    def pose(p):
        t=p%1.0; k=seg(AK,t)
        reset(); move('pelvis',(0,Y0+0.01,ZH+OPT.get('kj_z',0.0)+seg(DZ,t))); spine(2)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.02,0.074),(sgn*0.25,-1.0,0.15),(sgn*0.10,-0.93,-0.36))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        sh=PB['upperL'].head.copy(); rack=_kb_rack(1,'L',sh,T3); top=sh+Vector((0.05,0.02,OPT.get('kj_top',0.565)))
        w=rack.lerp(top,k); pd=(T3@Vector((-1,0,0))).lerp(Vector((-0.2,-1,0)),k); pole=(T3@Vector((0.25,-0.3,-1.0))).lerp(Vector((1.0,0.2,0.0)),k)
        g['L']=arm('L',1,w,pole,pd,sq=0.03)
        shR=PB['upperR'].head.copy(); arm('R',-1,shR+Vector((-0.30,-0.05,-0.42)),(-0.3,1,0),(0,0,-1),curl=FLAT,grab=False); flat_hand('R',(-0.7,0,-0.7))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kbs),cam=tuple(OPT.get('kj_cam',((2.40,Y0-2.30,1.45),(0.0,Y0+0.0,1.08),33))))

def _jammer(one):
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','triceps brachii','gluteus maximus','vastus'),('rectus femoris','acromial part of deltoid','serratus anterior','medial head of gastrocnemius','clavicular head of pectoralis major'))
    XO=-OPT.get('lj_xo',0.14) if one else 0.0
    P=Vector((XO,Y0-OPT.get('lj_py',1.85),0.07)); H0=Vector((XO,Y0-OPT.get('lj_hy',0.32),OPT.get('lj_hz',1.30 if one else 1.24))); LB=(H0-P).length
    ph0=math.atan2(H0.z-P.z,H0.y-P.y); ph1=ph0+R(OPT.get('lj_dph',10.3 if one else 11.3))
    box('ljbase',(P.x,P.y,0.02),(0.36,0.36,0.04),STEEL); cyl('ljsock',P+Vector((0,0,-0.03)),P+Vector((0,0,0.05)),0.05,STEEL)
    bar=cyl('ljbar',(0,0,0),(0,0,1),0.014,KNURL); slv=cyl('ljslv',(0,0,0),(0,0,1),0.025,STEEL); pl=_plate(0.20,0.045)
    if not one: xb=cyl('ljx',(0,0,0),(0,0,1),0.016,STEEL)
    def pose(p):
        e=smooth(p); ph=ph0+(ph1-ph0)*e; H=P+LB*Vector((0,math.cos(ph),math.sin(ph))); b=(H-P).normalized()
        dip=1-e; tp=smooth(max(0.0,(e-0.7)/0.3))
        reset(); move('pelvis',(0,Y0+0.03+0.06*dip,OPT.get('lj_z0',0.79)-OPT.get('lj_dz',0.10)*dip+(0.0 if one else 0.035*tp))); rot('pelvis',R(10+14*dip),'X'); spine(-4*dip); rot('neck',R(-8),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            _heel_leg(s,sgn,(sgn*0.22,Y0+0.05,0.074),(sgn*0.45,-1,0.12),(sgn*0.22,-0.90,-0.36),0.0 if one else R(OPT.get('lj_heel',16))*tp)      # feet stay where they are; only the two-hand version lifts the heels, turning about the balls of the feet
        R3=tf('chest').to_3x3(); g={}; ax=Vector((1,0,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            if one and s=='L':
                hip=PB['thighL'].head.copy(); arm('L',1,hip+Vector((0.13,0.0,0.14)),(1.0,0.35,0.1),(-1,0,0),curl=FLAT,grab=False); flat_hand('L',(-0.10,-1,-0.35)); continue      # free hand on the waist
            w=H+(Vector((0,0,0)) if one else ax*sgn*OPT.get('lj_gx',0.10))
            pd=(-ax*sgn).lerp(b,0.35).normalized() if one else (b+Vector((0,0,-0.4))).normalized()
            g[s]=arm(s,sgn,w,R3@Vector((sgn*0.5,0.2,-1.0)),pd,sq=0.03,bar=tuple(b if one else ax),tw=R(OPT.get('lj_tw',95)) if one else None)      # one hand: the forearm keeps its rotation, the grip never changes
        return dict(g=g,b=b,H=H)
    def update(st_,p):
        H=st_['H']; b=st_['b']; setcyl(bar,P,H-b*0.36); setcyl(slv,H-b*0.36,H+b*(0.06 if one else 0.0)); _set_plate(pl,H-b*0.26,b,0.045)
        if not one: setcyl(xb,H+Vector((-0.17,0,0)),H+Vector((0.17,0,0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lj_cam',((3.05,Y0-3.35,1.95),(0.0,Y0-0.95,0.85),44))))

@ex
def landmine_linear_jammer():
    # Landmine_Linear_Jammer: landmine bar with a crossbar handle at the end held at the shoulders, athletic quarter squat with the hips back;
    # drive explosively through the hips, knees and ankles and press the handle up and forward to straight arms, return to the dip
    return _jammer(False)

@ex
def single_arm_linear_jammer():
    # Single-Arm_Linear_Jammer: landmine bar end held at the right shoulder in one hand, wide stance; extend the elbow and press the bar up
    # explosively while fully extending the hips and knees, return to the shoulder
    return _jammer(True)

@ex
def glute_ham_raise():
    # Glute_Ham_Raise: face down on a glute-ham machine, feet against the plate between the ankle rollers, knees just behind the thigh pad; from
    # the bottom (body level with the floor) curl the knees and pull the straight body up until it is upright, lower under control
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius','longissimus'),through=ERECT)
    K=Vector((0,Y0+OPT.get('gr_ky',0.30),OPT.get('gr_kz',1.02))); C_={}
    PDc=K+Vector((0,-OPT.get('gr_py',0.10),-OPT.get('gr_pz',0.19))); cyl('ghdpad',PDc+Vector((-0.20,0,0)),PDc+Vector((0.20,0,0)),0.12,PAD)
    for sx in (1,-1): box('ghdpst',(sx*0.24,PDc.y,PDc.z/2),(0.05,0.05,PDc.z),STEEL)
    box('ghdbase',(0,K.y+0.15,0.03),(0.60,1.10,0.05),STEEL)
    rl=[cyl('ghdrl',(0,0,0),(0,0,0.1),0.04,PAD) for _ in (0,1)]; fp=box('ghdfp',(0,0,0),(0.34,0.025,0.26),STEEL); rails=[beam('ghdr',(0,0,0),(0,0,1),0.045,STEEL) for _ in (0,1)]
    def pose(p):
        e=smooth(p); th=R(OPT.get('gr_t0',88)*(1-e))      # knees-to-shoulders line: level (bottom) -> upright (top)
        reset(); rot('pelvis',th,'X'); rot('neck',R(-8-30*(1-e)),'X')
        d=Vector((0,math.sin(th),-math.cos(th)))      # hip -> knee
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,d); aim('shin'+s,(0,1,-0.06)); aim('foot'+s,(0,0.20,-0.98)); aim('toe'+s,(0,-0.1,-1))      # shins back level, soles on the foot plate
        upd(); km=(PB['shinL'].head+PB['shinR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(K-km)); upd()
        Tc=tf('chest'); Rc=Tc.to_3x3()
        for sgn,s,dd in ((1,'L',0.0),(-1,'R',-0.04)):      # forearms crossed on the chest, a little off it
            w=Tc@Vector((-sgn*0.12,-OPT.get('gr_ay',0.305)+dd,1.12)); arm(s,sgn,w,Rc@Vector((sgn*0.6,-0.5,-1.0)),Rc@Vector((0,1,0)),curl=FLAT,grab=False,tw=R(2)); flat_hand(s,Rc@Vector((-sgn*0.45,0,1.0)))
        if 'A' not in C_: C_['A']=(PB['shinL'].tail+PB['shinR'].tail)/2; C_['T']=(PB['toeL'].head+PB['toeR'].head)/2
        return {}
    def update(st_,p):
        A=C_['A']; up=A+Vector((0,-0.02,0.085)); lo=A+Vector((0,-0.05,-0.08))
        for c,r_ in zip((up,lo),rl): setcyl(r_,c+Vector((-0.17,0,0)),c+Vector((0.17,0,0)))
        fp.location=(0,A.y+0.105,A.z-0.11)
        for sx,b in zip((1,-1),rails): setbeam(b,Vector((sx*0.20,PDc.y,PDc.z-0.05)),Vector((sx*0.20,A.y+0.13,A.z-0.06)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('gr_cam',((3.05,Y0-1.85,1.75),(0.0,Y0-0.05,1.30),42))))

def _towel(n,x,y,bz,tz,r=0.017):
    # a hanging towel: flat and wide over the bar, gathered round (radius r) at the fist height tz, loose tail below
    sec=[(bz+0.018,0.050,0.004),(bz+0.012,0.055,0.017),(bz-0.02,0.056,0.021),(bz-0.28*(bz-tz),0.050,0.018),(bz-0.52*(bz-tz),0.036,0.017),(tz+0.09,0.021,r),(tz+0.05,r,r),(tz-0.05,r,r),(tz-0.09,0.024,r),(tz-0.16,0.042,0.014),(tz-0.24,0.050,0.012)]
    N=28; vs=[]; fs=[]
    for z,a,b in sec:
        for i in range(N): t=2*math.pi*i/N; f=1+0.10*math.cos(6*t); vs.append((x+a*f*math.cos(t),y+b*f*math.sin(t),z))
    for k in range(len(sec)-1):
        for i in range(N): i2=(i+1)%N; fs.append((k*N+i,(k+1)*N+i,(k+1)*N+i2,k*N+i2))
    fs.append(tuple(range(N))); m_=len(sec)-1; fs.append(tuple(m_*N+i for i in reversed(range(N))))
    me=bpy.data.meshes.new(n); me.from_pydata(vs,[],fs); me.update(); o=bpy.data.objects.new(n,me); S.collection.objects.link(o); me.materials.append(mat('towel',(0.10,0.24,0.42),0.9))
    for q in me.polygons: q.use_smooth=True
    sd=o.modifiers.new('s','SUBSURF'); sd.levels=sd.render_levels=2
    return o

@ex
def one_arm_chin_up():
    # One_Arm_Chin-Up: a towel looped over the bar; the right hand on the bar palm toward you, the left hand on the towel; lean back about 30 deg
    # with the chest out and pull until the bar touches the upper chest, elbows driving down and back, lower to a hang
    BZ=2.30; _pullbar(BZ); GX=OPT.get('oc_gx',0.12); TX=OPT.get('oc_tx',0.46); TZ=BZ-OPT.get('oc_tz',0.32)
    activate(('latissimus dorsi right','biceps brachii right','teres major right','brachialis right'),('rhomboid','ascending part of&trapezius','biceps brachii left','latissimus dorsi left','brachioradialis'))
    tw=_towel('octowel',TX,Y0-0.02,BZ,TZ)      # looped over the bar, gathered into a rope where the fist closes
    L0,L1=OPT.get('oc_l0',-14),OPT.get('oc_l1',-30)
    def legs(e):
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.18-0.22*e,-1)); aim('shin'+s,(0,0.30-0.15*e,-1)); aim('foot'+s,(0,-0.45,-0.9))
    def pose(p):
        e=smooth(p); lean=L0+(L1-L0)*e; sy=Y0-0.02+OPT.get('oc_y0',0.04)+OPT.get('oc_dy',0.14)*e
        def at(pz):
            reset(); move('pelvis',(0,Y0,pz)); rot('pelvis',R(lean),'X'); rot('spine3',R(-8*e),'X'); rot('neck',R(-20*e),'X'); legs(e); return _shmid().z
        z_hang=BZ-0.60; _bisect(at,0.6,2.0,z_hang+(BZ-OPT.get('oc_top',0.17)-z_hang)*e)
        P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,sy-_shmid().y,0))); legs(e); g={}
        rot('clavR',R(16-12*e),'Y')
        g['R']=arm('R',-1,(-GX,Y0-0.02,BZ),(-0.35,-1.0+1.2*e,-0.4-0.6*e),(0,1,0),bar=(1,0,0),via=(0,-1,0.2))      # underhand on the bar
        rot('clavL',R(-(12-10*e)),'Y')
        tp_=Vector((TX,Y0-0.02,TZ)); bx=Vector((0,0,1))      # the towel hangs straight down through the fist
        po_=OPT.get('oc_pole',(1.0,0.6,-0.2)); g['L']=arm('L',1,tp_,(po_[0],po_[1]+1.0*e,po_[2]-0.5*e),tuple(OPT.get('oc_pd',(-1,0,0))),bar=tuple(bx),sq=0.03,tw=R(OPT['oc_tw']) if 'oc_tw' in OPT else None,hinge=OPT.get('oc_h',1),via=tuple(OPT['oc_via']) if 'oc_via' in OPT else None)      # fist round the towel, palm in
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('oc_cam',((-1.7,Y0-3.6,1.65),(0.05,Y0+0.05,1.33),38))))

@ex
def single_leg_high_box_squat():
    # Single-Leg_High_Box_Squat: standing on the left leg on a high box, a band hanging from above held in both hands for balance, the right leg
    # free in front; bend the standing leg to lower until the right heel reaches the floor in front of the box, drive back up to a straight leg
    activate(('rectus femoris&left','vastus&left','gluteus maximus&left'),('adductor magnus&left','gluteus medius&left','soleus&left','long head of biceps femoris&left'),through=ERECT)
    BH=OPT.get('sb_bh',0.42); YB=Y0+OPT.get('sb_yb',0.14); BX=OPT.get('sb_bx',0.21); box('sbbox',(BX,YB,BH/2),(0.46,0.55,BH),mat('box',(0.40,0.26,0.14),0.7))
    AN=Vector((0,Y0-OPT.get('sb_ay',0.42),2.25)); box('sbbeam',(0,AN.y,AN.z+0.04),(1.66,0.07,0.07),STEEL)
    for sx in (1,-1): box('sbupr',(sx*0.85,AN.y,AN.z/2+0.04),(0.07,0.07,AN.z+0.08),STEEL); box('sbub',(sx*0.85,AN.y,0.03),(0.12,0.70,0.06),STEEL)
    st={s:cyl('sbbd'+s,(0,0,0),(0,0,1),0.009,BANDM) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); pz=BH+0.80-OPT.get('sb_dz',0.42)*e; py=Y0+0.02+0.13*e
        rot('pelvis',R(4+OPT.get('sb_lean',30)*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*e),'X'); rot('neck',R(-10*e),'X')
        an_=(OPT.get('sb_ax',0.10),Y0-0.04,BH+0.073); leg('L',1,an_,knee_over_toes('L',1,an_,12,pz=BH+0.05),(0.18,-0.93,-0.36))
        hip=PB['thighR'].head.copy(); fl=Vector((-OPT.get('sb_fx',0.17),Y0-OPT.get('sb_fy',0.12),0.08))      # heel touch point on the floor beside the box
        hang=hip+Vector((-0.04,-0.22,-0.80)); af=hang.lerp(fl,e) if e>0 else hang
        leg('R',-1,af,(-0.1,-1,0.3),(-0.05,-0.80,-0.10-0.4*(1-e)))
        Tc=tf('chest'); R3=Tc.to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Tc@Vector((sgn*0.05,-OPT.get('sb_hy',0.36),1.30)); g[s]=arm(s,sgn,w,R3@Vector((sgn*0.8,0.3,-0.6)),Vector((-sgn,0,0)),sq=0.03,bar=(0,0,1))      # fists one above the other on the band
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')): g_=st_['g'][s]; t_=AN+Vector((sgn*0.03,0,0)); setcyl(st[s],g_-(t_-g_).normalized()*0.075,t_)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sb_cam',((-2.6,Y0-2.75,1.55),(0.08,Y0-0.12,1.12),36))))
