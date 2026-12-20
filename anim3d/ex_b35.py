# ex_b35.py — batch 35 (app партія 36; exec'd by ex_an.py after ex_b34.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def cable_incline_pushdown():
    # Cable_Incline_Pushdown: lying back on an incline bench with the head toward a high pulley, straight bar in an overhand grip a
    # shoulder width apart, arms straight in front with the bar just above the thighs; keeping the arms straight, lift them back in a half
    # circle until the bar is over the head, then pull it back down to the thighs with the lats
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','teres major'),('long head of triceps brachii','sternocostal head of pectoralis major','scapular spinal part of deltoid','rhomboid'))
    A=OPT.get('cp2_a',30); ST=0.45; PZ=ST+0.13; YH=Y0; incline_bench(Vector((0,YH,PZ)),ST,A)
    ty=YH+OPT.get('cp2_ty',1.35); H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.20,OPT.get('cp2_pz',2.20))); pulley(tuple(PP)); beam('hiarm',(0,ty,PP.z+0.075),(0,ty-0.20,PP.z+0.075),0.05,STEEL)
    bar=cyl('cbar',(-0.30,0,0),(0.30,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(-4),'X'); g={}
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized()
        th=R(OPT.get('cp2_t0',132)-OPT.get('cp2_rng',96)*e); L=OPT.get('cp2_L',0.585)      # p=0: bar over the head (stretch), p=1: bar just above the thighs
        d=-up*math.cos(th)+fw*math.sin(th); t=up*math.sin(th)+fw*math.cos(th)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+d*L+Vector((sgn*OPT.get('cp2_wx',0.05),0,0))
            g[s]=arm(s,sgn,w,(Vector((sgn*1.0,0,0))+t*0.4),-t,sq=0.04,bar=(1,0,0))      # palms toward the thighs at the bottom, toward the feet with the arms level
        return dict(g=g)
    cu=_cable_upd(st,PP,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); setcyl(bar,c-ax*0.30,c+ax*0.30); cu(st_,p)
        if OPT.get('cdbg'):
            hc=(PB['head'].head+PB['head'].tail)/2; u=(PP-c).normalized(); v=hc-c; print('CLR',round((v-u*v.dot(u)).length,3),'head',tuple(round(x,2) for x in hc))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cp2_cam',((3.05,YH-1.55,1.70),(0.0,YH+0.40,1.15),35))))

@ex
def around_the_worlds():
    # Around_The_Worlds: lying on a flat bench, a dumbbell in each hand with the palms up, arms level beside the thighs with a soft elbow;
    # sweep the dumbbells out to the sides in a half circle to over the head, keeping the arms level with the floor all the way, and back
    OPT.setdefault('pronfix',1)
    activate(('pectoralis major',),('clavicular part of&deltoid','acromial part of deltoid','latissimus dorsi','serratus anterior'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        th=R(OPT.get('aw_t0',26)+OPT.get('aw_rng',134)*e); L=OPT.get('aw_L',0.585)      # angle from the feet direction: 26 = beside the thighs, 160 = over the head
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); d=Vector((sgn*math.sin(th),-math.cos(th),-OPT.get('aw_dz',0.10))).normalized()
            g[s]=arm(s,sgn,sh+d*L,(0,0,-1),Vector((0,0,1)),sq=0.04)      # palms to the ceiling, elbows soft and pointing down
            if OPT.get('awdbg'): print('AW',s,round(math.degrees(th)),'elbow',round(math.degrees((PB['upper'+s].tail-PB['upper'+s].head).angle(PB['fore1'+s].tail-PB['fore1'+s].head))),'reach',round((g[s]-sh).length,3),'hand',tuple(round(x,2) for x in g[s]),'sh',tuple(round(x,2) for x in sh))
        return dict(g=g)
    def update(st_,p):
        for s in 'LR': place(dbs[s],st_['g'][s],KA[s])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('aw_cam',((1.75,YH-1.30,2.85),(0.0,YH+0.30,0.50),40))))

