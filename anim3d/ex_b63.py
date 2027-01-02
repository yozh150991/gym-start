# batch 64: split clean, split snatch, Smith hang power clean, kettlebell snatches (one arm, two bells, split), one-arm clean and jerk, split jerk, bottoms-up clean, vertical dumbbell swing.  All cycle1

def _kb_legs(wx,f=0.0,b=0.0,fl=0.0,bl=0.0,h1=0.0,lift=0.0):
    """feet for a kettlebell lift: stance wx, split f (left forward) / b (right back) with step arcs fl / bl, heels up h1, whole body off the floor by lift"""
    w=min(1.0,b*1.1); wx=wx+(0.16-wx)*max(f,b)
    leg('L',1,(wx,Y0-0.03-0.35*f-0.022*h1,0.071+0.007*f+0.086*h1+0.045*fl+lift),(0.40+1.2*max(0,wx-0.22),-1,0.10),tuple(Vector((0.20,-0.90,-0.36)).lerp(Vector((0.08,-0.62,-0.78)),h1)))
    leg('R',-1,(-wx,Y0-0.03+0.41*b-0.022*h1,0.071+max(0.086*h1,0.085*w)+0.035*bl+lift),(-0.40+0.15*w-1.2*max(0,wx-0.22),-1,0.10-0.18*w),tuple(Vector((-0.20,-0.90,-0.36)).lerp(Vector((-0.06,-0.55,-0.83)),max(h1,w))))
    if w>0: aim('toeR',Vector((-0.10,-1,-0.1)).lerp(Vector((-0.03,-1,0.02)),w))

def _stp(Q,t): return _keys(Q,t),min(1.0,abs(_keys(Q,min(1.0,t+0.008))-_keys(Q,max(0.0,t-0.008)))*4.0)

def _kb_swing_arm(s,sgn,sh,k,two=False,a0=-16,side=0.0):
    """hand on the snatch path, k 0 (straight arm, bell between the legs) .. 1 (locked out overhead): an arc about the shoulder that comes in close to the body half way up; returns hand and wrist-turn q"""
    th=R(a0+(180-a0)*k); bump=math.exp(-((k-0.60)/0.17)**2); r=0.578-0.235*bump; r=min(r,0.578); x0=sgn*(0.086 if two else side); x1=sh.x+sgn*0.055; w=smooth(max(0.0,min(1.0,(k-0.25)/0.55))); hx=x0+(x1-x0)*w; dx=hx-sh.x; rr=math.sqrt(max(0.01,r*r-dx*dx))
    hp=Vector((hx,sh.y-math.sin(th)*rr,sh.z-math.cos(th)*rr)); A=Vector((sgn*0.6,0.9,0.0)); B=Vector((sgn*1.0,0.35,0.35)); C=Vector((sgn*1.0,0.2,0.0)); pl=A.lerp(B,smooth(k/0.55)) if k<0.55 else B.lerp(C,smooth((k-0.55)/0.45))
    pd0=(0,math.cos(th),-math.sin(th)); arm(s,sgn,hp,pl,pd0,sq=0.03,bar=(1,0,0)); f=(hp-PB['fore1'+s].head).normalized(); v=Vector((0,-f.z,f.y)); q=smooth(max(0.0,min(1.0,(k-0.62)/0.30)))
    return arm(s,sgn,hp,pl,tuple(v.normalized()) if v.length>1e-3 else pd0,sq=0.03,bar=(1,0,0)),q

def _free_arm(out=0.0):
    sh=PB['upperR'].head.copy(); w=sh+Vector((-0.20-0.16*out,-0.02-0.04*out,-0.50+0.10*out)); arm('R',-1,w,(-0.3,1,0),(1,0,0),curl=FLAT,grab=False)

KSNP=('clavicular part of&deltoid','acromial part of&deltoid'); KSNS=('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','longissimus','iliocostalis','descending part of&trapezius','triceps brachii','gastrocnemius')

