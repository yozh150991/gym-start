# ex_b21.py — batch 21 (exec'd by ex_an.py after ex_b20.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _prone_incline(built,TH=None,YP=None,PZ=0.80,neck=-20):
    """chest on an incline bench, legs straddling it (as lying_rear_lateral); the pad is built once from the first pose"""
    TH=R(52) if TH is None else TH; YP=Y0+0.10 if YP is None else YP
    reset(); rot('pelvis',TH,'X'); move('pelvis',(0,YP,PZ)); rot('neck',R(neck),'X')
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,YP+0.30,0.068),(sgn*0.15,-1,0.1),(sgn*0.10,-0.93,-0.36))
    Tc=tf('chest'); Rc=Tc.to_3x3(); up=(Rc@Vector((0,0,1))).normalized(); fw=(Rc@Vector((0,-1,0))).normalized()
    if 'pad' not in built:
        c=Tc@Vector((0,-0.155,1.10))+fw*0.04; a=math.atan2(up.z,abs(up.y))
        box('ipad',tuple(c),(0.30,0.08,0.58),PAD,(math.pi/2-a,0,0))
        low=c-up*0.14+fw*0.07; box('ipost',(0,low.y,low.z/2),(0.06,0.06,max(0.05,low.z)),STEEL); box('ibase',(0,low.y,0.03),(0.08,0.50,0.06),STEEL)
        hi_=c+up*0.14+fw*0.07; box('ipost2',(0,hi_.y,hi_.z/2),(0.06,0.06,hi_.z),STEEL); box('ibase2',(0,hi_.y,0.03),(0.50,0.08,0.06),STEEL)
        built['pad']=c
    return Tc

def _clav(s,sgn,ret,elev):
    """shoulder girdle in the chest frame (rot() takes world axes): ret + = blade back toward the spine, elev + = up"""
    Rc=tf('chest').to_3x3(); rot('clav'+s,R(sgn*ret),Rc@Vector((0,0,1))); rot('clav'+s,R(-sgn*elev),Rc@Vector((0,1,0)))

def _incline_seat(YH,PZ,A):
    """sitting back on an incline bench at A deg (incline_bench geometry), feet flat in front"""
    reset(); rot('pelvis',R(-90+A),'X'); move('pelvis',(0,YH,PZ))
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.22,YH-0.48,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))

def _dhandle_upd(st,pp,hdl,c1,s='L',k=1.0):
    """single D-handle across the fist + straight cable to the pulley; plates rise with the cable pulled out"""
    L0=[None]
    def f(st_,p):
        gp=st_['g'][s]; ka=KA[s]; setcyl(hdl,gp-ka*0.06,gp+ka*0.06); setcyl(c1,gp,pp); L=(pp-gp).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*k))
    return f

@ex
def prone_incline_curl():
    # Dumbbell_Prone_Incline_Curl: chest on an incline bench, arms hanging straight down, palms forward, elbows in; curl up with the
    # upper arms still, lower back
    OPT.setdefault('pronfix',1)
    activate(('short head of biceps brachii','long head of biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}; built={}
    def pose(p):
        e=smooth(p); _prone_incline(built); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1)); d=Vector((0,-1,0))
        th=R(OPT.get('pc_t0',14)+OPT.get('pc_rng',118)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*OPT.get('pc_ex',0.03),0,-lu))
            f=(d*math.sin(th)-ZU*math.cos(th)).normalized(); pd=(d*math.cos(th)+ZU*math.sin(th)).normalized()      # palm faces the curl side all the way
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=d)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,Y0-1.65,1.40),(0.0,Y0+0.05,0.68),40))

