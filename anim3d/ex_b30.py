# ex_b30.py — batch 30 (exec'd by ex_an.py after ex_b29.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def spider_curl():
    # Spider_Curl: chest and stomach on the angled (arm) side of a preacher bench at ~45 deg, arms hanging straight down, EZ bar in an
    # underhand grip; curl it up with the upper arms still and vertical, lower back
    OPT.setdefault('pronfix',1)
    activate(('short head of biceps brachii','long head of biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    update=_ez_bar(); built={}; EZD=math.radians(OPT.get('ezd',-28))
    def pose(p):
        e=smooth(p); _prone_incline(built,TH=R(OPT.get('sp_th',45))); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1)); d=Vector((0,-1,0))
        th=R(OPT.get('sc_t0',18)+OPT.get('sc_rng',112)*e)      # 18 deg at the bottom: never a straight arm (RULES)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((-sgn*0.02,0,-lu))
            f=(d*math.sin(th)-ZU*math.cos(th)).normalized(); pd=(d*math.cos(th)+ZU*math.sin(th)).normalized()
            bx=Matrix.Rotation(-sgn*EZD,3,f)@Vector((1,0,0))
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.0,bend=d,bar=bx,curl=CURL_RING)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('spc_cam',((2.45,Y0-1.65,1.35),(0.0,Y0+0.05,0.70),40))))

@ex
def reverse_bb_preacher_curl():
    # Reverse_Barbell_Preacher_Curls: upper arms on a preacher pad, EZ bar in a shoulder-width overhand (palms down) grip; curl it up
    # to shoulder height with the upper arms on the pad, lower back
    OPT.setdefault('pronfix',1); OPT.setdefault('pc_ezd',-12)      # overhand on an EZ bar: the hands sit on the flatter middle part
    activate(('brachioradialis','brachialis'),('biceps brachii','extensor carpi radialis'))
    d=EXS['preacher_curl'](); base=d['pose']
    def pose(p):
        st_=base(p)      # preacher geometry (pad, upper arms down the pad); redo the arms with the palms down
        e=smooth(p); th=R(OPT.get('pc_t0',14)+OPT.get('pc_rng',112)*e); U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized(); g={}
        EZD=math.radians(OPT.get('pc_ezd',-12))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.10,0,0))).normalized(); E_=sh+u*PB['upper'+s].bone.length
            f=U*math.cos(th)+V*math.sin(th); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length
            bx=Matrix.Rotation(sgn*EZD,3,f)@Vector((1,0,0)); pd=-(V*math.cos(th)-U*math.sin(th)); mid_=(sh+E_+f*lf_)/2      # palm away from the curl (overhand)
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,pd,sq=0.0,bar=bx,curl=CURL_RING)
        st_['g']=g; return st_
    d['pose']=pose; return d

def _wrist_curl(up,cab=False):
    """sitting on a bench end, forearms along the thighs, wrists just past the knees; only the hands move (up: palms up; cable: a
    straight bar on a low pulley in front instead of a barbell)"""
    OPT.setdefault('pronfix',1)
    if up: activate(('flexor carpi','palmaris longus','flexor digitorum superficialis'),('flexor digitorum profundus','flexor pollicis longus'))
    else: activate(('extensor carpi radialis','extensor carpi ulnaris','extensor digitorum right','extensor digitorum left'),('brachioradialis','extensor indicis'))
    BT=0.42; YH=Y0; bench_x(0,YH+0.12,BT,1.00,0.30)
    if cab:
        st,pp=_low_stack(YH-OPT.get('wc_ty',1.15),1); cbar=cyl('cbar',(-0.28,0,0),(0.28,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1)); cu=_cable_upd(st,pp,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
        def update(st_,p):
            g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); setcyl(cbar,c-ax*0.28,c+ax*0.28); cu(st_,p)
    else:
        bb=barbell(0.12,0.62,1); update=upd_bar(bb)
    def body():
        reset(); move('pelvis',(0,YH+0.06,BT+0.12)); spine(OPT.get('wc_lean',38)); rot('neck',R(-18),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.22,YH-OPT.get('wc_fy',0.30),0.068),(sgn*0.25,-0.4,1),(sgn*0.12,-0.93,-0.36))
    def pose(p):
        e=smooth(p); body(); g={}; lu,lf=_arm_len()
        a=R(OPT.get('wc_a0',-45)+OPT.get('wc_rng',85)*e)      # hand angle at the wrist: lowered (bar down past the knees) -> curled up
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); kn=PB['shin'+s].head.copy(); td=(kn-hip).normalized(); up_=Vector((0,0,1)); up_=(up_-up_.dot(td)*td).normalized()
            W=kn+td*OPT.get('wc_over',0.02)+up_*OPT.get('wc_up',0.055)+Vector((-sgn*0.02,0,0))      # wrist resting on the knee
            E_=W-td*lf+up_*0.01      # forearm lies along the thigh top
            pdir=up_ if up else -up_
            _pin_arm(s,sgn,E_,(W-E_).normalized(),lf,pdir,sq=0.0,bar=(1,0,0),curl=CURL_RING)
            ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); ax=ka*sgn      # wrist hinge axis
            rot('hand'+s,(a if up else -a)*(-1),ax); upd(); g[s]=grip(s)
        return dict(g=g)
    return dict(F=0.0 if not cab else -0.005,pose=pose,update=update,cam=tuple(OPT.get('wc_cam',((1.45,YH-1.95,1.10),(0.0,YH-0.40,0.62),48) if not cab else ((2.25,YH-2.05,1.15),(0.0,YH-0.55,0.55),40))))

