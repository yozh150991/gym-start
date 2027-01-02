# ex_b33.py — batch 33 (app партія 34; exec'd by ex_an.py after ex_b32.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _arm_pad_machine(ext):
    """seated arm machine: upper arms forward-down on a pad, a lever turns about the elbow line; ext=False: biceps curl (underhand
    handle bar), ext=True: triceps extension (neutral handles, from bent to straight)"""
    OPT.setdefault('pronfix',1)
    PZ=0.60; YH=Y0
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    A=R(OPT.get('am_a',26)); U=Vector((0,-math.cos(A),-math.sin(A))); V=Vector((0,-math.sin(A),math.cos(A)))      # upper arm forward-down on the pad; V square to it, up
    XL=OPT.get('am_xl',0.34); built={}
    if ext: hd={s:cyl('amh'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}
    else: hb=cyl('amhb',(0,0,0),(0.1,0,0),RB,KNURL)
    lv={s:beam('amlv'+s,(0,0,0),(0,0,1),0.035,STEEL) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(OPT.get('am_lean',6)); rot('neck',R(-8),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        if ext: th=R(OPT.get('am_t1',122)-OPT.get('am_rng',100)*e)      # bent -> straight (22 deg left: RULES min bend)
        else: th=R(OPT.get('am_t0',18)+OPT.get('am_rng',108)*e)
        g={}; els={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.10,0,0))).normalized(); E_=sh+u*PB['upper'+s].bone.length
            f=U*math.cos(th)+V*math.sin(th); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; mid_=(sh+E_+f*lf_)/2
            if ext: g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,Vector((-sgn,0,0)),sq=0.0)      # palms facing on upright handles
            else: g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,V*math.cos(th)-U*math.sin(th),sq=0.0,bar=(1,0,0),curl=CURL_RING)
            els[s]=E_
        if 'pad' not in built:
            m=(els['L']+els['R'])/2; nd=-V; c=m-U*0.08+nd*OPT.get('am_pad',0.085)
            box('ampad',tuple(c),(0.52,0.07,0.34),PAD,(-(math.pi/2-A),0,0))
            for sx in (1,-1):
                box('ampost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('amfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL); box('amstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)
                cyl('amcam',(sx*(XL+0.02),m.y,m.z),(sx*(XL+0.07),m.y,m.z),0.09,STEEL); box('ammpost',(sx*(XL+0.05),m.y-0.02,(m.z-0.09)/2),(0.05,0.05,m.z-0.09),STEEL)
            built['m']=m
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=built['m']
        if ext:
            for sgn,s in ((1,'L'),(-1,'R')):
                gp=g[s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06)
                setbeam(lv[s],Vector((sgn*XL,m.y,m.z)),Vector((sgn*XL,gp.y,gp.z)));
        else:
            c=(g['L']+g['R'])/2; hL=Vector((XL,c.y,c.z)); hR=Vector((-XL,c.y,c.z)); setcyl(hb,hR,hL)
            for sgn,s,h in ((1,'L',hL),(-1,'R',hR)): setbeam(lv[s],Vector((sgn*XL,m.y,m.z)),h)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('am_cam',((2.45,YH-1.65,1.40),(0.0,YH-0.30,0.85),40))))

@ex
def machine_bicep_curl():
    # Machine_Bicep_Curl: seated at a biceps machine, backs of the upper arms on the pads, underhand grip on the handle; curl the forearms
    # up toward the shoulders, lower back without letting the weight rest
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    return _arm_pad_machine(False)

@ex
def machine_triceps_extension():
    # Machine_Triceps_Extension: seated at a triceps machine, upper arms on the pads, hands on the upright handles with the elbows bent;
    # extend the elbows pushing the forearms away from the shoulders, return
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    return _arm_pad_machine(True)

