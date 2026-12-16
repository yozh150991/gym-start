# ex_b26.py — batch 26 (exec'd by ex_an.py after ex_b25.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _incline_bb_raise(smith):
    """barbell held straight over the shoulders on a 35 deg incline bench; protract the shoulder blades to lift it"""
    activate(('serratus anterior',),('pectoralis minor','clavicular part of deltoid','clavicular head of pectoralis major'))
    ST=0.45; PZ=ST+0.13; YH=Y0; A=OPT.get('is_ang',35); incline_bench(Vector((0,YH,PZ)),ST,A); bb=barbell(0.15,0.90,1); st0={}
    sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)} if smith else None
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(10),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,-OPT.get('is_pro',22)*e,0)
        shL,shR=shoulders(); sm=(shL+shR)/2; c=sm+Vector((0,0.0,OPT.get('ib_h',0.575)))
        if smith:
            if 'c' not in st0: st0['c']=c.copy(); _smith_frame(c.y)
            c=Vector((0,st0['c'].y,c.z))      # the Smith bar only runs straight up and down
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('ib_w',0.25),0,0)),(sgn*0.6,0.4,0.0),(0,-1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        if smith:
            for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.15,YH-1.75,1.75),(0.0,YH+0.25,1.05),42))

@ex
def bb_incline_shoulder_raise():
    # Barbell_Incline_Shoulder_Raise: lying back on an incline bench, barbell held straight up over the shoulders a little wider than
    # shoulder width; with locked arms raise the shoulders off the bench (shoulder blades forward), lower back
    return _incline_bb_raise(False)

@ex
def smith_incline_shoulder_raise():
    # Smith_Incline_Shoulder_Raise: the same in a Smith machine, the bar on its rails over the shoulders
    return _incline_bb_raise(True)

@ex
def bent_arm_bb_pullover():
    # Bent-Arm_Barbell_Pullover: lying on a flat bench, barbell at shoulder width over the chest with bent arms; lower it in an arc
    # behind the head until the chest stretches, bring it back over the chest keeping the elbow bend
    OPT.setdefault('pronfix',1); OPT.setdefault('shr',[0.06,0.13])
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('latissimus dorsi','sternocostal head of pectoralis major'),('long head of triceps brachii','serratus anterior','teres major'))
    bb=barbell(0.15,0.72,1)
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        a=R(OPT.get('bp_a0',82)-OPT.get('bp_rng',76)*e); Rr=OPT.get('bp_r',0.49)      # p=0 behind the head, p=1 over the chest; arms stay bent
        sm=(PB['upperL'].head+PB['upperR'].head)/2; d=Vector((0,math.sin(a),math.cos(a))); H=sm+d*Rr
        via=tf('chest').to_3x3()@Vector((0,-1,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,H+Vector((sgn*OPT.get('bp_w',0.22),0,0)),(sgn*1.0,0.0,-0.3),Vector((0,-math.cos(a),math.sin(a))),sq=0.03,bar=(1,0,0),via=via)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.45,YH-1.05,1.60),(0.0,YH+0.40,0.75),44))

@ex
def lying_high_bench_bb_curl():
    # Lying_High_Bench_Barbell_Curl: face down on a tall flat bench, upper chest over its end, barbell in an underhand shoulder-width
    # grip hanging straight down; curl it toward the forehead with the upper arms still, lower back
    OPT.setdefault('pronfix',1)
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    BT=OPT.get('hb_bt',0.80); PZ=BT+0.115; YH=Y0; flat_bench(YH+0.22,BT,L=0.96); bb=barbell(0.15,0.72,1)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-22),'X'); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.75,BT+0.06),(0,0,-1),(0,0.95,-0.30))      # legs straight along the bench
        th=R(OPT.get('hb_t0',10)+OPT.get('hb_rng',114)*e); ZU=Vector((0,0,1)); Fw=Vector((0,-1,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.02,0,-lu)); f=(Fw*math.sin(th)-ZU*math.cos(th)).normalized(); pd=(Fw*math.cos(th)+ZU*math.sin(th)).normalized()
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=Fw,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.45,YH-1.55,1.35),(0.0,YH-0.20,0.70),42))

