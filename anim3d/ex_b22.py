# ex_b22.py — batch 22 (exec'd by ex_an.py after ex_b21.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _side_tower(sx,ty,ZP,F=-0.005,X=1.08):
    """weight tower beside the athlete (sx=+1: on the left, -1: on the right) with a pulley carriage at height ZP on its inner upright"""
    x0=sx*X; st=Stack(ty,F,2.10,x0=x0); xi=x0-sx*0.22; pp=Vector((xi,ty-0.10,ZP))
    box('carr',(xi,ty-0.05,ZP),(0.08,0.10,0.14),STEEL); pulley(tuple(pp))
    cable((xi,ty-0.10,ZP+0.05),(xi,ty-0.10,F+2.10-0.06)); cable((xi,ty-0.10,F+2.10-0.06),(x0,ty,F+2.10-0.06))
    return st,pp

def _waist_hand(s,sgn):
    """free hand resting on the side of the waist, elbow out"""
    hip=PB['thigh'+s].head.copy(); wr=hip+Vector((sgn*OPT.get('wh_x',0.12),OPT.get('wh_y',0.0),OPT.get('wh_z',0.13)))
    arm(s,sgn,wr,(sgn*1.0,0.35,0.1),(-sgn,0,0),curl=FLAT,grab=False); flat_hand(s,(-sgn*0.10,-1,-0.35))

@ex
def standing_inner_curl():
    # Standing_Inner-Biceps_Curl: standing, dumbbells at arm's length, palms in; curl out and up with the forearms in line with the
    # outer deltoids, turning the palms up, upper arms still (standing version of seated_inner_curl)
    activate(('short head of biceps brachii','long head of biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.17); spine(3); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.05,-0.02,-lu)); th=R(OPT.get('ic_t0',24)+OPT.get('ic_rng',114)*e)
            d=Vector((sgn*OPT.get('ic_out',0.55),-1.0,0)).normalized()      # curl plane turned out toward the outer deltoid
            f=(d*math.sin(th)-ZU*math.cos(th)+Vector((sgn*OPT.get('ic_bo',0.35)*(1-e),0,0))).normalized()      # forearm angled out at the bottom: the bells clear the thighs
            pd=Vector((-sgn,0,0)).lerp((d*math.cos(th)+ZU*math.sin(th)).normalized(),e).normalized()
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.05,bend=d,tw=R(OPT.get('ic_tw0',96)-OPT.get('ic_twr',118)*e))      # palms in -> palms up evenly
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((-2.35,Y0-2.55,1.45),(0.0,Y0+0.0,0.98),40))

@ex
def cable_one_arm_pushdown():
    # Cable_One_Arm_Tricep_Extension: facing a high pulley, single handle in the right hand, palm up; elbow pinned to the side, start
    # with the elbow bent past 90 deg and push the handle down until the arm is straight, return; left hand on the waist
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii&right','lateral head of triceps brachii&right','medial head of triceps brachii&right'),('anconeus&right',))
    X0=-0.17; ty=Y0-0.95; F=-0.005; st=Stack(ty,F,2.25,x0=X0); pp=Vector((X0,Y0-0.50,2.02)); pulley(tuple(pp))
    beam('arm',(X0,ty,2.14),(X0,pp.y+0.1,2.14),0.07,STEEL); cable((X0,pp.y+0.055,2.075),(X0,ty,2.085))
    hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); spine(OPT.get('op_sp',8)); rot('neck',R(-6),'X'); stand_legs(); g={}; lu,lf=_arm_len()
        D=Vector((0,0,-1)); Fw=Vector((0,-1,0)); sh=PB['upperR'].head.copy(); E_=sh+Vector((-0.03,-0.02,-lu))
        th=R(OPT.get('op_t0',118)-OPT.get('op_rng',100)*e); f=(D*math.cos(th)+Fw*math.sin(th)).normalized(); pd=(Fw*math.cos(th)-D*math.sin(th)).normalized()      # palm on the flexion side: up at the top, forward at the bottom
        g['R']=_pin_arm('R',-1,E_,f,lf,pd,sq=0.04,bend=Fw,bar=(1,0,0))      # ends at 18 deg: at 8 deg the near-straight arm missed by 13 mm and snapped (tools/jerkscan.py)
        _waist_hand('L',1)
        return dict(g=g)
    return dict(F=F,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,s='R'),cam=((-2.85,Y0-1.65,1.55),(0.0,Y0-0.30,1.05),42))