def _kb_snatch(two=False,split=False):
    """hips back with the bell between the legs, drive the hips, high pull, punch through overhead (split: into a lunge), stand, hold, lower by the same arc"""
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); kbs={s:kettlebell(0.075) for s in (('L','R') if two else ('L',))}; WX=0.34 if two else 0.28
    activate(KSNP,KSNS+(('rectus femoris','vastus') if (two or split) else ()),through=ERECT)
    HG=[(0.0,1.0),(0.12,1.0),(0.29,0.0),(0.73,0.0),(0.90,1.0),(1.0,1.0)]; AK=[(0.0,0.0),(0.06,0.0),(0.40,1.0),(0.68,1.0),(0.96,0.0),(1.0,0.0)]; DK=[(0.0,0.0),(0.30,0.0),(0.40,-0.05 if not split else 0.0),(0.52,0.0),(1.0,0.0)]; HK=[(0.0,0.0),(0.19,0.0),(0.26,0.8),(0.33,0.0),(1.0,0.0)]
    FK=[(0.0,0.0),(0.275,0.0),(0.385,1.0),(0.47,1.0),(0.545,0.0),(1.0,0.0)] if split else [(0.0,0.0),(1.0,0.0)]; BK=[(0.0,0.0),(0.275,0.0),(0.385,1.0),(0.54,1.0),(0.615,0.0),(1.0,0.0)] if split else FK
    def pose(p):
        t=p%1.0; h=_keys(HG,t); k=_keys(AK,t); d=_keys(DK,t); h1=_keys(HK,t); f,fl=_stp(FK,t); b,bl=_stp(BK,t); drop=(0.5*(f+b))**1.25*0.185
        reset(); rot('pelvis',R(56*h),'X'); move('pelvis',(0,Y0+0.01+0.15*h+(b*0.41-f*0.35)*0.4,(0.790 if two else 0.804)-0.125*h+d+0.055*h1-drop)); rot('neck',R(-24*h),'X'); _kb_legs(WX,f,b,fl,bl,h1)
        for sgn,s in ((1,'L'),(-1,'R')):
            if s in kbs: rot('clav'+s,R(-sgn*12*smooth(max(0.0,(k-0.6)/0.4))),'Y')
        upd(); g={}; q={}
        for sgn,s in ((1,'L'),(-1,'R')):
            if s in kbs: g[s],q[s]=_kb_swing_arm(s,sgn,PB['upper'+s].head.copy(),k,two)
        if not two: _free_arm(k)
        if OPT.get('kcdbg'): print('KS %.3f h %.2f k %.2f'%(t,h,k),{k_:tuple(round(x,3) for x in v) for k_,v in g.items()},'pel',round(PB['pelvis'].head.z,3))
        return dict(g=g,q=q)
    return dict(F=0.0,pose=pose,update=_kc_upd(kbs),cam=tuple(OPT.get('ks_cam',((2.65,Y0-2.35,1.45),(0.0,Y0-0.02,1.00),31))))

@ex
def split_clean():
    # Split_Clean: from the floor, caught on the shoulders in a split; feet back together
    return _clean(0.0,0.0,split=True)
@ex
def split_snatch():
    # Split_Snatch: from the floor, caught overhead in a split; feet back together
    return _snatch(0.0,0.0,split=True)
@ex
def smith_hang_power_clean():
    # Smith_Machine_Hang_Power_Clean: Smith bar at knee height, extend, rebend and turn the elbows around the bar to receive it on the shoulders, stand up, lower
    OPT.setdefault('cl_cam',((2.45,Y0-2.55,1.45),(0.0,Y0-0.04,1.03),26)); return _clean(0.46,0.36,smith=OPT.get('sm_y',-0.308))
@ex
def one_arm_kettlebell_snatch():
    # One-Arm_Kettlebell_Snatch
    return _kb_snatch()
@ex
def double_kettlebell_snatch():
    # Double_Kettlebell_Snatch: two bells between a wide stance
    return _kb_snatch(two=True)