def _side_lie(BT,YH,PZ):
    """lying on the right side along a flat bench (head toward +Y, chest facing -X, left side up), legs stacked with soft knees"""
    reset(); rot('pelvis',R(-90),'X'); rot('pelvis',R(-90),'Y'); move('pelvis',(0,YH,PZ))
    for b,k in (('spine2',0.3),('spine3',0.35),('chest',0.35)): rot(b,R(OPT.get('sl_lift',4))*k,'X')
    for sgn,s,dz in ((1,'L',0.12),(-1,'R',0.0)):
        hip=PB['thigh'+s].head.copy(); leg(s,sgn,(hip.x-OPT.get('sl_kx',0.16),hip.y-0.74,BT+OPT.get('sl_az',0.07)+dz),(-1,0,0.1),(-0.35,-0.85,0.0))

def _head_on_arm(BT):
    """bottom (right) arm stretched along the bench past the head; the head rests on the upper arm"""
    rot('neck',R(OPT.get('sl_nk',-20)),OPT.get('sl_nax','X')); upd(); sR=PB['upperR'].head.copy()
    arm('R',-1,Vector((sR.x-OPT.get('sl_ax',0.04),sR.y+OPT.get('sl_ay',0.56),BT+OPT.get('sl_az2',0.05))),(-1.0,0.0,0.3),(-0.3,0,1),grab=False)
    if OPT.get('sldbg'): print('SL head',tuple(round(x,3) for x in (PB['head'].head+PB['head'].tail)/2),'handR',tuple(round(x,3) for x in PB['handR'].head),'elbR',tuple(round(x,3) for x in PB['fore1R'].head))

@ex
def side_lying_external_rotation():
    # External_Rotation (also Dumbbell_Lying_Supination): lying on the right side on a flat bench, the head on the folded bottom arm; the
    # top upper arm stays along the side of the torso, elbow at 90 deg, the forearm pointing forward level with the floor; rotate the
    # forearm up in a half circle until it points at the ceiling, lower back
    OPT.setdefault('pronfix',1)
    activate(('infraspinatus&left','teres minor&left'),('scapular spinal part of deltoid&left','transverse part of trapezius left'))
    BT=OPT.get('se_bt',0.44); PZ=BT+OPT.get('se_pz',0.205); YH=Y0; flat_bench(YH+0.30,BT,L=1.50); db=dumbbell(0.045,0.06,0.06)
    def pose(p):
        e=smooth(p); _side_lie(BT,YH,PZ); g={}; lu,lf=_arm_len(); sh=PB['upperL'].head.copy()
        Tc=tf('chest').to_3x3(); dn=(Tc@Vector((0,0,-1))).normalized(); up_=(Tc@Vector((1,0,0))).normalized()      # down the torso; the body's left (toward the ceiling)
        E_=sh+(dn+up_*OPT.get('se_eu',0.22)+Vector((-OPT.get('se_ef',0.10),0,0))).normalized()*lu      # elbow resting on the side of the ribs
        ph=R(OPT.get('se_p0',-15)+OPT.get('se_rng',105)*e); f=Vector((-math.cos(ph),0,math.sin(ph))); pd=Vector((-math.sin(ph),0,-math.cos(ph)))      # forearm forward and level (0) -> up (90); palm down -> forward
        g['L']=_pin_arm('L',1,E_,f,lf,pd,sq=0.04,bend=f,tw=(R(OPT['se_tw']) if 'se_tw' in OPT else None))      # thumb toward the shoulder the whole way: humeral rotation must not turn the forearm (as _rotation)
        _head_on_arm(BT)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:(place(db,st_['g']['L'],KA['L']),print('KAD',tuple(round(x,2) for x in KA['L'])) if OPT.get('kadump') else None),cam=tuple(OPT.get('se_cam',((1.95,YH+1.55,1.70),(0.0,YH+0.15,0.72),38))))

