# ex_b12.py — batch 12 (exec'd by ex_an.py after ex_b11.py; shares its globals: _bis, _chord, _arm_len, _flat_palm)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md.

@ex
def db_squat():
    # Dumbbell_Squat: dumbbells hang at the sides (palms to the legs), feet shoulder width, toes a little out; squat to depth,
    # chest up; the bells stay outside the knees
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','soleus','longissimus','iliocostalis','descending part of&trapezius'),through=ERECT)
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('ds_dz',0.33)*e; py=Y0+0.02+0.15*e
        rot('pelvis',R(3+30*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-10*e),'X'); rot('neck',R(-16*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.19,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,22),(sgn*0.35,-0.87,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # arms hang straight down; the bells move out a little as the knees open
            sh=PB['upper'+s].head.copy(); dx_=sgn*(OPT.get('ds_x0',0.28)+OPT.get('ds_dx',0.08)*e); g[s]=arm(s,sgn,(dx_,sh.y+0.01,_hang_z(sh,dx_,sh.y+0.01)),(sgn*0.6,1.0,0.0),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.30,Y0-2.20,1.35),(0.0,Y0+0.05,0.80),38))

@ex
def sit_up():
    # Sit-Up: lying, knees bent, feet anchored, hands clasped behind the head; curl up until the torso and thighs form a V, lower back down
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',12)
    YH=Y0; PZ=0.142; floor_mat(YH+0.15)
    activate(('rectus abdominis',),('external oblique','internal oblique','iliacus','psoas','rectus femoris'))
    C_={}
    def pose(p):
        e=smooth(p); c=min(1.0,e/0.45); h=max(0.0,(e-0.25)/0.75)      # the spine curls first, then the hips flex
        supine(PZ,YH); upd(); H0=(PB['thighL'].head+PB['thighR'].head)/2
        if 'A' not in C_: C_['A']=H0.y-OPT.get('su_feet',0.40)
        supine(PZ,YH,OPT.get('su_hip',52)*h); upd(); H1=(PB['thighL'].head+PB['thighR'].head)/2
        P=PB['pelvis'].head.copy(); move('pelvis',P+(H0-H1)+Vector((0,0,OPT.get('su_rise',0.015)*h))); upd()      # torso turns about the hip joints
        for b,k in (('spine2',9),('spine3',12),('chest',10)): rot(b,R(k*c),'X')
        rot('neck',R(OPT.get('su_n0',26)+(20-OPT.get('su_n0',26))*c),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,C_['A'],0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        Th=tf('head'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # fingers interlaced behind the head, elbows out
            w=Th@Vector((sgn*0.055,OPT.get('su_hy',0.075),OPT.get('su_hz',1.55)))
            g[s]=arm(s,sgn,w,(Th.to_3x3()@Vector((sgn*1.0,-0.35,0.1))),Th.to_3x3()@Vector((-sgn*0.3,-1.0,0.0)),grab=False,tw=R(OPT.get('su_tw',172)))      # fixed: with the head resting higher the free twist sat at the -12 limit and flipped (-10 -> 172)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.30,1.25),(0.0,YH+0.12,0.40),40))

def _push_up_var(HX,pole,lo,hi,hd,act,cam,note,roll=0):
    """push-up on the floor with hands at +-HX; body straight from the toes, shoulder height lo..hi; palms flat (bar=(1,0,0))"""
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(*act)
    TY=Y0+0.62; C_={}
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('toe_z',0.046)-toe.z)))      # toe-tip bone 4.6 cm up: at 1.2 cm the toes sank 3.4 cm into the floor (FLOOR check)
        return _shmid().z
    def pose(p):
        e=smooth(p)
        if 'HY' not in C_: _bisect(body,R(45),R(89),hi); C_['HY']=_shmid().y-0.01
        _bisect(body,R(45),R(89),lo+(hi-lo)*(1-e))      # p=0 top (arms straight), p=1 chest near the floor
        for sgn,s in ((1,'L'),(-1,'R')):
            _flat_palm(s,sgn,Vector((sgn*HX,C_['HY'],0.06)),Vector((sgn*hd,-1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-0.012-OPT.get('pu_lift',0.022),(sgn*pole[0],pole[1],pole[2]),(0,1,0),bar=(1,0,0),roll=roll)      # palm skin sits ~2 cm under the sampled palm points: hands were 18 mm under the floor
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=cam)

@ex
def push_up_wide():
    # Push-Up_Wide: hands well outside the shoulders, elbows out; lower the chest toward the floor with a straight body
    return _push_up_var(OPT.get('pw_x',0.36),(1.0,0.45,0.35),OPT.get('pw_lo',0.20),OPT.get('pw_hi',0.512),0.12,
        (('pectoralis major',),('clavicular part of&deltoid','triceps brachii','serratus anterior','rectus abdominis')),((2.35,Y0-2.05,1.15),(0.0,Y0+0.10,0.30),46),'wide')

@ex
def push_up_close():
    # Push-Ups_-_Close_Triceps_Position: hands narrower than the shoulders, elbows back along the ribs; chest almost to the floor
    return _push_up_var(OPT.get('pc_x',0.11),(0.25,1.0,0.30),OPT.get('pcl_lo',0.27),OPT.get('pcl_hi',0.535),-0.05,
        (('triceps brachii',),('pectoralis major','anconeus','clavicular part of&deltoid','rectus abdominis')),((2.55,Y0-1.85,1.05),(0.0,Y0+0.10,0.30),48),'close',roll=OPT.get('pcl_roll',0))      # stays at full pronation (172) like the regular push-up; a humeral roll made the twist jump (11 -> 172)

@ex
def db_floor_press():
    # Dumbbell_Floor_Press: lying on the floor, knees bent; press the dumbbells from the upper arms resting on the floor (about 45 deg
    # from the torso) to straight arms over the chest
    OPT.setdefault('pronfix',1)
    YH=Y0; PZ=0.142; floor_mat(YH+0.20)
    activate(('pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus'))
    dbs={s:dumbbell() for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,hip.y-0.42,0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        lu,lf=_arm_len(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy()
            E0=Vector((sh.x+sgn*OPT.get('fp_ex',0.17),sh.y-OPT.get('fp_ey',0.16),OPT.get('fp_ez',0.055)))      # elbow on the floor, arm ~45 deg out
            E0=sh+(E0-sh).normalized()*lu
            lo=E0+Vector((0,0,lf+0.075)); hi=Vector((sgn*0.16,sh.y-0.04,sh.z+lu+lf+0.04))      # forearm vertical over the elbow at the bottom
            c=lo.lerp(hi,e)
            g[s]=arm(s,sgn,c,(sgn*0.9,-0.4,-0.8+0.5*e),(0,-1,0.15),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((1.45,YH-2.45,1.85),(0.0,YH+0.05,0.32),38))      # from the feet, high: from the side the far forearm read as reaching into the face

def _seated(YH,BT):
    """sitting upright on the end of a flat bench (bench runs back along +Y), feet flat on the floor"""
    reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,BT+0.12)); spine(2)
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.18,YH-0.40,0.068),(sgn*0.2,-0.4,1.0),(sgn*0.08,-0.93,-0.36))