@ex
def straight_raises_incline():
    # Straight_Raises_on_Incline_Bench: chest on an incline bench, barbell in an overhand grip hanging straight down; raise it out in
    # front of the head on straight arms, lower back
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid',),('acromial part of deltoid','descending part of&trapezius','serratus anterior','ascending part of&trapezius'))
    bb=barbell(0.15,0.72,1); built={}
    def pose(p):
        e=smooth(p); _prone_incline(built); g={}; a=R(OPT.get('sr_a0',4)+OPT.get('sr_rng',104)*e); L=0.58
        shL,shR=shoulders(); sm=(shL+shR)/2; c=sm+Vector((0,-math.sin(a)*L,-math.cos(a)*L)); via=tf('chest').to_3x3()@Vector((0,-1,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.21,0,0)),(sgn*0.7,0.3,-0.4),Vector((0,math.cos(a),-math.sin(a))),bar=(1,0,0),via=via)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.45,Y0-1.85,1.45),(0.0,Y0-0.10,0.75),40))

@ex
def zottman_preacher_curl():
    # Zottman_Preacher_Curl: upper arms on the preacher pad, dumbbells at shoulder height palms down; lower them palms down, at the
    # bottom turn the palms up, curl up palms up, at the top turn them down again (one full rep per cycle, 'cycle1')
    OPT.setdefault('pronfix',1)
    PZ=0.60; YH=Y0
    activate(('brachioradialis','biceps brachii','brachialis'),('extensor carpi radialis','flexor carpi','pronator teres'))
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}; built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized()
    def pose(p):
        t=p%1.0; k=1-_seg(t,0.0,0.38)+_seg(t,0.52,0.86); twd=160-180*_seg(t,0.38,0.52)+180*_seg(t,0.86,1.0)      # k: curl amount; palms down 160 / up -20
        reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(14); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        th=R(14+112*k); g={}; els={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.12,0,0))).normalized(); E_=sh+u*lu; els[s]=E_
            f=U*math.cos(th)+V*math.sin(th); pd=V*math.cos(th)-U*math.sin(th)
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=V,tw=R(twd))
        if 'pad' not in built:
            m=(els['L']+els['R'])/2; nd=Vector((0,0.69,-0.72)).normalized(); c=m-U*0.08+nd*0.085
            box('ppad',tuple(c),(0.52,0.07,0.36),PAD,(R(-46),0,0))
            for sx in (1,-1): box('ppost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('pfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL); box('pstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)
            built['pad']=c
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.65,1.45),(0.0,YH-0.30,0.85),40))

@ex
def oblique_crunches():
    # Oblique_Crunches: lying with the calves up on a bench, right hand beside the head, left arm on the floor; curl the right shoulder
    # up and across toward the left knee, lower back
    OPT.setdefault('pronfix',1)      # the floor hand twisted to -155 (supination past the limit)
    YH=Y0; PZ=0.142; floor_mat(YH+0.20); built={}
    activate(('external oblique right','internal oblique left'),('rectus abdominis','external oblique left'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); tw=R(OPT.get('oc_tw',24))*e
        for b in ('spine2','spine3','chest'): rot(b,tw/3,(PB[b].tail-PB[b].head).normalized())      # right shoulder turns up toward the left knee
        for b,kk in (('spine2',9),('spine3',11),('chest',9)): rot(b,R(kk*e),'X')
        rot('neck',R(OPT.get('oc_n0',26)+4*e),'X')      # head resting on the hand (from 8 deg the hand was 5 cm into the floor)
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); A=Vector((sgn*0.12,hip.y-0.40,OPT.get('oc_bz',0.40)+0.075))
            if 'bench' not in built: built['bench']=1; box('obench',(0,hip.y-0.46,OPT.get('oc_bz',0.40)/2),(0.62,0.32,OPT.get('oc_bz',0.40)),PAD)
            leg(s,sgn,A,(sgn*0.1,0.0,1.0),(sgn*0.05,-0.40,0.92))      # calves resting on the bench, knees bent ~90 deg
        Th=tf('head'); Rh=Th.to_3x3()
        arm('R',-1,Th@Vector(tuple(OPT.get('oc_hand',(-0.075,0.075,1.55)))),Rh@Vector((-1.0,-0.35,0.1)),Rh@Vector((0.3,-1.0,0.0)),grab=False)      # hand behind the head (as in sit_up), elbow out
        shL=PB['upperL'].head.copy(); arm('L',1,Vector((0.30,shL.y-0.30,OPT.get('oc_lz',0.06))),(1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand('L',(0.05,-1,0.0))      # palm on the mat, not 14 mm under it
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.25,YH-1.55,1.30),(0.0,YH+0.05,0.35),42))