@ex
def db_lying_pronation():
    # Dumbbell_Lying_Pronation: lying face down on a flat bench, the forehead on the folded free hand; the working upper arm out to the
    # side level with the shoulder (90 deg to the torso), elbow bent 90 deg with the forearm hanging straight down; rotate the forearm
    # forward (external rotation) until it is level with the floor, hold, lower back
    OPT.setdefault('pronfix',1)
    activate(('infraspinatus&left','teres minor&left'),('scapular spinal part of deltoid&left','transverse part of trapezius left','supraspinatus&left'))
    BT=OPT.get('lp_bt',0.44); PZ=BT+0.115; YH=Y0; flat_bench(YH-OPT.get('lp_by',0.15),BT,L=1.50); db=dumbbell(0.045,0.06,0.06)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(OPT.get('lp_nk',-15)),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.75,BT+0.06),(0,0,-1),(0,0.95,-0.30))      # legs straight along the bench
        lu,lf=_arm_len(); sh=PB['upperL'].head.copy(); E_=sh+Vector((1,0,-OPT.get('lp_ez',0.05))).normalized()*lu
        ph=R(OPT.get('lp_p0',0)+OPT.get('lp_rng',88)*e); f=Vector((0,-math.sin(ph),-math.cos(ph))); pd=Vector((0,math.cos(ph),-math.sin(ph)))      # forearm hanging -> level, pointing toward the head
        g['L']=_pin_arm('L',1,E_,f,lf,pd,sq=0.04,bend=f,tw=(R(OPT['lp_tw']) if 'lp_tw' in OPT else None))      # thumb toward the shoulder the whole way (as _rotation)
        upd(); hc=(PB['head'].head+PB['head'].tail)/2
        arm('R',-1,Vector((hc.x+OPT.get('lp_hx',0.0),hc.y-OPT.get('lp_hy',0.04),BT+OPT.get('lp_hz',0.028))),(-1.0,0.2,-0.2),(0,0,1),grab=False,curl=FLAT)      # free forearm on the bench, back of the hand under the forehead
        if OPT.get('lpdbg'): print('LP head',tuple(round(x,3) for x in hc),'handR',tuple(round(x,3) for x in PB['handR'].head),'E',tuple(round(x,3) for x in E_))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:(place(db,st_['g']['L'],KA['L']),print('KAD',tuple(round(x,2) for x in KA['L'])) if OPT.get('kadump') else None),cam=tuple(OPT.get('lp_cam',((1.60,YH-2.50,1.30),(0.20,YH-0.31,0.55),38))))

@ex
def alternating_kb_row():
    # Alternating_Kettlebell_Row: two bells in front of the feet, knees soft, hips pushed back, hinged over with a flat back, a bell in each
    # hand; row one bell to the stomach while the other stays on the floor in the other hand, lower it, then row the other (cycle2)
    OPT.setdefault('hingemax',40)
    YH=Y0+0.14; PZ=OPT.get('ak_pz',0.605)
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','longissimus','iliocostalis'))
    kbs={s:kettlebell(0.075) for s in 'LR'}; GZ=0.075+0.128      # handle height of a bell standing on the floor
    def pose(p):
        t=p%1.0; reset(); rot('pelvis',R(OPT.get('ak_hip',74)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-30),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,Y0-0.03,0.068),(sgn*0.25,-1,0.1),(sgn*0.12,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.20,1.04)); g={}
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            q=t-ph; k=(1-math.cos(2*math.pi*q/0.5))/2 if 0<=q<0.5 else 0.0      # rows within its half of the cycle, rests on the floor in the other half
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*0.19,sh.y-OPT.get('ak_ly',0.12),GZ)); high=Vector((sgn*OPT.get('ak_hx',0.30),belly.y+0.06,belly.z))
            g[s]=arm(s,sgn,low.lerp(high,k),(sgn*0.35,1.0,0.3),Vector((-sgn,0,0)),sq=0.04)
            if OPT.get('akdbg') and k==0: print('AK',s,'sh',tuple(round(x,3) for x in sh),'reach',round((low-sh).length,3))
        return dict(g=g)
    def update(st_,p):
        for s in 'LR':
            gp=st_['g'][s]; ka=KA[s]; _place_axes(kbs[s],gp-Vector((0,0,0.128)),ka,(0,0,1))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ak_cam',((2.35,Y0-1.65,1.40),(0.0,Y0+0.05,0.55),40))))

