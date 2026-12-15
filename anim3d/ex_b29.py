# ex_b29.py — batch 29 (exec'd by ex_an.py after ex_b28.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def bradford_rocky_press():
    # Bradford_Rocky_Presses: sitting on a military press bench, wide overhand grip; press the bar from the front of the shoulders over
    # the head and lower it behind the head, press it back over and lower it to the front; alternate (cycle: p=0 front, p=0.5 behind)
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',60); OPT.setdefault('hinge',1); OPT.setdefault('bf_tw',110)      # as standing_bradford_press: fixed forearm, the humerus rolls
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior','supraspinatus'))
    bb=barbell(0.20,1.0,1); YH=Y0; ST=0.45; PZ=ST+0.13; _military_bench(YH,ST,OPT.get('mb_bz',1.02))
    def pose(p):
        reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,PZ))
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.24,YH-0.46,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        sm=_shmid(); q=2*p if p<=0.5 else 2-2*p; t=smooth(q); g={}
        P0=Vector((0,sm.y-0.17,sm.z+0.10)); P1=Vector((0,sm.y-0.19,sm.z+0.42)); P2=Vector((0,sm.y+0.12,sm.z+0.60)); P3=Vector((0,sm.y+0.10,sm.z+0.18))
        c=P0*(1-t)**3+P1*3*t*(1-t)**2+P2*3*t*t*(1-t)+P3*t**3
        k=smooth(min(1.0,max(0.0,(t-0.30)/0.40))); rot('neck',R(-8+22*k),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('bf_w',0.33),0,0)),Vector((sgn*0.45,-1.0,-0.7)).lerp(Vector((sgn*1.0,0.3,-0.7)),t),(0,-1,0.25),bar=(1,0,0),tw=R(OPT['bf_tw']))      # grip wider than the shoulders
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('bf_cam',((2.45,Y0-2.05,1.40),(0.0,Y0,0.98),42))))

@ex
def lying_one_arm_lateral_raise():
    # Lying_One-Arm_Lateral_Raise: chest down on a high flat bench, the free hand holding the bench leg; the dumbbell hangs with the
    # palm toward the body and a soft elbow; raise it out to the side until the elbow is at shoulder height, lower it
    OPT.setdefault('pronfix',1)
    activate(('acromial part of deltoid&left','scapular spinal part of deltoid&left'),('supraspinatus&left','transverse part of trapezius&left','infraspinatus&left'))
    BT=OPT.get('ol_bt',0.80); PZ=BT+0.115; YH=Y0; flat_bench(YH+0.22,BT,L=0.96); db=dumbbell(0.045,0.06,0.06)
    LY=YH+0.22-0.48+0.12      # head-end leg of the bench
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-22),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.75,BT+0.06),(0,0,-1),(0,0.95,-0.30))      # legs straight along the bench
        a=R(OPT.get('ol_a0',10)+OPT.get('ol_rng',76)*e); sh=PB['upperL'].head.copy(); L=OPT.get('ol_L',0.54)      # soft elbow: never at full reach
        w=sh+Vector((0.03+math.sin(a)*L,0.0,-math.cos(a)*L))
        g['L']=arm('L',1,w,(0.3,0.25,1.0),Vector((-math.cos(a),0,-math.sin(a))),sq=0.04)
        arm('R',-1,Vector((-0.045,LY,BT-OPT.get('ol_lz',0.30))),(-1.0,0.3,0.3),Vector((1,0,0)),sq=0.04,bar=(0,0,1))      # right fist round the bench leg
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=tuple(OPT.get('ol_cam',((2.45,YH-1.85,1.40),(0.0,YH-0.35,0.70),42))))

@ex
def reverse_flyes_ext_rotation():
    # Reverse_Flyes_With_External_Rotation: chest and stomach on a 30 deg incline bench, dumbbells hanging in front with a soft elbow,
    # palms down (back); raise them out to the sides in an arc up to head level while turning the palms to face forward (external
    # rotation 90 deg), squeeze the shoulder blades, lower back
    OPT.setdefault('pronfix',1)
    activate(('scapular spinal part of deltoid','infraspinatus','teres minor'),('rhomboid','transverse part of&trapezius','acromial part of deltoid'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}; built={}
    def pose(p):
        e=smooth(p); Tc=_prone_incline(built,TH=R(OPT.get('rf_th',58))); g={}; Rc=Tc.to_3x3(); fw=(Rc@Vector((0,0,1))).normalized()      # fw: along the torso toward the head
        a=R(OPT.get('rf_a0',8)+OPT.get('rf_rng',80)*e); L=OPT.get('rf_L',0.54)
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,OPT.get('rf_ret',14)*e,0)      # blades squeeze at the top
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*(0.03+math.sin(a)*L),0.0,-math.cos(a)*L))
            pd=Vector((0,1,0)).lerp(fw,e).normalized()      # palm back (pronated) -> palm toward the head side (external rotation)
            g[s]=arm(s,sgn,w,(sgn*0.3,0.25,1.0),pd,sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=tuple(OPT.get('rf_cam',((1.55,Y0-2.30,1.55),(0.0,Y0+0.05,0.75),40))))

