# ex_b17.py — batch 17 (exec'd by ex_an.py after ex_b16.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def one_arm_db_bench():
    # One_Arm_Dumbbell_Bench_Press: flat bench, one dumbbell pressed from the side of the chest to straight arm over the shoulder;
    # the free arm rests at the side
    OPT.setdefault('pronfix',1)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(*BENCH_ACT); db=dumbbell()
    def pose(p):
        st_=press_pose(PZ,YH,0,(0,-0.23-0.075,1.19),(0,0.0,0.53),0.30,0.175,(0.9,-0.5,-0.45),(0.9,-0.3,-0.2),p,'db')
        for b in ('upper','fore1','fore2','fore3','hand'): PB[b+'R'].matrix_basis=Matrix.Identity(4)      # the free arm from its rest roll every frame (aim() keeps the previous roll, so the twist drifted with p)
        upd(); shR=PB['upperR'].head.copy()
        arm('R',-1,shR+Vector((-OPT.get('ob_rx',0.14),-OPT.get('ob_ry',0.16),-OPT.get('ob_rz',0.50))),(-1.0,-0.2,0.0),tuple(OPT.get('ob_pd',(0,-1,0))),grab=False)      # free arm hangs beside the bench, relaxed
        return dict(g={'L':st_['g']['L']})
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