@ex
def shotgun_row():
    # Shotgun_Row: single handle on a low pulley, standing a couple of feet back in a wide split stance (left foot forward), leaning a little
    # forward; the right arm starts long with the shoulder reaching forward; row by pulling the shoulder blade back and bending the elbow,
    # turning the palm up on the way; pause, return
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi&right','teres major&right','rhomboid','transverse part of trapezius right'),('biceps brachii right','brachialis right','scapular spinal part of deltoid&right','brachioradialis right'))
    st,pp=_low_stack(Y0-OPT.get('sr_ty',1.75),1,x0=-0.20); hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.02,ZH-0.07)); rot('pelvis',R(OPT.get('sr_hip',20)),'X'); spine(OPT.get('sr_lean',8)); rot('neck',R(-10),'X')
        rot('spine3',R(OPT.get('sr_tw',12)*(1-e)-OPT.get('sr_tw1',4)*e),'Y')      # the right shoulder reaches forward at the start, comes back as the blade retracts
        leg('L',1,(0.14,Y0-OPT.get('sr_fy',0.34),0.068),(0.15,-1,0.3),(0.06,-0.93,-0.36)); leg('R',-1,(-0.14,Y0+OPT.get('sr_ry',0.34),0.068),(0,-1,0.15),(-0.06,-0.93,-0.36))
        g={}; sh=PB['upperR'].head.copy()
        lo=sh+Vector((OPT.get('sr_lx',0.02),-OPT.get('sr_ly',0.54),-OPT.get('sr_lz',0.24))); hi=sh+Vector((0.02,OPT.get('sr_hy',0.10),-OPT.get('sr_hz',0.34)))
        k=e; w=lo.lerp(hi,k)+Vector((0,0,0.06*math.sin(math.pi*k)))      # a slight arc up through the middle
        a=R(OPT.get('sr_p0',-20)+OPT.get('sr_prng',110)*e); pd=Vector((math.cos(a),0,math.sin(a)))      # palm in (+x) turned a little down at the start -> palm up at the end
        g['R']=arm('R',-1,w,(-0.4,1.0,0.1),pd,sq=0.04)
        _waist_hand('L',1)      # free hand on the hip (on the front thigh it sank into the leg as the torso turned)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,s='R',k=1.0),cam=tuple(OPT.get('sr_cam',((-2.95,Y0-1.95,1.45),(-0.10,Y0-0.78,0.80),34))))