@ex
def lying_cg_bar_curl_high_pulley():
    # Lying_Close-Grip_Bar_Curl_On_High_Pulley: on a flat bench with the head toward a high pulley, straight bar in an underhand
    # shoulder-width grip, arms straight up over the shoulders; only the forearms move: curl the bar down in an arc toward the chin, back
    OPT.setdefault('pronfix',1)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    ty=YH+OPT.get('hc_ty',1.45); H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.13,H-0.11)); beam('arm',(0,ty,H),(0,ty-0.18,H),0.07,STEEL); pulley(tuple(PP))
    bar=cyl('cbar',(-0.26,0,0),(0.26,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; lu,lf=_arm_len()
        th=R(OPT.get('hc_min',18)+OPT.get('hc_rng',105)*e); A=R(OPT.get('hc_at',20)+(OPT.get('hc_a',32)-OPT.get('hc_at',20))*e)      # p=0 arms up (18 deg soft elbow), p=1 bar near the chin
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((0,-math.sin(A),math.cos(A))); E_=sh+u*lu+Vector((-sgn*0.02,0,0))
            ph=-A+th; f=Vector((0,math.sin(ph),math.cos(ph))); pd=Vector((0,math.cos(ph),-math.sin(ph)))      # palm on the flexion side (toward the face)
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=Vector((0,1,0)),bar=(1,0,0))
        return dict(g=g)
    cu=_cable_upd(st,PP,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2,k=0.6)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; setcyl(bar,c+Vector((-0.26,0,0)),c+Vector((0.26,0,0))); cu(st_,p)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hc_cam',((2.55,YH-1.10,1.55),(0.0,YH+0.55,0.85),42))))

def _bar_lean(BZ,HX,TYG,pole,pdir,f0,f1,bx_tw,cam):
    """body straight from the toes, leaning on a fixed bar at height BZ (fists at +-HX); the body tilts so the shoulder-to-fist
    distance matches an elbow bend of f0 (p=0) .. f1 (p=1); toes placed so the arm is perpendicular to the body at p=0 (+TYG)"""
    OPT.setdefault('pronfix',1)
    HY=Y0-0.20; C_={}; lu,lf=_arm_len()
    cyl('lbar',(-0.70,HY,BZ),(0.70,HY,BZ),RB,KNURL)
    for sx in (1,-1): box('lupr',(sx*0.74,HY,BZ/2+0.03),(0.06,0.06,BZ+0.06),STEEL); box('lbase',(sx*0.74,HY,0.025),(0.12,0.60,0.05),STEEL)      # short stands: tall uprights hid the leaning body from the side
    def body(beta,TY):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,0.046-toe.z)))
        return PB['upperL'].head.copy()
    G=lambda: Vector((HX,HY,BZ))
    def solve(e_,TY):
        c=_chord(lu,lf+0.062,f0+(f1-f0)*e_)
        _bisect(lambda b: (body(b,TY)-G()).length,R(5),R(85),c)
    def pose(p):
        e=smooth(p)
        if 'TY' not in C_:
            def perp(TY):
                solve(0.0,TY); sh=PB['upperL'].head; toe=(PB['toeL'].tail+PB['toeR'].tail)/2; return (sh-G()).normalized().dot((sh-toe).normalized())
            C_['TY']=_bis(perp,Y0+0.3,Y0+2.0,TYG,n=16)
        solve(e,C_['TY']); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*HX,HY,BZ)),(sgn*pole[0],pole[1],pole[2]),pdir,sq=0.04,bar=(1,0,0),tw=bx_tw)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=cam)

@ex
def body_tricep_press():
    # Body_Tricep_Press: a bar in a rack at chest height, shoulder-width overhand grip, feet together a yard back, body straight and
    # leaning on straight arms; bend the elbows to lower the head toward the bar, extend back
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','rectus abdominis','clavicular part of&deltoid'))
    return _bar_lean(OPT.get('bt_bz',1.05),0.20,OPT.get('bt_perp',0.05),(0.25,0.3,-1.0),(0,-0.5,-1),18,OPT.get('bt_f1',105),None,tuple(OPT.get('bt_cam',((2.65,Y0-0.95,1.40),(0.0,Y0+0.38,0.82),40))))      # camera between the uprights' line and the front: the near upright hid the body