@ex
def seated_palms_up_wrist_curl():
    # Seated_Palm-Up_Barbell_Wrist_Curl: forearms on the thighs, the backs of the wrists over the knees, palms up, shoulder-width grip;
    # lower the bar as far as possible, then curl it up by flexing the wrists only
    return _wrist_curl(True)

@ex
def seated_palms_down_wrist_curl():
    # Seated_Palms-Down_Barbell_Wrist_Curl: forearms on the thighs, palms down, the fronts of the wrists over the knees; lower the bar,
    # then raise it by extending the wrists only
    return _wrist_curl(False)

@ex
def push_press():
    # Push_Press: barbell racked on the front of the shoulders; a short dip of the knees, then drive with the legs and press the bar to
    # locked arms overhead, lower back to the shoulders
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid','triceps brachii'),('rectus femoris','vastus','gluteus maximus','descending part of&trapezius','serratus anterior'))
    bb=barbell(0.20,1.0,1)
    def pose(p):
        e=smooth(p); dip=math.sin(math.pi*min(1.0,p/0.45))*(1.0 if p<0.45 else 0.0)      # dip and drive in the first part of the lift
        reset(); move('pelvis',(0,Y0+0.01*dip,ZH-OPT.get('pp_dip',0.075)*dip)); stand_legs(wx=0.15); sm=_shmid()
        k=smooth(max(0.0,min(1.0,(p-0.18)/0.82)))      # the bar starts to move with the drive
        P0=Vector((0,sm.y-0.17,sm.z+0.10)); P1=Vector((0,sm.y-0.19,sm.z+0.38)); P2=Vector((0,sm.y-0.015,sm.z+OPT.get('pp_top',0.555)))
        c=P0*(1-k)**2+P1*2*k*(1-k)+P2*k*k
        rot('neck',R(10*math.sin(math.pi*min(1,k*1.4))),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.27,0,0)),Vector((sgn*0.45,-1.0,-0.7)).lerp(Vector((sgn*1.0,0.1,-0.3)),k),(0,-1,0.3),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('pp_cam',((2.35,Y0-2.85,1.45),(0.0,Y0,1.15),40))))

@ex
def floor_press():
    # Floor_Press: lying on the floor, knees bent, barbell over the chest at shoulder width; lower it toward the lower chest with the
    # elbows tucked until the upper arms touch the floor, press back to straight arms
    OPT.setdefault('pronfix',1)
    YH=Y0; PZ=0.142; floor_mat(YH+0.20); bb=barbell()
    activate(('triceps brachii',),('sternocostal head of pectoralis major','clavicular head of pectoralis major','clavicular part of&deltoid','anconeus'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(6),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,hip.y-0.42,0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        sm=_shmid(); lu,lf=_arm_len(); W=OPT.get('fl_w',0.26)
        lo=Vector((0,sm.y-OPT.get('fl_y0',0.15),OPT.get('fl_z0',0.36))); hi=Vector((0,sm.y-0.07,sm.z+OPT.get('fl_top',0.53))); c=lo.lerp(hi,e)      # p=0: upper arms on the floor
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*W,0,0)),(sgn*0.55,-0.6,-1.0),(0,-1,0.15),sq=0.04,bar=(1,0,0))      # elbows tucked ~45 deg
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('fl_cam',((2.35,YH-1.45,1.25),(0.0,YH+0.15,0.30),42))))

@ex
def seated_good_morning():
    # Seated_Good_Mornings: sitting on a box, feet wide, barbell across the back of the shoulders, back arched and flat; bend forward
    # from the hips with the back straight until the torso is near the thighs, come back up
    OPT.setdefault('devmax',50)
    activate(ERECT+('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','quadratus lumborum'),through=ERECT)
    BT=OPT.get('gm_bt',0.46); YH=Y0; box('gbox',(0,YH+OPT.get('gm_by',0.10),(BT-0.02)/2),(0.46,OPT.get('gm_bd',0.28),BT-0.02),PAD); bb=barbell()      # short box under the glutes only: a deep one cut 5 cm into the hamstrings
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2+OPT.get('gm_hip',52)*e),'X'); move('pelvis',(0,YH+0.02,BT+0.12)); spine(-3*(1-e)); rot('neck',R(-10-14*e),'X')      # hinge at the hips, the spine stays flat
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('gm_fx',0.34),YH-0.40,0.068),(sgn*0.45,-0.6,1.0),(sgn*0.22,-0.90,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('gm_cam',((2.75,Y0-1.35,1.25),(0.0,Y0-0.05,0.80),38))))