@ex
def seated_db_curl():
    # Seated_Dumbbell_Curl: sitting on the end of a bench, arms hanging at the sides, palms forward; curl both dumbbells to the shoulders
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT)
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); _seated(YH,BT); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*OPT.get('sc_ex',0.06),-0.02,-lu)); th=R(16+122*e)
            f=Vector((sgn*OPT.get('sc_out',0.45)*(1-e),-math.sin(th),-math.cos(th))).normalized()      # forearm angled out at the bottom: the bells clear the hips and the bench
            g[s]=arm(s,sgn,E_+f*0.295,(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((-2.35,Y0-2.45,1.40),(0.0,Y0+0.05,0.82),40))

@ex
def seated_lateral_raise():
    # Seated_Side_Lateral_Raise: sitting on the end of a bench, dumbbells at the sides, palms in; raise the arms out to shoulder height
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT)
    activate(('acromial part of deltoid',),('clavicular part of deltoid','scapular spinal part of deltoid','supraspinatus','descending part of&trapezius'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); _seated(YH,BT); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); a=R(OPT.get('sl_a0',18)+72*e); L=0.57
            w=sh+Vector((sgn*math.sin(a)*L,-0.06,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.3,0.6,-0.4+0.5*e),Vector((-sgn,0,0)).lerp(Vector((0,0,-1)),e),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((1.95,Y0-2.85,1.35),(0.0,Y0+0.05,0.85),38))