def _rotation(s,sgn,phi,E_,lf):
    """elbow at the side bent 90 deg, forearm level; phi = forearm angle from straight ahead, + toward the midline"""
    f=Vector((-sgn*math.sin(phi),-math.cos(phi),0)); pd=Vector((-sgn*math.cos(phi),math.sin(phi),0))      # palm toward the body side (thumb up)
    return _pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=f,tw=R(OPT.get('rt_tw',96)))      # thumb up the whole way: humeral rotation must not turn the forearm (a free twist ran 127 -> 67)

@ex
def external_rotation_cable():
    # External_Rotation_with_Cable: left side to a pulley at elbow height, handle in the right hand, elbow pinned to the side at 90 deg;
    # start with the hand across the front of the torso and rotate the forearm out (backhand), return
    OPT.setdefault('pronfix',1)
    activate(('infraspinatus&right','teres minor&right'),('scapular spinal part of deltoid&right','transverse part of trapezius right'))
    ZP=OPT.get('er_zp',1.08); st,pp=_side_tower(1,Y0-0.27,ZP); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.17); spine(2); g={}; lu,lf=_arm_len(); sh=PB['upperR'].head.copy()
        E_=sh+Vector((-0.02,-OPT.get('er_fw',0.08),-lu)); phi=R(OPT.get('er_a0',40)-OPT.get('er_rng',90)*e)
        g['R']=_rotation('R',-1,phi,E_,lf)
        shL=PB['upperL'].head.copy(); arm('L',1,shL+Vector((0.10,0.01,-0.56)),(0.3,1.0,0.0),(-1,0,0),grab=False)
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,s='R',k=0.5),cam=((-1.05,Y0-3.05,1.75),(0.10,Y0-0.15,1.05),40))

@ex
def cable_internal_rotation():
    # Cable_Internal_Rotation: sitting on a bench with the right side to a pulley at elbow height, handle in the right hand, elbow pinned
    # to the side at 90 deg, forearm pointing at the pulley; rotate the forearm in until it is across the abdomen, return
    OPT.setdefault('pronfix',1)
    activate(('subscapularis&right','sternocostal head of pectoralis major right'),('clavicular part of deltoid&right','teres major&right','latissimus dorsi&right'))
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT); ZP=OPT.get('ir_zp',0.80); st,pp=_side_tower(-1,YH-0.27,ZP); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); _seated(YH,BT); g={}; lu,lf=_arm_len(); sh=PB['upperR'].head.copy()
        E_=sh+Vector((-0.02,-OPT.get('ir_fw',0.08),-lu)); phi=R(OPT.get('ir_a0',-75)+OPT.get('ir_rng',112)*e)
        g['R']=_rotation('R',-1,phi,E_,lf)
        thL=PB['thighL']; arm('L',1,thL.head.lerp(thL.tail,0.62)+Vector((0.02,0.0,OPT.get('ir_hz',0.19))),(1.0,0.4,0.2),(0,0,-1),curl=FLAT,grab=False); flat_hand('L',(0,-1,-0.05))      # free hand flat on top of the thigh
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,s='R',k=0.5),cam=((-0.65,YH-3.05,1.55),(-0.25,YH-0.15,0.80),40))