@ex
def kneeling_cable_tri_ext():
    # Kneeling_Cable_Triceps_Extension: a bench sideways in front of a high pulley; facing away from the machine, kneeling, the head and
    # the backs of the upper arms on the bench, overhand grip on a straight bar with the hands ~15 cm apart, elbows bent and the forearms
    # pointing back toward the pulley; press the bar out in a half circle until the elbows lock and the arms are level, return
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    floor_mat(Y0-0.10); BT=OPT.get('kt_bt',0.45); BY=Y0-OPT.get('kt_by',0.62); bench_x(0,BY,BT,1.00,0.30)
    ty=Y0+OPT.get('kt_ty',1.05); H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.20,OPT.get('kt_pz',2.15))); pulley(tuple(PP)); beam('hiarm',(0,ty,PP.z+0.075),(0,ty-0.20,PP.z+0.075),0.05,STEEL)
    bar=cyl('cbar',(-0.22,0,0),(0.22,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.0,OPT.get('kt_z',0.48))); rot('pelvis',R(OPT.get('kt_hip',84)),'X'); spine(OPT.get('kt_sp',4)); rot('neck',R(OPT.get('kt_nk',-12)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0+0.36,OPT.get('kn_az',0.085)),(0,-1,-1.2),tuple(OPT.get('kn_fd',(0,0.97,-0.25)))); aim('toe'+s,tuple(OPT.get('kn_td',(0,1,0.0))))
        g={}; lu,lf=_arm_len(); th=R(OPT.get('kt_t0',100)-OPT.get('kt_rng',90)*e)      # elbow flexion: forearms toward the pulley -> arms level and straight
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((-sgn*OPT.get('kt_ex',0.06),-1,-OPT.get('kt_ez',0.12))).normalized()*lu      # upper arms forward on the bench, elbows in
            f=Vector((-sgn*OPT.get('kt_fx',0.12),-math.cos(th),math.sin(th))).normalized(); pd=Vector((0,-math.sin(th),-math.cos(th)))
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=Vector((0,0,1)),bar=(1,0,0),tw=(R(OPT['kt_tw']) if 'kt_tw' in OPT else None))
        if OPT.get('ktdbg'): print('KT sh',tuple(round(x,3) for x in PB['upperL'].head),'E',tuple(round(x,3) for x in (PB['fore1L'].head)),'head',tuple(round(x,3) for x in (PB['head'].head+PB['head'].tail)/2))
        return dict(g=g)
    cu=_cable_upd(st,PP,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); setcyl(bar,c-ax*0.22,c+ax*0.22); cu(st_,p)
        if OPT.get('ktdbg'): hc=(PB['head'].head+PB['head'].tail)/2; u=(PP-c).normalized(); v=hc-c; print('CLR',round((v-u*v.dot(u)).length,3))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('kt_cam',((3.05,Y0-1.85,1.70),(0.0,Y0+0.12,0.98),34))))

@ex
def barbell_incline_prone_curl():
    # Barbell_Curls_Lying_Against_An_Incline: chest on an incline bench, legs straddling it, arms hanging straight down holding a barbell
    # with an underhand grip a shoulder width apart; curl it up as high as possible with only the forearms moving, squeeze, lower all the way
    OPT.setdefault('pronfix',1)
    activate(('short head of biceps brachii','long head of biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    bb=barbell(0.12,0.62,1); built={}
    def pose(p):
        e=smooth(p); _prone_incline(built); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1)); d=Vector((0,-1,0))
        th=R(OPT.get('bp_t0',12)+OPT.get('bp_rng',116)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*OPT.get('bp_ex',0.02),0,-lu))
            f=(d*math.sin(th)-ZU*math.cos(th)+Vector((sgn*OPT.get('bp_fx',0.04),0,0))).normalized(); pd=(d*math.cos(th)+ZU*math.sin(th)).normalized()      # palms up the curl side all the way
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=d,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('bp_cam',((2.45,Y0-1.75,1.40),(0.0,Y0+0.00,0.70),40))))

