# ex_b13.py — batch 13 (exec'd by ex_an.py after ex_b12.py; shares its globals: _bis, _chord, _arm_len, _flat_palm, _skin_co, _rest_z, _ez_parts, _ez_update)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def decline_push_up():
    # Push-Ups_With_Feet_Elevated: toes on a flat bench, hands on the floor well outside the shoulders, body straight;
    # lower the chest almost to the floor and press back up
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.10)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','triceps brachii','serratus anterior','rectus abdominis'))
    BT=0.42; TY=Y0+0.70; bench_x(0,TY+0.06,BT); C_={}
    HX=OPT.get('dp_x',0.33)
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-10),'X'); rot('head',R(-4),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,BT+0.012-toe.z)))
        return _shmid().z
    lo,hi=OPT.get('dp_lo',0.21),OPT.get('dp_hi',0.50)
    def pose(p):
        e=smooth(p)
        if 'HY' not in C_: _bisect(body,R(70),R(125),hi); C_['HY']=_shmid().y-0.02
        _bisect(body,R(70),R(125),lo+(hi-lo)*(1-e))
        for sgn,s in ((1,'L'),(-1,'R')):
            _flat_palm(s,sgn,Vector((sgn*HX,C_['HY'],0.06)),Vector((sgn*0.12,-1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-0.012-OPT.get('pu_lift',0.022),(sgn*1.0,0.45,0.35),(0,1,0),bar=(1,0,0))      # palms on the mat (were 18 mm under the floor)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,Y0-1.95,1.20),(0.0,Y0+0.25,0.32),44))

def _neutral_press(PZ,YH,ang,bot,top,wb,wt,pole_b,pole_t,p):
    """lying or inclined dumbbell press with a neutral grip (palms facing each other)"""
    if ang==0: supine(PZ,YH)
    else: reset(); rot('pelvis',R(-90+ang),'X'); move('pelvis',(0,YH,PZ))
    rot('neck',R(4 if ang==0 else -6),'X'); feet_floor(YH,0.44 if ang==0 else 0.40)
    e=smooth(p); Tc=tf('chest'); shL,shR=shoulders(); sm=(shL+shR)/2
    c=(Tc@Vector(bot)).lerp(sm+Vector(top),e); g={}
    for sgn,s in ((1,'L'),(-1,'R')):
        w=wb+(wt-wb)*e; pole=Vector(pole_b).lerp(Vector(pole_t),e)
        g[s]=arm(s,sgn,c+Vector((sgn*w,0,0)),(sgn*pole.x,pole.y,pole.z),(-sgn,0,0),sq=0.05)
    return dict(g=g)

@ex
def db_neutral_bench():
    # Dumbbell_Bench_Press_with_Neutral_Grip: flat bench, palms facing each other, elbows a little closer to the body; lower the
    # dumbbells beside the chest and press to straight arms
    OPT.setdefault('pronfix',1)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(*BENCH_ACT); dbs={s:dumbbell() for s in 'LR'}
    def pose(p): return _neutral_press(PZ,YH,0,(0,-0.23-0.075,1.17),(0,0.0,0.53),OPT.get('nb_wb',0.26),0.16,(0.6,-0.5,-0.6),(0.7,-0.3,-0.2),p)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

@ex
def db_incline_neutral():
    # Hammer_Grip_Incline_DB_Bench_Press: 30 deg incline bench, palms facing each other; press from the upper chest to straight arms
    OPT.setdefault('pronfix',1)
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','triceps brachii','anconeus','serratus anterior'))
    dbs={s:dumbbell() for s in 'LR'}
    def pose(p): return _neutral_press(PZ,YH,30,(0,-0.236-0.075,1.25),(0,0.0,0.53),OPT.get('ni_wb',0.26),0.16,(0.6,-0.1,-0.85),(0.7,0.0,-0.4),p)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.55,YH-1.55,1.85),(0.0,YH+0.18,0.78),44))

@ex
def close_ez_curl():
    # Close-Grip_EZ_Bar_Curl: standing, hands close together on the inner bends of an EZ bar, elbows at the sides; curl to the chest
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    bb=barbell(0.15,0.62,1); ez=_ez_parts(bb); EZD=math.radians(OPT.get('cz_ezd',28))
    def pose(p):
        e=smooth(p); reset(); spine(4); stand_legs(); g={}
        lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.01,-OPT.get('cz_ey',0.07),-lu)); th=R(OPT.get('cz_t0',24)+OPT.get('cz_rng',104)*e)
            f=Vector((-sgn*OPT.get('cz_in',0.26),-math.sin(th),-math.cos(th))).normalized()      # forearms angled in to the close grip, direction from the elbow
            bx=Matrix.Rotation(sgn*EZD,3,f)@Vector((1,0,0))
            g[s]=arm(s,sgn,E_+f*(lf+OPT.get('cz_fist',0.062)),(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),bar=bx,curl=CURL_RING)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_ez_update(bb,ez),cam=((-2.45,Y0-2.55,1.45),(0.0,Y0-0.10,0.98),42))