@ex
def high_cable_curl():
    # High_Cable_Curls: standing between two high pulleys, a handle in each hand, upper arms out to the sides parallel to the floor,
    # palms up; curl the handles toward the ears with the upper arms still, return
    activate(('short head of biceps brachii','long head of biceps brachii','brachialis'),('brachioradialis','flexor carpi','acromial part of deltoid'))
    TX=1.05; ty=Y0+0.05; stw={sx:Stack(ty,0.0,2.30,x0=sx*TX) for sx in (1,-1)}
    PT={sx:Vector((sx*(TX-0.14),ty-0.12,2.08)) for sx in (1,-1)}
    for sx in (1,-1): pulley(tuple(PT[sx])); beam('pbr',(sx*(TX-0.14),ty-0.02,PT[sx].z+0.075),PT[sx]+Vector((0,0,0.075)),0.03,STEEL)
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.20); spine(2); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1))
        th=R(OPT.get('hc_t0',16)+OPT.get('hc_rng',108)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); X=Vector((sgn,0,0)); E_=sh+Vector((sgn,-OPT.get('hc_fw',0.06),0.0)).normalized()*lu
            f=(X*math.cos(th)+ZU*math.sin(th)).normalized(); pd=(ZU*math.cos(th)-X*math.sin(th)).normalized()      # palm faces the flexion side (up, then toward the head)
            W=E_+f*lf; gp=W+f*0.062
            for _ in range(4):      # _pin_arm loop with an external humeral roll: palms up with the arms out to the sides
                g[s]=arm(s,sgn,gp,E_-(sh+W)/2-ZU*0.03,pd,sq=0.04,roll=OPT.get('hc_roll',70)); gp=gp+(W-PB['hand'+s].head)
        return dict(g=g)
    L0={}
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); setcyl(cb[s],gp,PT[sgn]); L=(PT[sgn]-gp).length
            if s not in L0: L0[s]=L
            stw[sgn].set(max(0.0,L-L0[s]))
    return dict(F=0.0,pose=pose,update=update,cam=((1.25,Y0-3.25,1.55),(0.0,Y0-0.05,1.35),40))

@ex
def tate_press():
    # Tate_Press: flat bench, dumbbells over the chest, palms toward the feet, elbows flared out; with the upper arms still, bend the
    # elbows so the bells travel in and down in an arc to the upper chest, extend back up
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','sternocostal head of pectoralis major','clavicular part of deltoid'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); dbs={s:dumbbell(0.042,0.042,0.05) for s in 'LR'}      # short bells: the inner heads meet over the sternum without crossing
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; lu,lf=_arm_len()
        al=R(OPT.get('tp_al',40)); th=R(OPT.get('tp_t0',18)+OPT.get('tp_rng',68)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*math.sin(al),OPT.get('tp_y',0.0),math.cos(al))).normalized()*lu      # upper arm up and out (elbows flared)
            f=Vector((-sgn*math.sin(th),0,math.cos(th)))      # forearm swings in and down toward the chest
            g[s]=_pin_arm(s,sgn,E_,f,lf,Vector((0,-1,0)),sq=0.04,bend=Vector((-sgn,0,0)))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-0.75,1.40),(0.0,YH+0.25,0.80),42))

@ex
def alt_heel_touchers():
    # Alternate_Heel_Touchers: lying, knees bent, feet ~50 cm apart, arms along the sides; curl up a little and bend sideways to touch
    # the right heel, back to the middle, then the left heel (one full rep per cycle, 'cycle1')
    YH=Y0; PZ=0.142; floor_mat(YH+0.15)
    activate(('external oblique','internal oblique'),('rectus abdominis','quadratus lumborum'))
    def pose(p):
        t=p%1.0; sd=math.sin(2*math.pi*t); c=abs(sd); sR=max(0.0,sd); sL=max(0.0,-sd)      # sd > 0: toward the right heel
        supine(PZ,YH)
        for b,k in (('spine2',5),('spine3',7),('chest',6)): rot(b,R(k*(0.4+0.6*c)),'X')
        rot('neck',R(10+8*c),'X')
        for b,k in (('spine1',5),('spine2',7),('spine3',8),('chest',6)): rot(b,R(OPT.get('ht_k',1.4)*k*sd),'Z')      # bend sideways in the floor plane (+Z: toward the right, -x)
        H={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); A=Vector((sgn*OPT.get('ht_w',0.25),hip.y-OPT.get('ht_ay',0.36),0.07)); H[s]=A
            leg(s,sgn,A,(sgn*0.25,-0.3,1.0),(sgn*0.05,-0.93,-0.36))
        for sgn,s,k in ((1,'L',sL),(-1,'R',sR)):
            sh=PB['upper'+s].head.copy(); rest=Vector((sgn*0.27,sh.y-0.55,0.06)); heel=H[s]+Vector((sgn*0.07,0.10,-0.01))
            w=rest.lerp(heel,smooth(k)); w.y=max(w.y,sh.y-0.66); w.z=0.06      # the hand slides along the floor toward the heel (never past full reach)
            arm(s,sgn,w,(sgn*1.0,0.2,0.5),(-sgn,0,0),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,-0.03))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ht_cam',((0.35,YH-1.20,2.35),(0.0,YH+0.05,0.12),40))))