def _decline_scene(YH,PZ,a):
    """decline bench with leg rollers; body() poses pelvis, neck and hooked legs and returns the roller centres; rollers() places them"""
    t,n=_decline_bench(YH,PZ,a)
    kr=cyl('kroll',(0,0,0),(0,0,0.1),0.05,PAD); ar=cyl('aroll',(0,0,0),(0,0,0.1),0.042,PAD)
    kb_=beam('kbeam',(0,0,0),(0,0,1),0.05,STEEL); ab_=beam('abeam',(0,0,0),(0,0,1),0.05,STEEL); fb_=beam('fpost',(0,0,0),(0,0,1),0.05,STEEL)
    def body():
        reset(); rot('pelvis',R(-90)-a,'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(6),'X')
        K,A,u,sd=_decline_legs(YH,PZ); km=(K['L']+K['R'])/2; am=(A['L']+A['R'])/2; bi=((-u)+sd).normalized()
        return km+bi*OPT.get('dc_kr',0.24),am+Vector((0,-0.97,-0.22)).normalized()*OPT.get('dc_ar',0.095)+sd*(-0.05)
    def rollers(kc,ac):
        setcyl(kr,kc+Vector((-0.24,0,0)),kc+Vector((0.24,0,0))); setcyl(ar,ac+Vector((-0.22,0,0)),ac+Vector((0.22,0,0)))
        hi=Vector((0,YH,PZ))+n*0.232+t*(-0.12)
        setbeam(kb_,hi,kc+Vector((0,0,-0.03))); setbeam(ab_,kc+Vector((0,0,-0.03)),ac); setbeam(fb_,ac,Vector((ac.x,ac.y,0.0)))
    return body,rollers

@ex
def decline_db_fly():
    # Decline_Dumbbell_Flyes: legs hooked on a decline bench, dumbbells over the chest with palms in and a slight elbow bend; open the
    # arms out to the sides in a wide arc until the chest stretches, bring them back together
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a)
    activate(('sternocostal head of pectoralis major','abdominal part of pectoralis major'),('clavicular head of pectoralis major','clavicular part of&deltoid','biceps brachii','coracobrachialis'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); kc,ac=body(); g={}; ph=R(OPT.get('df_lo',74)*(1-e)+6*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=0.56
            w=sh+Vector((sgn*math.sin(ph)*L,0.03,math.cos(ph)*L))
            g[s]=arm(s,sgn,w,(sgn*0.35,0.35,-1.0),Vector((-sgn*math.cos(ph),0,math.sin(ph))))
        return dict(g=g,kc=kc,ac=ac)
    def update(st_,p):
        for s in 'LR': place(dbs[s],st_['g'][s],KA[s])
        rollers(st_['kc'],st_['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.55,YH-0.95,1.55),(0.0,YH+0.12,0.70),44))

@ex
def decline_smith_press():
    # Smith_Machine_Decline_Press: decline bench under a Smith machine, grip wider than the shoulders; the bar runs straight down the
    # rails to the lower chest and back up
    OPT.setdefault('pronfix',1)
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a)
    activate(('sternocostal head of pectoralis major','abdominal part of pectoralis major'),('clavicular head of pectoralis major','triceps brachii','anconeus','clavicular part of&deltoid'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); kc,ac=body(); shL,shR=shoulders(); sm=(shL+shR)/2
        if 'c' not in st0: st0['c']=tf('chest')@Vector((0,-0.268,OPT.get('ds_bz',1.25))); _smith_frame(st0['c'].y)
        c=Vector((0,st0['c'].y,st0['c'].z+(sm.z+OPT.get('ds_top',0.50)-st0['c'].z)*e)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.36,0,0)),(sgn*0.9,-0.6,-0.45+0.3*e),(0,-1,0.15),sq=0.05,bar=(1,0,0))
        return dict(g=g,kc=kc,ac=ac)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
        rollers(st_['kc'],st_['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.55,YH-0.95,1.65),(0.0,YH+0.12,0.80),44))

@ex
def smith_sldl():
    # Smith_Machine_Stiff-Legged_Deadlift: Smith bar in front of the thighs, overhand shoulder-width grip, knees soft and fixed; hinge
    # at the hips (hips go back) so the bar runs straight down the rails along the legs, then stand back up
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('short head of biceps femoris','adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def at(py,ee):
        reset(); rot('pelvis',R(2+OPT.get('ss_hip',72)*ee),'X'); move('pelvis',(0,py,0.81-0.05*ee)); rot('spine3',R(-3*ee),'X'); rot('neck',R(-34*ee),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,Y0-0.03,0.068),(sgn*0.15,-1,0.05),(sgn*0.10,-0.93,-0.36))
        return _shmid().y
    def pose(p):
        e=smooth(p)
        if 'cy' not in st0: st0['cy']=at(Y0,0.0)-OPT.get('ss_f',0.115); _smith_frame(st0['cy'])
        cy=st0['cy']; off=OPT.get('ss_f',0.115)*(1-e)+OPT.get('ss_f1',0.02)*e      # arms angle forward over the thighs standing, hang straight down in the hinge
        _bis(lambda py:at(py,e),Y0-0.10,Y0+0.50,cy+off); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); dy=sh.y-cy; L_=OPT.get('ss_L',0.57); z=sh.z-math.sqrt(max(L_*L_-dy*dy,0.01))
            g[s]=arm(s,sgn,(sgn*0.24,cy,z),(sgn*0.4,1,0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.75,Y0-1.85,1.35),(0.0,Y0+0.08,0.84),38))

@ex
def palm_in_db_press():
    # Standing_Palm-In_One-Arm_Dumbbell_Press: standing, one dumbbell at shoulder height in a neutral grip (palm toward the head),
    # elbow in front; press it straight up and lower it to a 90 deg elbow; the free hand holds a fixed handle for balance
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    db=dumbbell(0.05,0.065,0.07); PX=OPT.get('pp_px',-0.59); QX=PX-0.065
    box('upright',(QX,Y0-0.02,0.80),(0.05,0.05,1.60),STEEL); box('ubase2',(QX,Y0-0.02,0.025),(0.30,0.30,0.05),STEEL); cyl('uhandle',(PX,Y0-0.02,0.98),(PX,Y0-0.02,1.42),0.016,STEEL)
    box('ustub1',((PX+QX)/2,Y0-0.02,0.98),(0.065,0.03,0.03),STEEL); box('ustub2',((PX+QX)/2,Y0-0.02,1.42),(0.065,0.03,0.03),STEEL)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(2); g={}; sh=PB['upperL'].head.copy()
        lo=Vector((sh.x+OPT.get('pp_lx',0.03),sh.y-OPT.get('pp_ly',0.27),sh.z+OPT.get('pp_lz',0.18))); hi=Vector((sh.x+0.01,sh.y-0.04,sh.z+OPT.get('pp_top',0.56)))
        g['L']=arm('L',1,lo.lerp(hi,e),(0.25,-1.0,-0.5),(-1,0,0))
        shR=PB['upperR'].head.copy(); arm('R',-1,Vector((PX,Y0-0.02,shR.z-0.16)),(-0.3,1.0,-0.2),(1,0,0),sq=0.03,bar=(0,0,1))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((0.75,Y0-3.00,1.35),(-0.12,Y0,1.05),36))

@ex
def tuck_crunch():
    # Tuck_Crunch: lying on the floor, thighs vertical with the knees bent ~90 deg and the ankles crossed, arms crossed on the chest;
    # curl the shoulders off the floor, lower back stays down
    YH=Y0; PZ=0.142; floor_mat(YH+0.25)
    activate(('rectus abdominis',),('external oblique','internal oblique'))
    def pose(p):
        e=smooth(p); supine(PZ,YH)
        for b,k in (('spine2',9),('spine3',11),('chest',9)): rot(b,R(k*e*OPT.get('tc_k',1.1)),'X')
        rot('neck',R(6+12*e),'X')
        for sgn,s,dz in ((1,'L',OPT.get('tc_lz',0.20)),(-1,'R',0.0)):      # left shin rests across the right one
            aim('thigh'+s,(sgn*0.02,-0.06,1)); aim('shin'+s,(-sgn*OPT.get('tc_x',0.28),-1,dz)); aim('foot'+s,(-sgn*0.1,-0.55,0.85)); aim('toe'+s,(0,-0.6,0.8))
        Tc=tf('chest'); Rc=Tc.to_3x3()
        for sgn,s,hz,hy in ((1,'L',1.27,-0.33),(-1,'R',1.18,-0.31)):      # arms crossed: left forearm over the right one
            arm(s,sgn,Tc@Vector((-sgn*0.12,hy,hz)),Rc@Vector((sgn*0.6,-0.3,-1.0)),Rc@Vector((0,1,0)),grab=False,curl=FLAT)
            flat_hand(s,Rc@Vector((-sgn*0.75,0,0.66)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.35,1.15),(0.0,YH+0.10,0.40),42))