@ex
def db_incline_row():
    # Dumbbell_Incline_Row: chest on an incline bench (about 40 deg), feet on the floor behind; arms hang straight down, row the
    # dumbbells up beside the pad with the elbows going back, palms facing in
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','teres major','rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','infraspinatus','teres minor'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    TH=R(OPT.get('ir_th',52)); YP=Y0+0.10; PZ=OPT.get('ir_pz',0.80); built={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',TH,'X'); move('pelvis',(0,YP,PZ)); rot('neck',R(-20),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,YP+OPT.get('ir_feet',0.30),0.068),(sgn*0.15,-1,0.1),(sgn*0.10,-0.93,-0.36))
        Tc=tf('chest'); Rc=Tc.to_3x3(); up=(Rc@Vector((0,0,1))).normalized(); fw=(Rc@Vector((0,-1,0))).normalized()
        if 'pad' not in built:      # the pad lies under the chest and belly, square to the torso
            c=Tc@Vector((0,-OPT.get('ir_cf',0.155),1.10))+fw*0.04-up*OPT.get('ir_pd',0.0); a=math.atan2(up.z,abs(up.y))
            box('ipad',tuple(c),(0.30,0.08,0.58),PAD,(math.pi/2-a,0,0))      # top end at the collarbones, the head clear above it (centred on the chest it ran into the face)
            low=c-up*0.14+fw*0.07; box('ipost',(0,low.y,low.z/2),(0.06,0.06,max(0.05,low.z)),STEEL); box('ibase',(0,low.y,0.03),(0.08,0.50,0.06),STEEL)
            hi_=c+up*0.14+fw*0.07; box('ipost2',(0,hi_.y,hi_.z/2),(0.06,0.06,hi_.z),STEEL); box('ibase2',(0,hi_.y,0.03),(0.50,0.08,0.06),STEEL)      # the rear base runs front to back between the feet (across, it went through them)
            built['pad']=c
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.22,sh.y-0.01,sh.z-0.575)); hi=Vector((sgn*0.25,sh.y+OPT.get('ir_hy',0.20),sh.z-OPT.get('ir_hz',0.20)))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*0.45,1.0,0.3),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,Y0-1.65,1.45),(0.0,Y0+0.10,0.70),40))

@ex
def leg_pull_in():
    # Leg_Pull-In: lying on the back, hands palms down beside the hips, legs straight just off the floor; bend the knees and pull
    # the thighs in until the knees are over the chest, then straighten back out
    OPT.setdefault('pronfix',1)
    YH=Y0; PZ=0.142; floor_mat(YH+0.10)
    activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','tensor fasciae latae'))
    lt=PB['thighL'].bone.length; ls=PB['shinL'].bone.length
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(10),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy()
            at=R(OPT.get('lp_a0',8)+(OPT.get('lp_a1',100)-OPT.get('lp_a0',8))*e); as_=R(OPT.get('lp_a0',8)*(1-e)+OPT.get('lp_s1',-12)*e)      # thigh angle above the floor, shin angle
            dt=Vector((0,-math.cos(at),math.sin(at))); ds=Vector((0,-math.cos(as_),math.sin(as_)))
            A=hip+Vector((sgn*0.02,0,0))+dt*lt+ds*ls*0.99
            leg(s,sgn,A,(sgn*0.15,0.3,1.0),(ds+Vector((0,-0.1,0.25))).normalized())
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.50,OPT.get('fh_z',0.05)),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))      # palms on the mat (were up to 18 mm under the floor)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.45,1.25),(0.0,YH-0.10,0.30),42))

@ex
def box_squat():
    # Box_Squat: back squat sitting back onto a box at parallel; pause on the box without relaxing, then stand up
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','long head of biceps femoris','longissimus','iliocostalis','soleus'),through=ERECT)
    bb=barbell(0.225,1.05,1); BH=OPT.get('bx_h',0.37)
    for sx in (1,-1):
        box('upr',(sx*0.62,Y0+0.62,0.90),(0.07,0.07,1.80),STEEL); box('hook',(sx*0.62,Y0+0.56,1.38),(0.07,0.07,0.05),STEEL); box('ubase',(sx*0.62,Y0+0.62,0.03),(0.12,0.80,0.06),STEEL)
    box('sbox',(0,Y0+OPT.get('bx_y',0.30),BH/2),(0.42,0.36,BH),GREY,None,0.012)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('bx_dz',0.31)*e; py=Y0+0.02+OPT.get('bx_dy',0.24)*e
        rot('pelvis',R(4+40*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-14*e),'X'); rot('head',R(-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.22,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,24),(sgn*0.32,-0.88,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,Y0-1.85,1.40),(0.0,Y0+0.12,0.85),40))