@ex
def dip_machine():
    # Dip_Machine: seated in a dip machine, back on the pad, handles beside the body, elbows tucked and bent ~90 deg; press the handles
    # down until the arms are nearly straight, return
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('sternocostal head of pectoralis major','clavicular part of&deltoid','anconeus'))
    F=ZH-0.445; seat_back(F); st=Stack(Y0+0.92,F,1.85)
    PV={sgn:Vector((sgn*0.30,Y0+0.50,ZH+0.30)) for sgn in (1,-1)}
    for sgn in (1,-1): box('dmpost',(sgn*0.30,Y0+0.50,(F+ZH+0.30)/2),(0.06,0.06,ZH+0.30-F),STEEL)
    hd={s:cyl('dmh'+s,(0,0,0),(0,0,0.14),RB,PAD) for s in 'LR'}; lv={s:beam('dmlv'+s,(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); spine(-2); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy()
            hi=sh+Vector((sgn*0.06,OPT.get('dm_y0',-0.10),-0.27)); lo=sh+Vector((sgn*0.08,OPT.get('dm_y1',-0.04),-OPT.get('dm_lo',0.565)))
            g[s]=arm(s,sgn,hi.lerp(lo,e),(sgn*0.25,1.0,-0.1),(-sgn,0,0),sq=0.04)      # elbows back by the sides, palms in
        sit(F); return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.y<0 else -ka; setcyl(hd[s],gp-ka*0.07,gp+ka*0.07)
            setbeam(lv[s],gp-ka*0.07,PV[sgn])
        st.set(0.30*smooth(p))
    return dict(F=F,pose=pose,update=update,cam=tuple(OPT.get('dm_cam',((2.35,Y0-2.55,F+1.55),(0.0,Y0+0.05,F+0.95),48))))

@ex
def natural_glute_ham_raise():
    # Natural_Glute_Ham_Raise: kneeling on a pad with the ankles locked under a roller, torso upright; lower the body forward as one
    # line by straightening the knees under control until it is nearly horizontal, curl back up with the hamstrings
    activate(('long head of biceps femoris','short head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'))
    floor_mat(Y0+0.05); box('ghpad',(0,Y0+0.02,0.03),(0.46,0.40,0.06),PAD)
    cyl('ghroll',(-0.20,Y0+OPT.get('gh_ry',0.34),OPT.get('gh_rz',0.205)),(0.20,Y0+OPT.get('gh_ry',0.34),OPT.get('gh_rz',0.205)),0.05,PAD)
    for sx in (1,-1): box('ghpost',(sx*0.24,Y0+0.34,0.10),(0.05,0.05,0.20),STEEL); box('ghbase',(sx*0.24,Y0+0.25,0.02),(0.06,0.50,0.04),STEEL)
    KZ=OPT.get('gh_kz',0.115); KY=Y0+OPT.get('gh_ky',0.0)
    def pose(p):
        e=smooth(p); th=R(OPT.get('gh_rng',62)*e); lt=PB['thighL'].bone.length
        reset(); rot('pelvis',R(OPT.get('gh_hip',4))+th,'X'); move('pelvis',(0,KY-lt*math.sin(th),KZ+lt*math.cos(th))); rot('neck',R(-4-10*e),'X')      # the body turns as one line about the knees
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0+0.36,OPT.get('kn_az',0.085)),(0,-1,-1.2),(0,0.97,-0.25)); aim('toe'+s,(0,1,0.0))
        Tc=tf('chest').to_3x3(); fw=(Tc@Vector((0,-1,0))).normalized(); up=(Tc@Vector((0,0,1))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+fw*OPT.get('gh_hf',0.30)-up*0.18+Vector((sgn*0.02,0,0))
            arm(s,sgn,w,Tc@Vector((sgn*0.6,0.4,-0.6)),fw*(-1),curl=FLAT,grab=False); flat_hand(s,up)      # hands up in front of the chest, ready to catch
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('gh_cam',((2.55,Y0-1.45,1.10),(0.0,Y0-0.20,0.55),40))))