@ex
def middle_back_shrug():
    # Middle_Back_Shrug: chest on an incline bench, arms hanging straight down, palms in; squeeze the shoulder blades together (arms
    # stay straight), release
    activate(('rhomboid','transverse part of&trapezius'),('ascending part of&trapezius','descending part of&trapezius','scapular spinal part of deltoid'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}; built={}
    def pose(p):
        e=smooth(p); Tc=_prone_incline(built); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,OPT.get('mb_ret',18)*e,OPT.get('mb_el',0)*e)      # shoulder blades back toward the spine
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,sh+Vector((sgn*0.03,0,-0.58)),(sgn*0.3,0.25,1.0),(-sgn,0,0),sq=0.04)
        if OPT.get('mbdbg'): print('MB p %.2f'%p,'shL local',tuple(round(v,3) for v in Tc.inverted()@PB['upperL'].head))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=tuple(OPT.get('mb_cam',((1.05,Y0+1.75,2.25),(0.0,Y0-0.12,1.02),48))))

@ex
def lying_supine_db_curl():
    # Lying_Supine_Dumbbell_Curl: face up on a flat bench, upper arms lowered beside the bench as far as they go and locked there,
    # palms in; curl up turning the palms up, lower back
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps brachii','short head of biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; lu,lf=_arm_len()
        a=R(OPT.get('ls_a',48)); u=Vector((0,-math.cos(a),-math.sin(a))); n=Vector((0,-math.sin(a),math.cos(a)))      # upper arm down beside the bench toward the floor; n = its front side
        th=R(OPT.get('ls_t0',14)+OPT.get('ls_rng',112)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+(u+Vector((sgn*OPT.get('ls_ex',0.50),0,0))).normalized()*lu
            f=(u*math.cos(th)+n*math.sin(th)).normalized(); pd=Vector((-sgn,0,0)).lerp((n*math.cos(th)-u*math.sin(th)).normalized(),e).normalized()
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=n,tw=R(OPT.get('ls_tw0',96)-OPT.get('ls_twr',116)*e))      # palms in -> palms up evenly over the lift
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.55,YH-1.25,1.30),(0.0,YH+0.20,0.55),44))

@ex
def incline_inner_curl():
    # Incline_Inner_Biceps_Curl: lying back on an incline bench, arms hanging at the sides, palms out; curl out and up with the
    # forearms in line with the outer deltoids (ends like a double-biceps pose), upper arms still
    OPT.setdefault('pronfix',1)
    activate(('short head of biceps brachii','long head of biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    ST=0.45; PZ=ST+0.13; YH=Y0; A=OPT.get('ii_ang',55); incline_bench(Vector((0,YH,PZ)),ST,A); dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(12),'X'); rot('head',R(8),'X'); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1))
        D=Vector((0,0.06,-1)).normalized(); th=R(OPT.get('ii_t0',22)+OPT.get('ii_rng',114)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+(D+Vector((sgn*OPT.get('ii_ex',0.12),0,0))).normalized()*lu
            d=Vector((sgn*OPT.get('ii_out',0.95),-1.0,0)).normalized()      # curl plane turned well out, toward the outer deltoid
            f=(d*math.sin(th)+D*math.cos(th)).normalized(); pd=(d*math.cos(th)-D*math.sin(th)).normalized()      # palm faces the curl side (supinated) all the way
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=d,tw=R(OPT.get('ii_tw',-22)))      # palms out the whole way: a free twist flipped to 172 (pronated) at the bottom
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,YH-2.05,1.35),(0.0,YH+0.10,0.80),40))

@ex
def front_incline_db_raise():
    # Front_Incline_Dumbbell_Raise: sitting back on a 45 deg incline bench, straight arms in front, palms down, bells just above the
    # thighs; raise them on straight arms until the hands are above the shoulders, lower back
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid',),('acromial part of deltoid','clavicular head of pectoralis major','serratus anterior'))
    ST=0.45; PZ=ST+0.13; YH=Y0; A=OPT.get('fi_ang',45); incline_bench(Vector((0,YH,PZ)),ST,A); dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(14),'X'); rot('head',R(6),'X'); g={}
        a=R(OPT.get('fi_a0',70)+OPT.get('fi_rng',80)*e); L=OPT.get('fi_L',0.57)      # angle of the arm from straight down, in the side plane
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*0.04,-math.sin(a)*L,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.7,0.3,-0.4),Vector((0,math.cos(a),-math.sin(a))))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.55,YH-1.75,1.30),(0.0,YH-0.05,0.85),42))