@ex
def close_grip_db_press():
    # Close-Grip_Dumbbell_Press: lying across a flat bench with only the shoulders on it, hips below the bench, knees bent and feet flat;
    # one dumbbell held upright over the chest at arm's length, both palms pressed against the sides of its lower head; lower it to the
    # chest keeping the elbows in, press back up
    activate(('lateral head of triceps brachii','medial head of triceps brachii','long head of triceps brachii'),('sternocostal head of pectoralis major','clavicular part of&deltoid','anconeus'))
    BT=0.44; YH=Y0; TL=OPT.get('cd_tilt',22); PZ=BT-OPT.get('cd_pz',0.055); bench_x(0,YH+OPT.get('cd_by',0.43),BT,1.00,0.30)
    HR=0.06; HL=0.065; HH=0.07; db=dumbbell(HR,HL,HH); ZU=Vector((0,0,1)); XS=Vector((1,0,0))
    def pose(p):
        e=smooth(p); supine(PZ,YH,TL); rot('neck',R(OPT.get('cd_nk',18)),'X'); feet_floor(YH,OPT.get('cd_fd',0.42),0.22)
        Tc=tf('chest').to_3x3(); n=(Tc@Vector((0,-1,0))).normalized(); up=(Tc@Vector((0,0,1))).normalized()
        sm=_shmid(); ch=sm+n*OPT.get('cd_cn',0.125)-up*OPT.get('cd_cu',0.10)      # lower chest surface under the bell
        top=ch+ZU*OPT.get('cd_top',0.44); bot=ch+ZU*(HR+OPT.get('cd_gap',0.06)); HC=top.lerp(bot,e)
        def dcyl(q):
            v=q-HC; a_=v.dot(ZU); r=(v-ZU*a_).length; aa=abs(a_)-HH/2; rr=r-HR
            return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
        for sgn,s in ((1,'L'),(-1,'R')):      # palms on the sides of the lower head, fingers up round its rim
            hd_=(ZU+Vector((0,OPT.get('cd_hy',-0.25),0))).normalized(); P=HC+XS*sgn*(HR+0.022); W=P-hd_*0.045
            for _ in range(5):
                arm(s,sgn,W,(sgn*OPT.get('cd_px',0.6),-1.0,-0.5),XS*(-sgn),grab=False)
                aim('hand'+s,hd_); upd()
                ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
                tp=XS*(-sgn); w2=(w_-w_.dot(bd)*bd).normalized(); wp=(tp-tp.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                g_=palm_dist(s,dcyl,pt=0.022)
                if abs(g_)<0.0015: break
                W=W-XS*sgn*g_
            close_fingers(s,0.75); cup_shape(s,dcyl,ft=0.012)
        if OPT.get('cddbg'): mh=(PB['handL'].head+PB['handR'].head)/2; print('CDOFF',tuple(round(x,4) for x in (HC-mh)))
        if OPT.get('cddbg'): print('CD HC',tuple(round(x,3) for x in HC),'sm',tuple(round(x,3) for x in sm),'elbL',tuple(round(x,3) for x in PB['fore1L'].head),'reach',round((PB['handL'].head-PB['upperL'].head).length,3))
        HB=(PB['handL'].head+PB['handR'].head)/2+Vector((0,-0.011,0.0437))      # the bell follows the palms (user: it kept rising after the arms had locked); offset measured where the palms reach the head
        return dict(c=HB+ZU*(HH/2+HL),f=ZU)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['f']),cam=tuple(OPT.get('cd_cam',((2.45,YH-1.25,1.30),(0.0,YH+0.30,0.62),40))))