@ex
def cross_body_crunch():
    # Cross-Body_Crunch: lying, knees bent, hands behind the head; curl up and twist the right elbow toward the left knee while the left
    # knee comes in (p 0..0.5), then the left elbow to the right knee (0.5..1); cyclic, 'cycle2'
    YH=Y0; PZ=0.142; floor_mat(YH+0.25)
    activate(('external oblique','internal oblique','rectus abdominis'),('iliacus','psoas','rectus femoris'))
    def pose(p):
        t=p%1.0; kL=(1-math.cos(4*math.pi*t))/2 if t<0.5 else 0.0; kR=(1-math.cos(4*math.pi*(t-0.5)))/2 if t>=0.5 else 0.0; k=kL+kR
        supine(PZ,YH); tw=R(OPT.get('cb_tw',26))*(kL-kR)
        for b in ('spine2','spine3','chest'): rot(b,tw/3,(PB[b].tail-PB[b].head).normalized())      # right shoulder rises toward the left knee (and back)
        for b,kk in (('spine2',10),('spine3',12),('chest',10)): rot(b,R(kk*k),'X')
        rot('neck',R(OPT.get('cb_n0',26)+6*k),'X')      # head resting on the hands (from 6 deg the hands were 5 cm into the floor)
        for sgn,s,kk in ((1,'L',kL),(-1,'R',kR)):
            hip=PB['thigh'+s].head.copy(); a0=Vector((sgn*0.14,hip.y-0.42,0.07)); a1=Vector((sgn*0.10,hip.y-OPT.get('cb_ay',0.20),OPT.get('cb_az',0.34)))
            leg(s,sgn,a0.lerp(a1,kk),(sgn*0.2,-0.4,1.0),Vector((sgn*0.05,-0.93,-0.36)).lerp(Vector((0,-0.55,-0.2)),kk))
        Th=tf('head')
        for sgn,s in ((1,'L'),(-1,'R')):      # hands loosely behind the head, elbows out (as in sit_up)
            w=Th@Vector((sgn*0.055,OPT.get('su_hy',0.075),OPT.get('su_hz',1.55)))
            arm(s,sgn,w,(Th.to_3x3()@Vector((sgn*1.0,-0.35,0.1))),Th.to_3x3()@Vector((-sgn*0.3,-1.0,0.0)),grab=False,tw=R(OPT.get('su_tw',172)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.45,1.30),(0.0,YH+0.10,0.32),42))