@ex
def rack_pull():
    # Rack_Pulls: the bar starts on the safety pins just below the knees; hips back, flat back, pull to lockout and lower back to the pins
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','longissimus','iliocostalis'),('adductor magnus','multifidus','descending part of&trapezius','latissimus dorsi','vastus'),through=ERECT)
    bb=barbell(0.225,1.05,1); E0=OPT.get('rk_e0',0.50); Z0=0.225*(1-E0)+0.73*E0
    BY=Y0-0.115*(1-E0)-0.165*E0; HB=Z0-0.225      # plates start on two blocks (rack uprights in front of the camera hid the lifter)
    for sx in (1,-1): box('rblock',(sx*0.93,BY,HB/2),(0.22,0.40,HB),GREY,None,0.01)
    def pose(p):
        e=E0+(1-E0)*smooth(p)      # deadlift kinematics from the pin height up
        pz=0.52+0.295*e; py=Y0+0.20*(1-e); reset(); zb=0.225*(1-e)+0.73*e
        rot('pelvis',math.acos(max(-1.0,min(1.0,(zb+OPT.get('rk_sd',0.555)-pz)/0.507))),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-28*(1-e)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,Y0-0.03,0.068),(sgn*0.10,-1,0.05),(sgn*0.10,-0.93,-0.36))
        z=zb; y=(Y0-0.115)*(1-e)+(Y0-0.165)*e-0.035*math.sin(math.pi*e)
        for s_ in 'LR':
            for b_,r_ in (('thigh',0.09),('shin',0.095)):
                a_=PB[b_+s_].head; t_=PB[b_+s_].tail
                if min(a_.z,t_.z)<=z<=max(a_.z,t_.z): k_=(z-a_.z)/(t_.z-a_.z+1e-9); y=min(y,a_.y+(t_.y-a_.y)*k_-r_-0.05)
        c=Vector((0,y,z)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.29,0,0)),(sgn*0.5,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.75,Y0-1.95,1.30),(0.0,Y0+0.05,0.75),36))

@ex
def smith_bench():
    # Smith_Machine_Bench_Press: flat bench under a Smith machine, grip wider than the shoulders; the bar runs straight down the rails
    # to the lower chest and back up
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(*BENCH_ACT); bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}
    st0={}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2
        if 'c' not in st0:      # rails stand over the lower chest: the bar moves on one vertical line
            st0['c']=Vector((0,sy-OPT.get('sb_y',0.10),PZ+0.170))
            for sx in (1,-1):
                for y in (-0.06,0.06): box('rail',(sx*0.66,st0['c'].y+y,1.10),(0.045,0.045,2.20),STEEL)
                box('rbase',(sx*0.66,st0['c'].y,0.03),(0.12,0.70,0.06),STEEL)
            box('top',(0,st0['c'].y,2.20),(1.45,0.18,0.07),STEEL)
        c=Vector((0,st0['c'].y,st0['c'].z+(sz+OPT.get('sb_top',0.52)-st0['c'].z)*e)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.36,0,0)),(sgn*0.9,-0.5,-0.45+0.3*e),(0,-1,0.15),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.45,1.75),(0.0,YH+0.18,0.75),44))

@ex
def db_one_arm_press():
    # Dumbbell_One-Arm_Shoulder_Press: standing, one dumbbell at shoulder height, palm forward; press it straight overhead while the
    # other hand rests on the waist and the torso stays upright
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior','external oblique'))
    db=dumbbell(0.05,0.065,0.07)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(2); fwd=Vector((0,1,0))
        rot('spine3',R(-2.5*e),fwd); rot('chest',R(-2.5*e),fwd)      # a slight lean away from the working arm as it goes up
        g={}; sh=PB['upperL'].head.copy()
        lo=Vector((sh.x+0.12,sh.y-0.08,sh.z+0.06)); hi=Vector((sh.x+0.02,sh.y-0.03,sh.z+OPT.get('op_top',0.56)))
        g['L']=arm('L',1,lo.lerp(hi,e),(1.0,0.15,-0.6),(0,-1,0.1),roll=OPT.get('op_roll',-40)*e)      # humeral external rotation overhead: the forearm turned 120 deg over the press without it
        TP=tf('pelvis'); w=TP@Vector((-0.175,Y0-0.035,0.985)); arm('R',-1,w,(-1.0,0.35,0.0),(1,0,0),grab=False); flat_hand('R',(0.15,-0.85,-0.5))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.05,Y0-2.75,1.45),(0.0,Y0,1.05),38))