@ex
def decline_crunch():
    # Decline_Crunch: legs hooked on a decline bench, hands lightly at the sides of the head, elbows in; curl the shoulders ~10 cm off
    # the bench keeping the lower back down, lower back
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a)
    activate(('rectus abdominis',),('external oblique','internal oblique'))
    def pose(p):
        e=smooth(p); kc,ac=body()
        for b,k in (('spine2',OPT.get('dk_s2',10)),('spine3',OPT.get('dk_s3',13)),('chest',OPT.get('dk_c',11))): rot(b,R(k*e),'X')
        rot('neck',R(10*e),'X'); Th=tf('head'); Rh=Th.to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):      # fingertips at the temples, elbows forward (in)
            w=Th@Vector((sgn*OPT.get('dk_hx',0.11),OPT.get('dk_hy',0.03),OPT.get('dk_hz',1.56)))
            arm(s,sgn,w,Rh@Vector((sgn*0.45,-1.0,-0.35)),Rh@Vector((-sgn,0.0,0.0)),curl=FLAT,grab=False)
        return dict(kc=kc,ac=ac)
    return dict(F=0.0,pose=pose,update=lambda st_,p:rollers(st_['kc'],st_['ac']),cam=((2.55,YH-1.10,1.35),(0.0,YH+0.30,0.75),42))

@ex
def standing_palms_in_press():
    # Standing_Palms-In_Dumbbell_Press: standing, dumbbells at shoulder height with the forearms vertical and palms facing each other;
    # press straight up to locked arms keeping the neutral grip, lower to 90 deg at the elbows
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.16); spine(-2); rot('neck',R(-3),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*OPT.get('pi_lx',0.26),sh.y-OPT.get('pi_ly',0.14),sh.z+0.08)); hi=Vector((sgn*0.17,sh.y-0.04,sh.z+0.57))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*0.9,-0.35,-0.6),(-sgn,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,Y0-2.55,1.55),(0.0,Y0+0.05,1.15),40))

@ex
def seated_bent_tri_ext():
    # Seated_Bent-Over_Two-Arm_Dumbbell_Triceps_Extension: sitting on the end of a bench, torso bent forward almost parallel to the
    # floor, upper arms along the torso, forearms hanging down, palms in; extend the forearms back until the arms are straight, return
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','scapular spinal part of deltoid'))
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT); dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('sb_hip',70)),'X'); move('pelvis',(0,YH+0.02,BT+0.12)); spine(OPT.get('sb_sp',8)); rot('neck',R(-26),'X'); rot('head',R(-8),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('sb_w',0.12),YH-0.42,0.068),(sgn*0.1,-0.4,1.0),(sgn*0.06,-0.93,-0.36))
        g={}; lu,lf=_arm_len(); Tc=tf('chest').to_3x3(); bk=(Tc@Vector((0,0,-1))).normalized(); D=Vector((0,0,-1)); B=(bk-bk.dot(D)*D).normalized()
        th=R(OPT.get('sb_t0',8)+OPT.get('sb_rng',82)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+(bk+Vector((sgn*OPT.get('sb_ex',0.40),0,0))).normalized()*lu      # upper arm along the torso, out past the thighs
            f=D*math.cos(th)+B*math.sin(th)
            g[s]=_pin_arm(s,sgn,E_,f,lf,Vector((-sgn,0,0)),sq=0.04,bend=D)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.55,YH-1.45,1.25),(0.0,YH+0.05,0.65),40))