@ex
def jackknife_situp():
    # Jackknife_Sit-Up: lying flat, arms stretched overhead, legs straight; fold at the waist lifting the straight legs (~40 deg) and the
    # torso and arms to meet over the hips, lower back
    OPT.setdefault('pronfix',1)
    YH=Y0; PZ=0.142; floor_mat(YH+0.15)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','rectus femoris','tensor fasciae'))
    C_={}
    def pose(p):
        e=smooth(p); supine(PZ,YH); upd(); H0=(PB['thighL'].head+PB['thighR'].head)/2
        supine(PZ,YH,OPT.get('jk_hip',42)*e); upd(); H1=(PB['thighL'].head+PB['thighR'].head)/2
        P=PB['pelvis'].head.copy(); move('pelvis',P+(H0-H1)); upd()      # torso turns about the hip joints
        for b,k in (('spine2',8),('spine3',10),('chest',8)): rot(b,R(k*e),'X')
        rot('neck',R(6+12*e),'X')
        lg=R(OPT.get('jk_leg',40)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); A=hip+Vector((sgn*0.02,-math.cos(lg)*0.76,math.sin(lg)*0.76)); A.z=max(A.z,0.075)
            leg(s,sgn,A,(sgn*0.05,0,1),Vector((sgn*0.05,-0.30,0.95)).lerp(Vector((sgn*0.05,-0.85,0.5)),e))
        Tc=tf('chest'); via=Tc.to_3x3()@Vector((0,-1,0)); ld=Vector((0,-math.cos(lg),math.sin(lg)))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); f0=0.0; f1=math.atan2(ld.z+OPT.get('jk_up',0.15),ld.y); fi=f0+(f1-f0)*e      # arm swings in an arc over the face: overhead on the floor -> parallel to the legs
            w=sh+Vector((sgn*OPT.get('jk_ox',0.10)*(1-e)-sgn*0.04*e,math.cos(fi)*0.57,math.sin(fi)*0.57)); w.z=max(w.z,0.06)
            arm(s,sgn,w,(sgn*0.8,0.0,-0.5),Vector((-sgn,0,0)),curl=FLAT,grab=False,via=via,tw=R(OPT.get('jk_tw',90)))      # thumbs up the whole way
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.40,1.25),(0.0,YH+0.10,0.40),40))