@ex
def cable_seated_crunch():
    # Cable_Seated_Crunch: sitting on the end of a flat bench with the back to a high pulley, rope held at the shoulders; keeping the hips
    # still, curl the torso forward at the waist bringing the elbows toward the thighs, return
    activate(('rectus abdominis',),('external oblique',))
    BT=0.44; YH=Y0; flat_bench(YH+0.52,BT,L=1.10)
    ty=YH+OPT.get('sc_ty',1.25); H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.20,OPT.get('sc_pz',2.05))); pulley(tuple(PP)); beam('hiarm',(0,ty,PP.z+0.075),(0,ty-0.20,PP.z+0.075),0.05,STEEL)
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,YH,BT+0.12)); rot('pelvis',R(4),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.20,YH-0.42,0.068),(sgn*0.25,-1,0.4),(sgn*0.08,-0.93,-0.36))
        spine(OPT.get('sc_t0',-4)+OPT.get('sc_rng',50)*e,(0.0,0.34,0.34,0.32)); rot('neck',R(8+12*e),'X'); g={}
        Th=tf('head').to_3x3(); hup=(Th@Vector((0,0,1))).normalized(); hfw=(Th@Vector((0,-1,0))).normalized(); hcen=PB['head'].head+hup*0.09
        Tc=tf('chest').to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):      # rope ends held beside the head at the shoulders (cable_crunch grip)
            w=hcen+Vector((sgn*OPT.get('sc_x',0.145),0,0))+hfw*0.03-hup*OPT.get('sc_dn',0.06)
            g[s]=arm(s,sgn,w,Tc@Vector((sgn*0.6,0.2,-1.0)),Vector((-sgn,0,0)),sq=0.04)
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(PP-m).normalized()*OPT.get('sc_knot',0.40)
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(rp[s],g[s]+(g[s]-kn).normalized()*0.04,kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sc_cam',((2.55,YH-1.15,1.35),(0.0,YH+0.15,0.85),40))))

@ex
def weighted_sissy_squat():
    # Weighted_Sissy_Squat: standing on the balls of the feet, one hand on a rack upright, a plate held to the chest with the other; bend
    # the knees pushing them and the hips forward while the body leans back in one line from the knees, until thighs and shins are near
    # 90 deg, rise back up
    activate(('rectus femoris','vastus'),('tibialis anterior','rectus abdominis'))
    SX=OPT.get('ss_px',0.42); SY=Y0-OPT.get('ss_py',0.24); box('ssupr',(SX,SY,1.10),(0.06,0.06,2.20),STEEL); box('ssbase',(SX,SY,0.03),(0.12,0.70,0.06),STEEL)      # upright in front on the left
    pl=cyl('ssplate',(0,0,0),(0,0,0.03),0.165,PLATE if 'PLATE' in globals() else DBH)
    BY=Y0-OPT.get('ss_by',0.12)      # balls of the feet
    def pose(p):
        e=smooth(p); a=R(OPT.get('ss_a0',8)+OPT.get('ss_a',52)*e); c=R(OPT.get('ss_c',36)*e); hf=R(OPT.get('ss_hf',8)+OPT.get('ss_heel',28)*e)      # a: shins forward, c: body line back, hf: heel lift
        ls=PB['shinL'].bone.length; lt=PB['thighL'].bone.length; lf=PB['footL'].bone.length
        ank=Vector((0,BY+lf*math.cos(hf),OPT.get('ss_bz',0.05)+lf*math.sin(hf))); kn=ank+Vector((0,-math.sin(a),math.cos(a)))*ls; hp=kn+Vector((0,math.sin(c),math.cos(c)))*lt
        reset(); rot('pelvis',-c,'X'); move('pelvis',(0,hp.y,hp.z)); rot('neck',R(10*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,ank.y,ank.z),(sgn*0.15,-1,0.2),(sgn*0.06,-math.cos(hf),-math.sin(hf))); aim('toe'+s,(sgn*0.05,-1,0.02))
        Tc=tf('chest').to_3x3(); fw=(Tc@Vector((0,-1,0))).normalized(); up=(Tc@Vector((0,0,1))).normalized()
        sm=_shmid(); cc=sm-up*OPT.get('ss_pd',0.14)+fw*OPT.get('ss_pf',0.20)      # plate flat on the sternum
        arm('L',1,Vector((SX,SY,OPT.get('ss_hz',1.15))),(1.0,0.4,-0.6),(-1,-0.25,0),sq=0.03,bar=(0,0,1))      # left hand round the upright, thumb up, palm facing in (hammer grip)
        arm('R',-1,cc+Vector((-OPT.get('ss_rim',0.175),0,0)),(-1.0,0.3,-0.6),(1,0,0),sq=0.03,bar=up)      # right hand gripping the plate rim
        return dict(cc=cc,fw=fw)
    def update(st_,p): setcyl(pl,st_['cc']-st_['fw']*0.015,st_['cc']+st_['fw']*0.015)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ss_cam',((-2.45,Y0-1.95,1.25),(0.0,Y0+0.05,0.90),40))))

def _kb_upd(kbs):
    def update(st_,p):
        for s,kb in kbs.items():
            gp=st_['g'][s]; ka,u_,w_=hand_frame(s); _place_axes(kb,gp-w_*OPT.get('kt_bo',0.135)-u_*0.04,ka,w_)      # bell on the back of the forearm, handle in the palm
    return update

@ex
def two_arm_kb_military_press():
    # Two-Arm_Kettlebell_Military_Press: two bells in the rack, palms forward; press both up and a little out to locked arms overhead,
    # lower back to the rack
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('tk_top',0.565)      # free humeral roll flipped the forearm (twist 91 -> -30 -> 172) on the way up: hinge roll + a soft lockout keep it at ~75
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    kbs={s:kettlebell(0.075) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(2); Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); rack=_kb_rack(sgn,s,sh,T3); top=sh+Vector((sgn*OPT.get('tk_out',0.09),0.02,OPT.get('tk_top',0.59)))
            w=rack.lerp(top,e); pd=(T3@Vector((-sgn,0,0))).lerp(Vector((-sgn*OPT.get('kb_pin',0.2),-1,0)),e)
            pole=(T3@Vector((sgn*0.25,-0.3,-1.0))).lerp(Vector((sgn*1.0,0.2,0.0)),e)
            g[s]=arm(s,sgn,w,pole,pd,sq=0.03)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kbs),cam=tuple(OPT.get('tk_cam',((2.40,Y0-2.30,1.45),(0.0,Y0+0.0,1.05),36))))