@ex
def standing_conc_curl():
    # Standing_Concentration_Curl: hinged forward with soft knees, the free hand on the thigh; the working arm hangs straight down,
    # elbow out; curl the dumbbell up toward the shoulder keeping the upper arm still, lower it back
    OPT.setdefault('hingemax',40); OPT.setdefault('pronfix',1)
    YH=Y0+0.12; PZ=0.75
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    db=dumbbell(0.05,0.06,0.07)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('sc_hip',55)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-24),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,Y0-0.03,0.068),(sgn*0.25,-1,0.1),(sgn*0.12,-0.93,-0.36))
        lu,lf=_arm_len(); sh=PB['upperL'].head.copy(); E_=sh+Vector((OPT.get('sc_ex',0.03),0,-lu))
        d=Vector((-OPT.get('sc_in',0.35),-1.0,0)).normalized(); ZU=Vector((0,0,1)); th=R(OPT.get('sc_t0',14)+OPT.get('sc_rng',122)*e)
        f=(d*math.sin(th)-ZU*math.cos(th)).normalized(); pd=(d*math.cos(th)+ZU*math.sin(th)).normalized()      # palm faces the flexion side all the way (supinated, no twist)
        W=E_+f*lf; gp=W+f*0.062; g={}
        for _ in range(4):      # fist target so the WRIST lands at E_+f*lf: the elbow stays put (the upper arm drifted 37 deg without it)
            g['L']=arm('L',1,gp,E_-(sh+W)/2-d*0.03,pd,sq=0.04); gp=gp+(W-PB['handL'].head)      # pole at the wanted elbow, biased away from the curl side (a near-straight arm lost its elbow side)
        thR=PB['thighR']; wr=thR.head.lerp(thR.tail,OPT.get('k1_rk',0.80))+Vector((0.0,-OPT.get('k1_rf',0.16),0.02))      # free hand on the front of the thigh above the knee
        arm('R',-1,wr,(-1.0,0.2,-0.2),Vector((0,1,0)),grab=False)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.35,Y0-1.65,1.30),(0.0,Y0+0.05,0.70),40))

@ex
def two_arm_db_preacher():
    # Two-Arm_Dumbbell_Preacher_Curl: upper arms on the preacher pad, a dumbbell in each hand, palms up; lower until the arms are almost
    # straight, curl back to shoulder height
    PZ=0.60; YH=Y0
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}; built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(OPT.get('tp_lean',14)); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        th=R(OPT.get('tp_t0',14)+OPT.get('tp_rng',112)*e); g={}; els={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.12,0,0))).normalized(); E_=sh+u*PB['upper'+s].bone.length
            f=U*math.cos(th)+V*math.sin(th); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; mid_=(sh+E_+f*lf_)/2
            pd=V*math.cos(th)-U*math.sin(th)
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,pd,sq=0.04); els[s]=E_
        if 'pad' not in built:
            m=(els['L']+els['R'])/2; nd=Vector((0,0.69,-0.72)).normalized(); c=m-U*0.08+nd*OPT.get('tp_pad',0.085)
            box('ppad',tuple(c),(0.52,0.07,0.36),PAD,(R(-46),0,0))
            for sx in (1,-1): box('ppost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('pfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL); box('pstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)
            built['pad']=c
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.65,1.45),(0.0,YH-0.30,0.85),40))

@ex
def one_arm_db_tri_ext():
    # Standing_One-Arm_Dumbbell_Triceps_Extension: standing, one dumbbell overhead at arm's length, upper arm by the head and still;
    # lower the bell in a half circle behind the head until the forearm nears the biceps, extend back up; free hand on the waist
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    db=dumbbell(0.045,0.055,0.06); ZU=Vector((0,0,1)); YB=Vector((0,1,0)); xs=Vector((1,0,0))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(OPT.get('ot_sp',6)); rot('neck',R(OPT.get('ot_neck',8)),'X')
        lu,lf=_arm_len(); sh=PB['upperL'].head.copy()
        u=(ZU+YB*OPT.get('ot_ub',0.06)-xs*OPT.get('ot_in',0.10)).normalized(); E_=sh+u*lu
        bk=(u.cross(xs)).normalized()
        if bk.dot(YB)<0: bk=-bk
        th=R(OPT.get('ot_t0',6)+OPT.get('ot_rng',124)*e); f=(u*math.cos(th)+bk*math.sin(th)).normalized(); pd=-xs      # neutral grip, palm toward the head: palm forward overhead needs more than full pronation (twist clamped at 172)
        g={'L':arm('L',1,E_+f*(lf+0.062),u+xs*0.3-YB*0.2,pd,sq=0.04,via=(tf('chest').to_3x3()@Vector((0,-1,0))))}
        TP=tf('pelvis'); w=TP@Vector((-0.175,Y0-0.035,0.985)); arm('R',-1,w,(-1.0,0.35,0.0),(1,0,0),grab=False); flat_hand('R',(0.15,-0.85,-0.5))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.30,Y0+1.55,1.70),(0.0,Y0-0.02,1.28),34))      # from behind: the bell behind the head is visible; whole bell in frame at the top