@ex
def butt_ups():
    # Butt-Ups: forearm plank; raise the hips toward the ceiling into a high pike squeezing the abs, lower back to the plank (forearms
    # and toes stay put)
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1)      # humeral roll follows the elbow hinge: the planted forearms keep one twist (172) instead of turning 172 -> 126
    box('mat',(0,Y0-0.25,0.006),(0.66,1.95,0.012),MATM,None,0.003)
    activate(('rectus abdominis','external oblique'),('iliacus','psoas','serratus anterior','clavicular part of&deltoid','rectus femoris'))
    C_={}
    def plank_body(beta,P):
        reset(); rot('pelvis',beta,'X'); move('pelvis',P); rot('neck',R(-10),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('foot'+s,(0,-0.22,-0.97)); aim('toe'+s,(0,-1,0.12)); rot('clav'+s,R(sgn*-6),'Z')
    def pose(p):
        e=smooth(p)
        if 'S' not in C_:
            plank_body(R(80),Vector((0,Y0,0.238))); upd(); hm=(PB['thighL'].head+PB['thighR'].head)/2; C_['S']=_shmid(); C_['A']=(PB['shinL'].tail+PB['shinR'].tail)/2
            C_['lt']=(C_['S']-hm).length; C_['ll']=(C_['A']-hm).length; C_['el']={s:PB['upper'+s].head.copy() for s in 'LR'}
            if OPT.get('budbg'): print('BU S0',tuple(round(v,3) for v in C_['S']),'lu %.3f'%PB['upperL'].bone.length,'A',tuple(round(v,3) for v in C_['A']))
        lu,lf=_arm_len(); EZ=OPT.get('bu_ez',0.066); Em=Vector((0,C_['S'].y,EZ)); gm=R(OPT.get('bu_g',45)*e)
        S=Em+Vector((0,math.sin(gm),math.cos(gm)))*lu; A=C_['A']; lt=C_['lt']; ll=C_['ll']      # elbows stay planted: the shoulders swing back on the upper-arm arc round them (user: arms went through the floor when the shoulders slid 24 cm back)
        d=(S-A).length; a=(ll*ll-lt*lt+d*d)/(2*d); h=math.sqrt(max(0.0,ll*ll-a*a)); u=(S-A)/d; up=Vector((0,0,1)); up=(up-up.dot(u)*u).normalized()
        H=A+u*a+up*h      # hip on the two-circle intersection (toes fixed, torso and legs rigid)
        td=(S-H).normalized(); beta=math.atan2(-td.y,td.z)
        plank_body(beta,Vector((0,Y0,0.238))); upd(); hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(H-hm)); upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,Vector((sgn*0.10,A.y,A.z+OPT.get('bu_az',0.05))),(0,-1,-1.0),(0,-0.22,-0.97)); aim('toe'+s,(0,-1,0.12))      # ankles raised 5 cm: the toes were 4.5 cm into the floor
            sh=PB['upper'+s].head.copy(); E_=Vector((sgn*OPT.get('bu_ex',0.17),Em.y,EZ)); E_=sh+(E_-sh).normalized()*lu
            W=E_+Vector((sgn*-0.02,-1,0)).normalized()*lf; W.z=OPT.get('bu_wz',0.045)      # forearm flat on the mat ahead of the elbow
            _flat_palm(s,sgn,W,Vector((sgn*-0.10,-1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-0.012-OPT.get('bu_lift',0.024),E_-(sh+W)/2,(0,0,-1),bar=(1,0,0))      # palms flat on the mat (curled fists went 4 cm into the floor; the palm skin sits ~2.4 cm under the sampled palm points)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.75,Y0-1.65,1.05),(0.0,Y0-0.15,0.40),50))

@ex
def bb_step_ups():
    # Barbell_Step_Ups: barbell on the upper back behind a low platform; step up with the left leg, drive through the heel to stand on
    # it and bring the right foot up beside it
    OPT.setdefault('devmax',50)
    H=0.38; box('box',(0.0,Y0-0.36,H/2),(0.60,0.42,H),GREY,None,0.012)
    activate(('rectus femoris','vastus','gluteus maximus'),('iliacus','psoas','long head of biceps femoris','semitendinosus','gastrocnemius'))
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset()
        pz=OPT.get('su_z0',0.82)+(H+OPT.get('su_top',0.825)-OPT.get('su_z0',0.82))*e; py=(Y0-0.04)+(-0.33)*e; lean=R(14*(1-e)+3*e)
        rot('pelvis',lean,'X'); move('pelvis',(0,py,pz)); rot('neck',R(-lean*0.6),'X')
        leg('L',1,(0.13,Y0-0.38,H+0.068),(0.15,-1,0.2),(0.06,-0.93,-0.36))
        k=max(0.0,min(1.0,(e-0.15)/0.85)); ky=smooth(max(0.0,min(1.0,(k-0.25)/0.75))); kz=smooth(min(1.0,k/0.55))
        A=Vector((-0.13,(Y0+0.06)+(-0.44)*ky,0.068+(H+0.07)*kz-0.07*smooth(max(0.0,(k-0.75)/0.25))))
        sw=math.sin(math.pi*k); leg('R',-1,A,(0,-1,0.35),(Vector((-0.06,-0.93,-0.36))*(1-sw)+Vector((-0.02,-0.55,-0.83))*sw).normalized())
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))      # bar on the upper back as in back_squat
        return dict(g=g,c=c,ax=ax)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((3.25,Y0-1.05,1.45),(0.0,Y0-0.20,1.12),34))