@ex
def one_arm_kb_push_press():
    # One-Arm_Kettlebell_Push_Press: one bell in the rack on the left, palm forward; dip the knees with the torso upright, drive up and use
    # the leg drive to press the bell to a locked arm overhead, lower back to the rack; the free hand out to the side for balance
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('kp_top',0.565)      # free humeral roll flipped the forearm (twist 91 -> -30 -> 172) on the way up: hinge roll + a soft lockout keep it at ~75
    activate(('clavicular part of&deltoid','acromial part of&deltoid','triceps brachii'),('rectus femoris','vastus','gluteus maximus','descending part of&trapezius','serratus anterior'))
    kbs={'L':kettlebell(0.075)}
    def pose(p):
        dip=math.sin(math.pi*min(1.0,p/0.45))*(1.0 if p<0.45 else 0.0)
        reset(); move('pelvis',(0,Y0+0.01*dip,ZH-OPT.get('kp_dip',0.075)*dip)); stand_legs(wx=0.15); spine(2)
        k=smooth(max(0.0,min(1.0,(p-0.18)/0.82))); Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        sh=PB['upperL'].head.copy(); rack=_kb_rack(1,'L',sh,T3); top=sh+Vector((0.05,0.02,OPT.get('kp_top',0.585)))
        w=rack.lerp(top,k); pd=(T3@Vector((-1,0,0))).lerp(Vector((-OPT.get('kb_pin',0.2),-1,0)),k); pole=(T3@Vector((0.25,-0.3,-1.0))).lerp(Vector((1.0,0.2,0.0)),k)
        g['L']=arm('L',1,w,pole,pd,sq=0.03)
        shR=PB['upperR'].head.copy(); arm('R',-1,shR+Vector((-0.45,-0.05,-0.30)),(-0.3,1,0),(0,0,-1),curl=FLAT,grab=False); flat_hand('R',(-1,0,-0.3))      # free arm out to the side
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kbs),cam=tuple(OPT.get('kp_cam',((2.40,Y0-2.30,1.45),(0.0,Y0+0.0,1.05),36))))