@ex
def incline_pushup_reverse_grip():
    # Incline_Push-Up_Reverse_Grip: hands palms up on a Smith bar at hip height, shoulder width, body straight from the heels; lower the
    # chest to the bar bending the elbows along the body, press back up
    activate(('pectoralis major',),('triceps brachii','clavicular part of&deltoid','biceps brachii','rectus abdominis'))
    return _bar_lean(OPT.get('ir_bz',0.86),0.22,OPT.get('ir_perp',0.10),(0.35,1.0,-0.2),(0,0.5,1),18,OPT.get('ir_f1',95),None,tuple(OPT.get('ir_cam',((2.65,Y0-0.95,1.30),(0.0,Y0+0.38,0.68),40))))

@ex
def bb_hack_squat():
    # Barbell_Hack_Squat: barbell held behind the legs at arm's length, overhand shoulder-width grip (palms back), feet shoulder width;
    # squat with the torso upright until the thighs are about parallel, the bar sliding down behind the legs, stand back up
    OPT.setdefault('devmax',50); OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus'),('gluteus maximus','adductor magnus','soleus','descending part of&trapezius'),through=ERECT)
    bb=barbell(0.20,1.0,1)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('hs_dz',0.30)*e; py=Y0+0.02+OPT.get('hs_dy',0.10)*e
        rot('pelvis',R(3+OPT.get('hs_hip',22)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-8*e),'X'); rot('chest',R(-4*e),'X'); rot('neck',R(-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,Y0-0.04,0.068),(sgn*0.40,-1,0.1),(sgn*0.25,-0.90,-0.36))
        hm=(PB['thighL'].head+PB['thighR'].head)/2; g={}; Rr=OPT.get('hs_reach',0.575)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); x=sgn*OPT.get('hs_x',0.24); y=hm.y+OPT.get('hs_by',0.17)
            dz=math.sqrt(max(0.01,Rr*Rr-(x-sh.x)**2-(y-sh.y)**2)); g[s]=arm(s,sgn,Vector((x,y,sh.z-dz)),(sgn*0.6,0.4,0.6),(0,1,0),sq=0.04,bar=(1,0,0))      # arms straight down behind, bar just behind the glutes and thighs
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('hs_cam',((2.55,Y0+1.35,1.25),(0.0,Y0+0.05,0.75),40))))

@ex
def spell_caster():
    # Spell_Caster: standing with a wide stance, a dumbbell in each hand (overhand), arms straight; swing both dumbbells together from
    # beside one hip across the front to beside the other hip, turning the torso; alternate (cycle: p=0 right hip, p=0.5 left hip)
    OPT.setdefault('pronfix',1)
    activate(('external oblique','internal oblique'),('rectus abdominis','transversus abdominis','clavicular part of&deltoid'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        reset(); stand_legs(wx=0.22); c2=math.cos(2*math.pi*p); tw=R(-OPT.get('sc_tw',34)*c2)      # + turns the chest to the left
        for b in ('spine1','spine2','spine3','chest'): rot(b,tw/4,(PB[b].tail-PB[b].head).normalized())
        rot('neck',-tw*0.4,'Z'); g={}
        hx=-OPT.get('sc_A',0.21)*c2; H=Vector((hx,Y0-OPT.get('sc_fy',0.24)-0.06*(1-c2*c2),OPT.get('sc_z',0.95)+0.06*(1-c2*c2)))      # a shallow arc in front of the hips
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,H+Vector((sgn*0.085,0,0)),tuple(v*(sgn if i==0 else 1) for i,v in enumerate(OPT.get('sc_pole',(1.0,0.2,0.0)))),(0,1,0),sq=0.04,bar=(1,0,0))      # palms toward the body, bells side by side and level
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=tuple(OPT.get('sc_cam',((1.25,Y0-2.85,1.35),(0.0,Y0-0.05,0.95),40))))

@ex
def cable_iron_cross():
    # Cable_Iron_Cross: standing between two high pulleys, a handle in each hand, arms straight out to the sides in a T; pull the arms
    # straight down to the sides, return
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','sternocostal head of pectoralis major'),('teres major','long head of triceps brachii','abdominal part of pectoralis major'))
    ZP=OPT.get('ic_zp',2.00); st={}; pp={}
    for sx in (1,-1): st[sx],pp[sx]=_side_tower(sx,Y0+0.10,ZP)
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.16); spine(2); g={}
        a=R(OPT.get('ic_a0',88)-OPT.get('ic_rng',72)*e); L=OPT.get('ic_L',0.54)      # 88 deg (T) -> 16 deg (by the sides), soft elbows
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*math.sin(a)*L,-0.03,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.2,1.0,-0.3),Vector((-sgn*math.cos(a),0,-math.sin(a))),sq=0.04)      # palms down in the T, toward the body at the bottom
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,k=0.6),cam=tuple(OPT.get('ic_cam',((1.20,Y0-3.20,1.45),(0.0,Y0,1.20),40))))