@ex
def one_arm_kettlebell_split_snatch():
    # One-Arm_Kettlebell_Split_Snatch (reference photos): stand with the bell hanging in front, squat with it between the feet, extend hips-knees-ankles, elbow high with the bell close to the body, drop into a deep lunge under the locked arm, front foot back, rear foot up, lower along the body
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); OPT.setdefault('kt_lo',0.62); kbs={'L':kettlebell(0.075)}; activate(KSNP,KSNS+('rectus femoris','vastus'),through=ERECT); WX=0.25
    SQ=[(0.0,0.0),(0.06,0.10),(0.17,0.95),(0.205,1.0),(0.25,0.72),(0.32,0.02),(0.36,0.0),(0.90,0.0)]; H1=[(0.0,0.0),(0.265,0.0),(0.325,1.0),(0.375,0.0),(0.9,0.0)]; FK=[(0.0,0.0),(0.335,0.0),(0.425,1.0),(0.53,1.0),(0.605,0.0),(1.0,0.0)]; BK=[(0.0,0.0),(0.335,0.0),(0.420,1.0),(0.615,1.0),(0.695,0.0),(1.0,0.0)]
    HP=[(0.0,-0.075,-0.175,-0.535),(0.06,-0.080,-0.180,-0.532),(0.17,-0.155,-0.110,-0.538),(0.205,-0.155,-0.110,-0.538),(0.265,-0.120,-0.180,-0.530),(0.32,-0.050,-0.245,-0.310),(0.355,-0.010,-0.265,-0.030),(0.39,0.020,-0.225,0.300),(0.425,0.045,-0.035,0.565),(0.46,0.050,0.015,0.570),(0.74,0.050,0.015,0.570),(0.785,0.025,-0.215,0.310),(0.825,-0.005,-0.270,0.010),(0.87,-0.040,-0.255,-0.290),(0.92,-0.072,-0.190,-0.520),(0.96,-0.075,-0.175,-0.535)]
    PO=[(0.0,0.75,0.70,0.10),(0.265,0.75,0.70,0.15),(0.32,1.0,0.45,0.40),(0.355,1.0,0.35,0.30),(0.39,1.0,0.20,-0.25),(0.425,1.0,0.15,0.0),(0.74,1.0,0.15,0.0),(0.785,1.0,0.20,-0.25),(0.825,1.0,0.35,0.30),(0.87,1.0,0.45,0.35),(0.92,0.75,0.70,0.10)]; QK=[(0.0,0.0),(0.365,0.0),(0.428,1.0),(0.745,1.0),(0.805,0.0),(0.95,0.0)]
    def pose(p):
        t=p%1.0; h=max(0.0,_wrapk(SQ,t)); h1=_keys(H1,t); f,fl=_stp(FK,t); b,bl=_stp(BK,t); drop=(0.5*(f+b))**1.25*0.270; k=max(0.0,min(1.0,(_wrapk([(a,z) for a,x,y,z in HP],t)+0.54)/1.11))
        reset(); rot('pelvis',R(36*h+4*max(f,b)),'X'); move('pelvis',(0,Y0+0.01+0.13*h+(b*0.41-f*0.35)*0.4,0.806-0.300*h+0.055*h1-drop)); rot('neck',R(-20*h),'X'); _kb_legs(WX+0.02*h,f,b,fl,bl,h1); rot('clavL',R(-13*smooth(max(0.0,(k-0.45)/0.55))),'Y'); upd()
        sh=PB['upperL'].head.copy(); w=sh+Vector([_wrapk([(q[0],q[i]) for q in HP],t) for i in (1,2,3)]); d=w-sh; w=sh+d*min(1.0,0.578/d.length); pl=Vector([_wrapk([(q[0],q[i]) for q in PO],t) for i in (1,2,3)]); th=math.atan2(-d.y,-d.z); pd0=(0,math.cos(th),-math.sin(th)); arm('L',1,w,pl,pd0,sq=0.03,bar=(1,0,0)); fd=(w-PB['fore1L'].head).normalized(); v=Vector((0,-fd.z,fd.y)); g=arm('L',1,w,pl,tuple(v.normalized()) if v.length>1e-3 else pd0,sq=0.03,bar=(1,0,0)); _free_arm(max(h,k))
        if OPT.get('kcdbg'): print('SS %.3f'%t,'hand',tuple(round(x,3) for x in w),'el',tuple(round(x,3) for x in PB['fore1L'].head),'pel',round(PB['pelvis'].head.z,3),[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(g={'L':g},q={'L':_keys(QK,t)})
    return dict(F=0.0,pose=pose,update=_kc_upd(kbs),cam=tuple(OPT.get('ks_cam',((2.65,Y0-2.35,1.45),(0.0,Y0-0.02,0.98),32))))

def _kb_cj(split):
    """split False: clean from the hang, then dip, drive and jerk with a small rebend; split True: from the rack, dip, drive, split under the bell"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('hingemax',45); kbs={'L':kettlebell(0.075)}
    activate(KSNP,('triceps brachii','rectus femoris','vastus','gluteus maximus')+(('long head of biceps femoris','semitendinosus','semimembranosus') if split else ('gastrocnemius','descending part of&trapezius')))
    Z=[(0.0,0.0),(1.0,0.0)]
    if split: CK=[(0.0,1.0),(1.0,1.0)]; HG=Z; DK=[(0.0,0.0),(0.06,0.0),(0.19,-0.095),(0.27,0.035),(0.33,0.0),(1.0,0.0)]; H1=[(0.0,0.0),(0.205,0.0),(0.27,1.0),(0.34,0.0),(1.0,0.0)]; AK=[(0.0,0.0),(0.23,0.0),(0.385,1.0),(0.76,1.0),(0.95,0.0),(1.0,0.0)]; FK=[(0.0,0.0),(0.265,0.0),(0.385,1.0),(0.49,1.0),(0.57,0.0),(1.0,0.0)]; BK=[(0.0,0.0),(0.265,0.0),(0.385,1.0),(0.56,1.0),(0.64,0.0),(1.0,0.0)]
    else: CK=[(0.0,0.0),(0.05,0.0),(0.27,1.0),(0.82,1.0),(0.97,0.0),(1.0,0.0)]; HG=[(0.0,1.0),(0.04,1.0),(0.20,0.0),(0.84,0.0),(0.97,1.0),(1.0,1.0)]; DK=[(0.0,0.0),(0.32,0.0),(0.41,-0.09),(0.475,0.0),(0.54,-0.05),(0.62,0.0),(1.0,0.0)]; H1=Z; AK=[(0.0,0.0),(0.44,0.0),(0.545,1.0),(0.68,1.0),(0.80,0.0),(1.0,0.0)]; FK=BK=Z
    def pose(p):
        t=p%1.0; ck=_keys(CK,t); h=_keys(HG,t); d=_keys(DK,t); h1=_keys(H1,t); a=_keys(AK,t); f,fl=_stp(FK,t); b,bl=_stp(BK,t); drop=(0.5*(f+b))**1.25*0.185
        reset(); rot('pelvis',R(52*h),'X'); move('pelvis',(0,Y0+0.01+0.14*h+(b*0.41-f*0.35)*0.4,0.808-0.11*h+d+0.02*h1-drop)); rot('neck',R(-22*h),'X'); _kb_legs(0.20 if not split else 0.15,f,b,fl,bl,h1); rot('clavL',R(-10*a),'Y'); upd(); T3=tf('chest').to_3x3(); sh=PB['upperL'].head.copy(); g={}; q={}
        w,pd,pole,q['L']=_kc_hand(1,'L',ck,T3,sh,h)
        if a>0: w=w.lerp(sh+Vector((0.05,0.02,0.565)),a)+Vector((0,-0.04*math.sin(math.pi*a),0)); pd=(T3@Vector((-1,0,0))).lerp(Vector((-0.2,-1,0)),a); pole=(T3@Vector((0.25,-0.3,-1.0))).lerp(Vector((1.0,0.2,0.0)),a)
        g['L']=arm('L',1,w,pole,pd,sq=0.03); _free_arm(1.0 if split else 1-h)
        return dict(g=g,q=q)
    return dict(F=0.0,pose=pose,update=_kc_upd(kbs),cam=tuple(OPT.get('ks_cam',((2.65,Y0-2.35,1.45),(0.0,Y0-0.02,1.00),31))))
@ex
def one_arm_kettlebell_clean_and_jerk():
    # One-Arm_Kettlebell_Clean_and_Jerk
    return _kb_cj(False)
@ex
def one_arm_kettlebell_split_jerk():
    # One-Arm_Kettlebell_Split_Jerk
    return _kb_cj(True)

@ex
def bottoms_up_clean():
    # Bottoms-Up_Clean_From_The_Hang_Position: bell swings back between the legs, then up to the shoulder with the ball standing above the squeezed handle, forearm vertical; lower back
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); kb=kettlebell(0.075); activate(('flexor carpi&left','flexor digitorum superficialis&left','flexor digitorum profundus&left','extensor carpi&left','brachioradialis&left'),('biceps brachii&left','brachialis&left','clavicular part of&deltoid','acromial part of&deltoid'))
    def pose(p):
        e=smooth(p); h=1-smooth(min(1.0,e/0.75)); reset(); rot('pelvis',R(52*h),'X'); move('pelvis',(0,Y0+0.01+0.14*h,0.810-0.11*h)); rot('neck',R(-22*h),'X'); _kb_legs(0.27); upd(); sh=PB['upperL'].head.copy()
        a=R(-10); lo=sh+Vector((-0.178,math.sin(-a)*0.565,-math.cos(a)*0.565)); hi=sh+Vector((0.085,-0.235,0.055)); m=sh+Vector((0.03,-0.45,-0.28)); P1=m*2-(lo+hi)*0.5; w=lo*(1-e)**2+P1*2*e*(1-e)+hi*e*e; pl=Vector((0.6,0.9,0.0)).lerp(Vector((0.35,0.2,-1.0)),smooth(e)); g={}
        pd=Vector((0,1,0)).lerp(Vector((-1.0,0.0,0.0)),smooth(max(0,(e-0.25)/0.75))); g['L']=arm('L',1,w,pl,tuple(pd),sq=0.03); _free_arm(e)
        return dict(g=g)
    def update(st_,p): gp=st_['g']['L']; ka,u_,w_=hand_frame('L'); f=(gp-PB['fore1L'].head).normalized(); _place_axes(kb,gp+f*0.128,ka,-f)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bu_cam',((0.95,Y0-3.05,1.40),(0.0,Y0-0.02,0.90),36))))

@ex
def vertical_swing():
    # Vertical_Swing: one dumbbell held in both hands swings back between the legs, then the hips, knees and ankles extend into a small jump while it swings overhead; soft landing, back down
    OPT.setdefault('hinge',1); HR=0.062; HL=0.088; HH=0.050; db=dumbbell(HR,HL,HH); activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','rectus femoris','vastus','clavicular part of&deltoid','acromial part of&deltoid','gastrocnemius','soleus'),through=ERECT)
    HG=[(0.0,1.0),(0.12,1.0),(0.31,0.0),(0.47,0.0),(0.55,0.16),(0.68,0.10),(0.95,1.0),(1.0,1.0)]; H1=[(0.0,0.0),(0.23,0.0),(0.32,1.0),(0.44,1.0),(0.50,0.0),(1.0,0.0)]; LK=[(0.0,0.0),(0.31,0.0),(0.385,0.10),(0.46,0.0),(1.0,0.0)]; AK=[(0.0,0.0),(0.13,0.0),(0.42,1.0),(0.56,1.0),(0.93,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; h=_keys(HG,t); h1=_keys(H1,t); lf=_keys(LK,t); k=_keys(AK,t); reset(); rot('pelvis',R(58*h),'X'); move('pelvis',(0,Y0+0.01+0.15*h,0.790-0.145*h+0.055*h1+lf)); rot('neck',R(-26*h),'X'); _kb_legs(0.345,h1=h1,lift=lf)
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*10*k),'Y')
        upd(); sm=_shmid(); th=R(-20+(168+20)*k); a=Vector((0,-math.sin(th),-math.cos(th))); c=sm+a*0.545; g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            pl=Vector((sgn*1.0,0,0))+Vector((0,math.cos(th),-math.sin(th)))*0.55; q=c+Vector((sgn*0.043,0,0)); arm(s,sgn,q,pl,(0,math.cos(th),-math.sin(th)),sq=0.03,bar=(1,0,0)); f=(q-PB['fore1'+s].head).normalized(); g[s]=arm(s,sgn,q,pl,tuple(Vector((0,-f.z,f.y)).normalized()),sq=0.03,bar=(1,0,0))
        return dict(g=g,c=c,a=Vector((1,0,0)))
    def update(st_,p): place(db,st_['c'],st_['a'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('vs_cam',((2.80,Y0-2.05,1.40),(0.0,Y0-0.05,1.02),28))))