@ex
def kb_seated_press():
    # Kettlebell_Seated_Press: sitting on the floor with the legs spread straight, torso upright, a bell in the left rack; press it up and a
    # little out to a locked arm, lower back to the shoulder; the right hand rests on the right thigh
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('ks_top',0.565)      # free humeral roll flipped the forearm (twist 91 -> -30 -> 172) on the way up: hinge roll + a soft lockout keep it at ~75
    activate(('clavicular part of&deltoid','acromial part of&deltoid','triceps brachii'),('descending part of&trapezius','serratus anterior','external oblique','longissimus'))
    floor_mat(Y0-0.30); kbs={'L':kettlebell(0.075)}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0,OPT.get('ks_pz',0.135))); rot('pelvis',R(-4),'X'); spine(2)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('ks_fx',0.42),Y0-0.80,0.075),(sgn*0.2,-0.1,1.0),(sgn*0.12,-0.20,0.97))      # legs straight and spread, toes up
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        sh=PB['upperL'].head.copy(); rack=_kb_rack(1,'L',sh,T3); top=sh+Vector((OPT.get('ks_out',0.09),0.02,OPT.get('ks_top',0.59)))
        w=rack.lerp(top,e); pd=(T3@Vector((-1,0,0))).lerp(Vector((-OPT.get('kb_pin',0.2),-1,0)),e); pole=(T3@Vector((0.25,-0.3,-1.0))).lerp(Vector((1.0,0.2,0.0)),e)
        g['L']=arm('L',1,w,pole,pd,sq=0.03)
        kn=PB['shinR'].head.copy(); hip=PB['thighR'].head.copy(); arm('R',-1,hip.lerp(kn,0.55)+Vector((0,0,OPT.get('ks_hz',0.145))),(-1,0.3,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand('R',(-0.3,-1,0))      # palm on the right thigh
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kbs),cam=tuple(OPT.get('ks_cam',((2.35,Y0-1.75,1.10),(0.0,Y0-0.15,0.65),40))))

@ex
def alternating_kb_floor_press():
    # Alternating_Floor_Press: lying on the floor, knees bent, two bells pressed up over the chest, palms forward; lower one bell to the
    # chest (upper arm to the floor) while the other stays up, press it back up, then the other side (cycle: left p 0..0.5, right 0.5..1)
    OPT.setdefault('pronfix',1)
    YH=Y0; PZ=0.142; floor_mat(YH+0.20); kbs={s:kettlebell(0.075) for s in 'LR'}
    activate(('sternocostal head of pectoralis major','clavicular head of pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus','serratus anterior'))
    def pose(p):
        t=p%1.0; supine(PZ,YH); rot('neck',R(6),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,hip.y-0.42,0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        sm=_shmid()
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            q=t-ph; dn=(1-math.cos(2*math.pi*q/0.5))/2 if 0<=q<0.5 else 0.0      # down and up within its half of the cycle
            sh=PB['upper'+s].head.copy(); top=Vector((sgn*0.17,sm.y-0.06,sm.z+OPT.get('kf_top',0.50))); lo=Vector((sgn*OPT.get('kf_lx',0.27),sm.y-0.14,OPT.get('kf_lo',0.37)))
            g[s]=arm(s,sgn,top.lerp(lo,dn),(sgn*0.55,-0.6,-1.0),(0,-0.3,1),sq=0.03)      # elbows ~45 deg from the body, palms toward the feet
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kbs),cam=tuple(OPT.get('kf_cam',((2.35,YH-1.45,1.25),(0.0,YH+0.15,0.30),42))))