@ex
def alternating_cable_shoulder_press():
    # Alternating_Cable_Shoulder_Press: standing between two low pulleys, handles at shoulder height, palms forward; press one handle
    # straight overhead and lower it, then the other (cycle: left p 0..0.5, right 0.5..1)
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    YH=Y0+0.02; st,pp=_low_towers(YH+0.02,OPT.get('ac_xp',1.00))
    def pose(p):
        reset(); stand_legs(wx=0.17); spine(2); g={}
        kL=0.5-0.5*math.cos(4*math.pi*p) if p<0.5 else 0.0; kR=0.5-0.5*math.cos(4*math.pi*(p-0.5)) if p>=0.5 else 0.0
        for sgn,s,k in ((1,'L',kL),(-1,'R',kR)):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*OPT.get('ac_lx',0.32),sh.y-0.05,sh.z+0.06)); hi=Vector((sgn*0.18,sh.y-0.03,sh.z+OPT.get('ac_top',0.54)))
            g[s]=arm(s,sgn,lo.lerp(hi,k),(sgn*1.0,0.15,-0.6),(0,-1,0.1))
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=tuple(OPT.get('ac_cam',((1.45,YH-3.05,1.45),(0.0,YH,1.15),40))))

@ex
def cable_chest_press():
    # Cable_Chest_Press: seated on an upright bench with the back supported, between two towers with the pulleys at chest height;
    # upper arms about 45 deg from the torso, elbows bent ~90; press the handles forward together until the arms are straight, return
    OPT.setdefault('pronfix',1)
    activate(('sternocostal head of pectoralis major','clavicular head of pectoralis major'),('triceps brachii','clavicular part of&deltoid','serratus anterior'))
    YH=Y0; ST=0.45; PZ=ST+0.13; _military_bench(YH,ST,OPT.get('cc_bz',1.22))      # full backrest: the upright bench of the instructions
    ZP=OPT.get('cc_zp',1.04); st={}; pp={}
    for sx in (1,-1): st[sx],pp[sx]=_side_tower(sx,YH+0.30,ZP)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,PZ)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.22,YH-0.46,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.30,sh.y-OPT.get('cc_y0',0.21),sh.z-0.10)); hi=Vector((sgn*0.12,sh.y-OPT.get('cc_reach',0.52),sh.z-0.04))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.6,-0.4),(0,1,0),sq=0.04)      # palms down-in, elbows back at the start
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=tuple(OPT.get('cc_cam',((2.35,Y0-2.55,1.40),(0.0,Y0+0.05,0.90),40))))

@ex
def cable_rope_rear_delt_row():
    # Cable_Rope_Rear-Delt_Rows: sitting at a low-row station, feet on the plate, knees slightly bent, rope in an overhand grip with the
    # arms straight out in front at shoulder height and the elbows flared; pull the rope toward the face with the elbows high and wide
    OPT.setdefault('pronfix',1)
    activate(('scapular spinal part of deltoid','rhomboid','transverse part of&trapezius'),('infraspinatus','teres minor','acromial part of deltoid','biceps brachii'))
    BT=0.40; YH=Y0+0.05; flat_bench(YH+0.45,BT,L=1.10); ty=YH-1.10; st=Stack(ty,0.0,1.6); PP=Vector((0,ty+0.13,OPT.get('rr_pz',0.95)))
    pulley(tuple(PP)); box('fplate',(0,YH-OPT.get('rr_fy',0.68),0.20),(0.50,0.06,0.40),STEEL,(R(-15),0,0)); rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,BT+0.12)); spine(2); rot('neck',R(-4),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,YH-0.52,0.30),(sgn*0.3,-0.4,1.0),(sgn*0.05,-0.40,0.92))      # feet on the plate, knees soft
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.07,sh.y-OPT.get('rr_reach',0.55),sh.z-0.02)); hi=Vector((sgn*0.17,sh.y-0.20,sh.z+0.08))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.3,0.6),(0,1,-0.2),sq=0.04,tw=R(OPT.get('rr_tw',150)))      # overhand, elbows high and wide
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(PP-m).normalized()*OPT.get('rr_knot',0.22)
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(rp[s],g[s]+(g[s]-kn).normalized()*0.04,kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.8))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rr_cam',((2.55,YH-1.35,1.35),(0.0,YH-0.45,0.80),40))))