@ex
def one_arm_long_bar_row():
    # One-Arm_Long_Bar_Row (also Bent_Over_One-Arm_Long_Bar_Row): one end of a barbell in a landmine behind, the loaded end in front; standing
    # beside the bar, bent knees, hips back, chest up, the right hand on the bar just behind the plates with the arm long and the left hand on
    # the left thigh; pull the bar to the side of the waist by squeezing the shoulder blade back and bending the elbow, lower it
    OPT.setdefault('hingemax',40); OPT.setdefault('pronfix',1)
    YH=Y0+0.12; PZ=OPT.get('lb_pz',0.72); BX=-OPT.get('lb_bx',0.40); P=Vector((BX,Y0+OPT.get('lb_py',1.25),0.05))
    activate(('latissimus dorsi&right','teres major&right','rhomboid','transverse part of trapezius right','scapular spinal part of deltoid&right'),('biceps brachii right','brachialis right','brachioradialis right','longissimus','iliocostalis'))
    box('lmbase',(BX,P.y+0.06,0.025),(0.30,0.30,0.05),STEEL); cyl('lmpin',(BX,P.y,0.03),(BX,P.y,0.09),0.03,STEEL)
    bar=cyl('tbar',(0,0,0),(0,0,1),0.0145,KNURL); slv=cyl('tslv',(0,0,0),(0,0,1),0.025,STEEL)
    plates=[cyl('tpl',(0,0,0),(0,0,0.03),OPT.get('lb_pr',0.12),IRON) for _ in range(2)]; hubs=[cyl('thub',(0,0,0),(0,0,0.034),0.045,BOLT) for _ in range(2)]
    RH=[None]
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('lb_hip',52)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-22),'X')
        rot('spine3',R(OPT.get('lb_tw',6)*(1-e)),'Y')      # the working shoulder hangs a little lower at the bottom
        stand_legs(Y0-0.04,0.15,-1.0,0.08); g={}
        sh=PB['upperR'].head.copy(); T2=tf('spine2'); low=Vector((BX+OPT.get('lb_lx',0.10),sh.y-0.02,sh.z-OPT.get('lb_drop',0.555))); high=Vector((BX+OPT.get('lb_hx',0.05),(T2@Vector((0,0,0.95))).y+OPT.get('lb_hy',0.10),(T2@Vector((0,-0.20,OPT.get('lb_hzz',0.85)))).z))
        if RH[0] is None: RH[0]=(low-P).length
        H=P+(low.lerp(high,e)-P).normalized()*RH[0]; d=(H-P).normalized()
        g['R']=arm('R',-1,H,(-0.45,1.0,0.3),Vector((1,0,0)),sq=0.05,bar=tuple(d))
        if OPT.get('lbdbg'): km=(PB['index0R'].head+PB['little0R'].head)/2; v=km-H; v=v-d*v.dot(d); print('LBK knuckles-to-bar',round(v.length,3),'dir',tuple(round(x,2) for x in v.normalized()),'wrist-to-bar',round(((PB['handR'].head-H)-d*(PB['handR'].head-H).dot(d)).length,3))
        if OPT.get('lbdbg'): print('LBF index-H·d',round((PB['index0R'].head-H).dot(d),3),'little-H·d',round((PB['little0R'].head-H).dot(d),3),'thumbtip-H·d',round((PB['thumb2R'].tail-H).dot(d),3) if 'thumb2R' in PB else '-','palmside x',round((PB['index0R'].head-PB['handR'].head).x,3))
        if OPT.get('lbdbg'): print('LB H',tuple(round(x,3) for x in H),'d',tuple(round(x,2) for x in d),'KA',tuple(round(x,2) for x in KA['R']),'thumb',tuple(round(x,3) for x in PB['thumb1R'].tail) if 'thumb1R' in PB else '')
        thL=PB['thighL']; wr=thL.head.lerp(thL.tail,OPT.get('lb_rk',0.80))+Vector((0.0,-OPT.get('lb_rf',0.16),0.02))
        arm('L',1,wr,(1.0,0.2,-0.2),Vector((0,1,0)),grab=False)      # free hand on the front of the left thigh above the knee
        return dict(g=g,H=H,d=d)
    def update(st_,p):
        H=st_['H']; d=st_['d']; r0=RH[0]+OPT.get('lb_gap',0.15); setcyl(bar,P,P+d*r0); setcyl(slv,P+d*r0,P+d*(r0+0.30))      # a hand's width of bare bar between the fist and the sleeve (user: at 8 cm the fist sat against the plate hub and the grip could not be seen)
        for k,(pl,hb) in enumerate(zip(plates,hubs)): a_=r0+0.03+k*0.034; setcyl(pl,P+d*a_,P+d*(a_+0.03)); setcyl(hb,P+d*(a_-0.002),P+d*(a_+0.032))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lb_cam',((-2.55,Y0-1.55,1.45),(-0.10,Y0-0.05,0.60),40))))