@ex
def alt_db_curl():
    # Dumbbell_Alternate_Bicep_Curl: standing, palms facing the thighs; one arm curls while turning the palm up, lowers, then the
    # other (cyclic, 'cycle2')
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        t=p%1.0; reset(); spine(3); stand_legs(); g={}
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            q=t-ph
            k=(1-math.cos(2*math.pi*q/0.5))/2 if 0<=q<0.5 else 0.0      # up and down within its half of the cycle
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.04,-0.02,-PB['upper'+s].bone.length)); th=R(12+124*k)
            f=Vector((sgn*OPT.get('ac_out',0.22)*(1-k),-math.sin(th),-math.cos(th))).normalized()      # forearm direction from the elbow (RULES: no offset on the target)
            pd=Vector((-sgn,0,0)).lerp(Vector((0,-math.cos(th),math.sin(th))),min(1.0,k*1.6)).normalized()      # palm in at the bottom, turns up on the way
            g[s]=arm(s,sgn,E_+f*0.295,(sgn*0.1,1,-0.6),pd,sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((-2.35,Y0-2.55,1.45),(0.0,Y0-0.08,0.98),40))

@ex
def reverse_pushdown():
    # Reverse_Grip_Triceps_Pushdown: facing the high pulley, underhand grip (palms up) shoulder width, elbows pinned to the sides;
    # push the bar down until the arms are straight
    OPT.setdefault('pronfix',1)
    F=-0.005; ty=Y0-0.95; st=Stack(ty,F,2.25); pp=Vector((0,Y0-0.50,2.02)); pulley(pp); beam('arm',(0,ty,2.14),(0,pp.y+0.1,2.14),0.07,STEEL); cable((0,pp.y+0.055,2.075),(0,ty,2.085+0.055-0.055))
    activate(('triceps brachii','anconeus'),('extensor carpi ulnaris','flexor carpi','spinal part of&deltoid'))
    bar=cyl('bar',(-0.24,0,0),(0.24,0,0),RB,STEEL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        reset(); spine(14); rot('neck',R(-9),'X'); g={}
        e=smooth(p)
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.14,Y0+0.03,0.062),(0,-1,0.2))
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,0.0,-PB['upper'+s].bone.length)); th=R(OPT.get('rp_t0',100)-88*e)
            f=Vector((-sgn*0.10,-math.sin(th),-math.cos(th))).normalized()
            g[s]=arm(s,sgn,E_+f*0.297,(sgn*0.1,1,-0.5),(0,-math.cos(th),math.sin(th)),sq=0.05*e,bar=(1,0,0))      # palms up
        return dict(g=g)
    L0=[None]
    def update(st_,p):
        gl,gr=st_['g']['L'],st_['g']['R']; m=(gl+gr)/2; ax=(gl-gr).normalized(); setcyl(bar,m-ax*0.24,m+ax*0.24); setcyl(c1,m,pp); L=(pp-m).length
        if L0[0] is None: L0[0]=L
        st.set(OPT.get('rp_pre',0.05)+max(0.0,L-L0[0]))
    return dict(F=F,pose=pose,update=update,cam=((2.55,Y0-1.36,1.45),(0.0,Y0-0.36,1.0),34))      # front side: the underhand grip is visible (from behind it was not)

@ex
def reverse_bent_row():
    # Reverse_Grip_Bent-Over_Rows: hinged near parallel with soft knees, underhand grip shoulder width; row the bar to the lower
    # stomach with the elbows close to the body
    OPT.setdefault('pronfix',1)
    YH=Y0+OPT.get('rb_yh',0.17); PZ=OPT.get('rb_pz',0.76)      # hips back over the heels for the deeper hinge
    activate(('latissimus dorsi','teres major','rhomboid','transverse part of&trapezius'),('biceps brachii','brachialis','scapular spinal part of deltoid','longissimus','iliocostalis'))
    bb=barbell()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('rb_hip',68)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-30),'X')      # torso near parallel to the floor, head up (library text); at 50 deg the bar rode up the thighs into the hips
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.15,-1,0.1),(sgn*0.12,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.245,OPT.get('rb_bz',1.02))); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*0.21,sh.y-0.02,sh.z-OPT.get('rb_low',0.583))); high=Vector((sgn*0.21,belly.y,belly.z))      # arms hang under the shoulders with a soft elbow (0.60 locked them straight and the bar slipped 9 mm out of the hands)
            g[s]=arm(s,sgn,low.lerp(high,e),(sgn*0.20,1.0,0.3),(0,-1,0),sq=0.05,bar=(1,0,0))      # palms forward (underhand), elbows tucked
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.35,Y0-1.75,1.45),(0.0,Y0+0.05,0.72),40))