@ex
def db_incline_shoulder_raise():
    # Dumbbell_Incline_Shoulder_Raise: lying back on an incline bench, dumbbells held straight up over the shoulders, palms toward
    # the feet; with locked arms raise the shoulders off the bench (shoulder blades forward), lower back
    activate(('serratus anterior',),('pectoralis minor','clavicular part of deltoid','clavicular head of pectoralis major'))
    ST=0.45; PZ=ST+0.13; YH=Y0; A=OPT.get('is_ang',35); incline_bench(Vector((0,YH,PZ)),ST,A); dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(10),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,-OPT.get('is_pro',22)*e,OPT.get('is_el',0)*e)      # shoulder blades forward round the ribs
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,sh+Vector((sgn*0.02,0.0,0.585)),(sgn*0.6,0.4,0.0),(0,-1,0),sq=0.05)
        if OPT.get('mbdbg'): print('IS p %.2f'%p,'shL local',tuple(round(v,3) for v in tf('chest').inverted()@PB['upperL'].head))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.65,YH+0.20,1.30),(0.0,YH+0.25,1.05),44))

@ex
def side_lat_front_raise():
    # Side_Laterals_to_Front_Raise: standing, dumbbells at the sides; raise them in front to shoulder height, sweep them out to the
    # sides at that height, lower them at the sides (one full loop per cycle, 'cycle1')
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid','acromial part of deltoid'),('scapular spinal part of deltoid','supraspinatus','descending part of&trapezius','serratus anterior'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}; ZU=Vector((0,0,1))
    def pose(p):
        t=p%1.0; up=_seg(t,0.02,0.30)*(1-_seg(t,0.62,0.86)); az_=_seg(t,0.34,0.58)*(1-_seg(t,0.78,1.0))      # the arms drift back to the front over the last fifth, so the palm turns from in to back slowly      # up: front raise / lower; az_: 0 in front, 1 at the sides
        el=R(OPT.get('sl_el0',18)+(OPT.get('sl_el1',86)-OPT.get('sl_el0',18))*up); az=R(4+84*az_); L=0.57
        reset(); stand_legs(); spine(2); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); r=Vector((sgn*math.sin(az),-math.cos(az),0))
            w=sh+(r*math.sin(el)-ZU*math.cos(el))*L+Vector((sgn*0.05*(1-az_),-0.04*az_,0))
            pd=(-r*math.cos(el)-ZU*math.sin(el)).normalized()      # palms down at the top, back at the front bottom, in at the side bottom
            pole=Vector((sgn*0.7,0.3,-0.4)).lerp(Vector((sgn*0.3,0.6,0.1)),az_)
            g[s]=arm(s,sgn,w,tuple(pole),pd,sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,Y0-2.65,1.50),(0.0,Y0,1.05),40))

@ex
def standing_one_arm_cable_curl():
    # Standing_One-Arm_Cable_Curl: low pulley in front, single handle in the left hand, palm forward, upper arm vertical and elbow
    # in; curl up with only the forearm moving, lower back; the right hand on the waist
    OPT.setdefault('pronfix',1)
    activate(('short head of biceps brachii&left','long head of biceps brachii&left','brachialis&left'),('brachioradialis&left','flexor carpi&left'))
    X0=0.17; st,pp=_low_stack(Y0-0.95,1,x0=X0); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); spine(3); stand_legs(); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1)); d=Vector((0,-1,0))
        sh=PB['upperL'].head.copy(); E_=sh+Vector((0.03,-0.03,-lu)); th=R(OPT.get('oc_t0',18)+OPT.get('oc_rng',116)*e)
        f=(d*math.sin(th)-ZU*math.cos(th)).normalized(); pd=(d*math.cos(th)+ZU*math.sin(th)).normalized()
        g['L']=_pin_arm('L',1,E_,f,lf,pd,sq=0.04,bend=d,bar=(1,0,0))
        hip=PB['thighR'].head.copy(); wr=hip+Vector((-OPT.get('wh_x',0.12),OPT.get('wh_y',0.0),OPT.get('wh_z',0.13)))      # right hand on the side of the waist, elbow out
        arm('R',-1,wr,(-1.0,0.35,0.1),(1,0,0),curl=FLAT,grab=False); flat_hand('R',(0.10,-1,-0.35))
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1),cam=((-2.75,Y0-1.85,1.45),(0.0,Y0-0.30,0.95),42))

@ex
def front_cable_raise():
    # Front_Cable_Raise: back to a low pulley, the cable running between the legs to a single handle in the left hand in front of the
    # thighs, palm toward the thighs; raise the straight arm in front to just above shoulder height, palm down, lower back
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid&left',),('acromial part of deltoid&left','clavicular head of pectoralis major&left','serratus anterior&left'))
    st,pp=_low_stack(Y0+OPT.get('fc_ty',0.50),-1,x0=-OPT.get('fc_px',0.03)); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=OPT.get('fc_wx',0.30)); spine(2); g={}
        a=R(OPT.get('fc_a0',14)+OPT.get('fc_rng',88)*e); L=0.57; sh=PB['upperL'].head.copy()
        w=sh+Vector((-OPT.get('fc_in',0.13),-math.sin(a)*L,-math.cos(a)*L))      # the hand moves in front of the inner shoulder, so the cable runs down between the legs
        g['L']=arm('L',1,w,(0.7,0.3,-0.4),Vector((0,math.cos(a),-math.sin(a))),sq=0.04)
        shR=PB['upperR'].head.copy(); arm('R',-1,shR+Vector((-0.10,0.01,-0.56)),(-0.3,1.0,0.0),(1,0,0),grab=False)
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,k=0.5),cam=((2.65,Y0-2.05,1.40),(0.0,Y0+0.05,0.95),42))      # 2:1 stack: the hand travels ~0.9 m of cable

@ex
def low_pulley_delt_raise():
    # Standing_Low-Pulley_Deltoid_Raise: the low pulley is in front and to the right; the left hand reaches across the body to the
    # handle (palm down), the right hand holds the machine; raise the left arm across and out to the side to shoulder height, lower back
    OPT.setdefault('pronfix',1)
    activate(('acromial part of deltoid&left',),('supraspinatus&left','clavicular part of deltoid&left','descending part of trapezius left'))
    XP=-OPT.get('lp_x',0.55); st,pp=_low_stack(Y0-OPT.get('lp_ty',0.50),1,x0=XP); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.17); spine(2); g={}
        a=R(OPT.get('lp_a0',-22)+OPT.get('lp_rng',110)*e); L=0.57; sh=PB['upperL'].head.copy()
        w=sh+Vector((math.sin(a),(-OPT.get('lp_y0',0.34)+0.28*e)/L,-math.cos(a))).normalized()*OPT.get('lp_L',0.555)      # starts across the front of the body, ends out to the side; one arm's reach (the forward offset added on top put the start 7 cm out of reach)
        pd=Vector((-math.cos(a),0.3*(1-e),-math.sin(a)))
        g['L']=arm('L',1,w,(0.3,0.6,-0.4+0.5*e),pd,sq=0.04)
        shR=PB['upperR'].head.copy(); arm('R',-1,Vector((XP+0.22,pp.y-0.16,OPT.get('lp_hz',1.15))),(-0.6,0.6,-0.6),(-0.3,-1,0),bar=(0,0,1))      # right hand on the machine's upright
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,k=0.5),cam=((1.35,Y0-2.95,1.50),(-0.10,Y0-0.20,1.00),42))
