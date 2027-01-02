# batch 83: planks, kneeling and floor exercises (library of 965, exercises added 2026-12-24)
def _toe_ankle(s,z=0.046):
    """height of the ankle when the foot stands on the toes as in a plank (foot bone down, toes flat)"""
    return z-0.148*PB['toe'+s].bone.length+0.954*PB['foot'+s].bone.length
def _tap(s,sgn):
    """the open hand touches the front of the opposite shoulder"""
    Tc=tf('chest'); T3=Tc.to_3x3(); f=(T3@Vector((-sgn*0.75,0.62,0.15))).normalized(); pn=T3@Vector((-sgn*0.2,0.7,-0.65)); pn=(pn-f*pn.dot(f)).normalized(); arm(s,sgn,Tc@Vector((-sgn*0.095,-0.208,1.350)),T3@Vector((sgn*0.45,-0.8,-0.85)),pn,curl=(0.12,0.20,0.14),grab=False); _orient(s,f,pn)
@ex
def bear_plank_shoulder_taps():
    # Bear_Plank_Shoulder_Taps: on the hands and the toes with the knees 5 cm off the floor; the hands touch the opposite shoulders in turn (cycle)
    OPT.setdefault('pronfix',1); YH=Y0+0.30; floor_mat(YH-0.10,1.8); activate(('rectus abdominis','external oblique','internal oblique'),('clavicular part of&deltoid','acromial part of&deltoid','rectus femoris','serratus anterior','pectoralis major')); C_={}
    def pose(p):
        t=p%1.0; side='L' if t<0.5 else 'R'; q=(t%0.5)/0.5; w=smooth(max(0.0,min(1.0,(q-0.06)/0.34)))*(1-smooth(max(0.0,min(1.0,(q-0.56)/0.36)))); sg=1 if side=='L' else -1
        reset(); rot('pelvis',R(78),'X'); move('pelvis',(-sg*0.022*w,YH,OPT.get('bp_z',0.545))); rot('neck',R(-12),'X'); rot('head',R(-4),'X'); upd()
        if 'H' not in C_: C_['H']={s:Vector((sgn*0.185,_shmid().y+0.0,0.08)) for sgn,s in _XS}; h=PB['thighL'].head; C_['A']={s:Vector((sgn*0.115,h.y+0.375,_toe_ankle(s))) for sgn,s in _XS}
        for sgn,s in _XS: leg(s,sgn,C_['A'][s],(0,-1.0,-1.0),(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        for sgn,s in _XS: _mixarm(s,sgn,lambda:_palms_mat(s,sgn,C_['H'][s]),lambda:_tap(s,sgn),w if s==side else 0.0,(sgn*0.03,-0.10,0.0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('bp_cam',((2.35,YH-1.95,1.15),(0.0,YH-0.18,0.36),40))))
@ex
def copenhagen_plank():
    # Copenhagen_Plank: side plank on the right forearm with the inside of the upper foot on a bench; lift the hips into one line, the lower leg hangs under the bench
    OPT.setdefault('pronfix',1); BT=0.42; box('mat',(0.02,Y0-0.05,0.006),(1.25,0.70,0.012),MATM,None,0.003); activate(('adductor longus&left','adductor magnus&left','adductor brevis left','gracilis left','pectineus left'),('external oblique','rectus abdominis','gluteus medius','quadratus lumborum','acromial part of&deltoid','serratus anterior')); SHZ=0.34; AZ=BT+0.050
    def body_at(a,pz,px=0.0): reset(); rot('pelvis',R(-90)+a,'Y'); move('pelvis',(px,Y0,pz))
    def solve(a): body_at(a,1.0); return 1.0+(SHZ-PB['upperR'].head.z)
    A1=0.0
    for _ in range(14):
        pz=solve(A1); body_at(A1,pz); dz=PB['shinL'].tail.z-AZ
        if abs(dz)<0.002: break
        A1+=dz/1.25
    pz=solve(A1); body_at(A1,pz); ank=PB['shinL'].tail.copy(); shx=PB['upperR'].head.x; sx=1 if ank.x>shx else -1; ank.x-=sx*0.012; bx=ank.x-sx*0.02
    box('pad',(bx,Y0,BT-0.04),(0.30,1.00,0.08),PAD); box('frame',(bx,Y0,BT-0.10),(0.07,0.90,0.05),STEEL)
    for y in (-0.38,0.38): box('leg',(bx,Y0+y,(BT-0.12)/2),(0.06,0.056,BT-0.12),STEEL); box('foot',(bx,Y0+y,0.025),(0.46,0.06,0.05),STEEL)
    def pose(p):
        e=smooth(min(1.0,p/0.72)); a=A1+R(OPT.get('cp_low',19))*(1-e); z=solve(a); body_at(a,z); move('pelvis',(shx-PB['upperR'].head.x,Y0,z)); upd()
        leg('L',1,ank,(0,-1,0.15),(-sx*0.0,-0.99,0.05)); h=PB['thighR'].head.copy(); d=Vector((sx*1.0,-0.16,-0.20-0.02*e)).normalized(); aim('thighR',d); aim('shinR',Vector((sx*1.0,0.10,-0.20)).normalized()); aim('footR',(sx*0.30,-0.94,-0.05))
        sh=PB['upperR'].head.copy(); arm('R',-1,Vector((sh.x-0.02,sh.y-0.25,0.06)),(0,0.3,-1),(0,1,0),curl=FLAT,grab=False); flat_hand('R',(0,-1,-0.04))
        TP=tf('pelvis'); w=TP@Vector((0.185,Y0-0.03,0.985)); arm('L',1,w,(0.25,0.9,0.6),(-1,0,0),curl=(0.15,0.25,0.18),grab=False); flat_hand('L',TP.to_3x3()@Vector((-0.1,-0.75,-0.55))); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cp_cam',((0.55*sx,Y0-3.05,1.25),(sx*0.05,Y0,0.34),40))))
@ex
def pike_push_up():
    # Pike_Push_Up: hips high, the body in an inverted V; bend the elbows, the top of the head goes down between the hands, press back up
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.05,1.75); activate(('clavicular part of&deltoid','acromial part of&deltoid','triceps brachii'),('descending part of&trapezius','serratus anterior','anconeus','pectoralis major','clavicular head of pectoralis major')); T=Vector((0,Y0+0.45,0.046)); C_={}; A0=OPT.get('pk_al',54)
    def build(al,be):
        reset(); rot('pelvis',be,'X'); rot('neck',R(-6),'X'); upd()
        for sgn,s in _XS: aim('thigh'+s,(sgn*0.05,math.cos(al),-math.sin(al))); aim('shin'+s,(sgn*0.05,math.cos(al),-math.sin(al))); aim('foot'+s,(0,-0.42,-0.90)); aim('toe'+s,(0,-1,0.15))
        upd(); tt=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(T-tt)); upd(); return _shmid()
    def pose(p):
        e=smooth(p); c=1-e
        if 'S' not in C_: be=_bis(lambda b:build(R(A0),b).z,R(95),R(165),0.50,n=18); S=build(R(A0),be).copy(); C_.update(be=be,S=S,HY=S.y-math.sqrt(0.530**2-(S.z-0.085)**2))
        Z=C_['S'].z+(OPT.get('pk_lo',0.315)-C_['S'].z)*c; Y=C_['S'].y-OPT.get('pk_fw',0.085)*c      # the shoulders go down and a little toward the hands
        def sol(al): return _bis(lambda b:build(al,b).z,R(95),R(175),Z,n=16)
        al=_bis(lambda a:build(a,sol(a)).y,R(35),R(75),Y,n=14); build(al,sol(al))
        for sgn,s in _XS: _palms_mat(s,sgn,(sgn*0.235,C_['HY'],0.08),pole=(0.75,0.8,0.45))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('pk_cam',((2.55,Y0-1.55,1.15),(0.0,Y0-0.02,0.46),43))))
@ex
def plank_side_plank_rotation():
    # Plank_To_Side_Plank_Rotation: from a high plank turn onto one hand with the other arm to the ceiling, back to the plank, then the other side (cycle)
    OPT.setdefault('ps2_lo',OPT.get('ps2_hi',0.53)); r=push_up_to_side_plank(); f0=r['pose']; activate(('external oblique','internal oblique','rectus abdominis'),('gluteus medius','serratus anterior','acromial part of&deltoid','clavicular part of&deltoid','quadratus lumborum'))
    def pose(p): t=p%1.0; h=0.0 if t<0.5 else 0.5; q=(t-h)/0.5; K=((0,0.40),(0.37,0.58),(0.55,0.77),(0.96,0.97),(1.0,1.0)); i=max(k for k in range(4) if q>=K[k][0]); a,b=K[i],K[i+1]; return f0(min(h+0.5*(a[1]+(b[1]-a[1])*(q-a[0])/(b[0]-a[0])),h+0.49999))      # only the turn of the base exercise, most of the time for the way up and down
    r['pose']=pose; return r
@ex
def prone_w_raise():
    # Prone_W_Raise: face down, arms bent into a W; squeeze the shoulder blades and lift the elbows and forearms off the mat
    OPT.setdefault('pronfix',1); floor_mat(Y0-0.02); activate(('rhomboid','transverse part of&trapezius','ascending part of&trapezius'),('spinal part of&deltoid','infraspinatus','teres minor','descending part of&trapezius'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,Y0+0.05,0.152)); rot('neck',R(-5),'X'); lu,lf=_arm_len()
        for sgn,s in _XS: hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.09,hip.y+0.76,0.085),(0,0,-1),(0,0.94,-0.30)); rot('clav'+s,R(sgn*15*e),'Z')
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); dz=0.050-sh.z+0.125*e; E_=sh+Vector((sgn*0.205,0.155,dz)).normalized()*lu; f=Vector((sgn*0.16,-0.98,0.02+0.10*e)).normalized(); _pin_arm(s,sgn,E_,f,lf,(0,0,-1),sq=0.0,curl=FLAT); _orient(s,f,Vector((0,0,-1)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('pw_cam',((1.95,Y0-1.55,1.55),(0.0,Y0-0.06,0.16),42))))
@ex
def plank_ball_roll():
    # Plank_Ball_Roll: high plank; one hand rolls the ball under the body, the other one catches it; then back (cycle)
    OPT.setdefault('pronfix',1); BR=0.10; floor_mat(Y0+0.10); bl=_fball(BR); body=_pu_body(Y0+0.62,0.05); C_={}; activate(('rectus abdominis','external oblique','internal oblique'),('clavicular part of&deltoid','acromial part of&deltoid','serratus anterior','triceps brachii','gluteus maximus','pectoralis major')); HX=0.225
    def on_ball(s,sgn,x): _flat_palm(s,sgn,Vector((x,C_['HY']+0.045,BR*2+0.05)),Vector((sgn*0.10,-1,-0.10)).normalized(),Vector((0,0,-1)),lambda q:(q-Vector((x,C_['HY'],BR+0.012))).length-BR-0.022,(sgn*0.9,0.9,0.2),(0,1,-1),bar=(1,0,0))
    def pose(p):
        t=p%1.0; h=t<0.5; q=(t%0.5)/0.5; sg=1 if h else -1; A='L' if h else 'R'; B='R' if h else 'L'; sq=lambda a,b:smooth(max(0.0,min(1.0,(q-a)/(b-a)))); x=sg*(HX-2*HX*sq(0.06,0.66))      # the ball goes from hand A to hand B
        _bisect(body,R(45),R(89),0.548); upd()
        if 'HY' not in C_: C_['HY']=_shmid().y
        P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((-sg*0.020*(1-2*sq(0.30,0.55)),0,0))); upd(); rel=sq(0.22,0.46); ct=sq(0.40,0.64)
        for sgn,s in _XS:
            if s==A: _mixarm(s,sgn,lambda:on_ball(s,sgn,max(sgn*x,0.10)*sgn),lambda:_palms_mat(s,sgn,(sgn*HX,C_['HY'],0.08)),rel,(0,0,0.02))
            else: _mixarm(s,sgn,lambda:_palms_mat(s,sgn,(sgn*HX,C_['HY'],0.08)),lambda:on_ball(s,sgn,sgn*HX),ct,(sgn*0.03,0,0.10))
        return dict(c=Vector((x,C_['HY'],BR+0.012)))
    def update(st_,p): bl.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pbr_cam',((2.15,Y0-2.15,1.10),(0.0,Y0+0.05,0.30),46))))
@ex
def lying_ball_reach():
    # Lying_Ball_Reach: on the back with the knees bent, a ball on the left palm above the shoulder; push it straight up, the shoulder and the upper back leave the mat
    OPT.setdefault('pronfix',1); YH=Y0; BR=0.105; floor_mat(YH+0.10); bl=_fball(BR); activate(('rectus abdominis','external oblique&right','internal oblique&left'),('serratus anterior left','clavicular part of&deltoid left','pectoralis major left','triceps brachii left'))
    def pose(p):
        e=smooth(p); supine(0.142,YH); tw=R(3+27*e)
        for b,k in (('spine2',0.3),('spine3',0.4),('chest',0.3)): rot(b,-tw*k,(PB[b].tail-PB[b].head).normalized())
        for b,k in (('spine2',7),('spine3',9),('chest',7)): rot(b,R(k*e),'X')
        rot('neck',R(8+6*e),'X'); _clav('L',1,-16*e,0); sh=PB['upperL'].head.copy()
        for sgn,s in _XS: hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,hip.y-0.42,0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        W=sh+Vector((-0.015,-0.02,0.500)); arm('L',1,W,(0.8,-0.25,-0.1),(0,0.3,1),curl=(0.10,0.16,0.12),grab=False); f=Vector((0.15,0.97,0.10)).normalized(); _orient('L',f,Vector((0,-0.10,1))); q=PB['handL'].head.lerp(PB['handL'].tail,0.75)
        sR=PB['upperR'].head.copy(); _palms_mat('R',-1,(-0.47,sR.y-0.30,0.06),hd=(-0.25,-1,0),pole=(0.6,0.4,0.3)); return dict(c=q+Vector((0,0,BR+0.033)))
    def update(st_,p): bl.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lbr_cam',((2.45,YH-1.45,1.35),(0.0,YH+0.10,0.42),42))))
@ex
def seated_knee_tuck_rows():
    # Seated_Knee_Tuck_Rows: leaning back with the feet off the floor; the knees come to the chest while the elbows drive back as in rowing, then legs and arms reach out again
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.12,1.9); activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique','latissimus dorsi','rhomboid','transverse part of&trapezius','spinal part of&deltoid'))
    def pose(p):
        e=smooth(p); _sit(YH,-42+14*e,3+2*e,z=0.143); rot('neck',R(16),'X'); a=R(13+50*e); fx=R(5+96*e)
        for sgn,s in _XS: _leg_line(s,sgn,a,0.03,fx); rot('clav'+s,R(sgn*(-8+18*e)),'Z')
        T3=tf('chest').to_3x3()
        for sgn,s in _XS:
            sh=PB['upper'+s].head.copy(); w0=sh+Vector((sgn*0.02,-0.497,-0.055)); w1=sh+T3@Vector((sgn*0.055,0.015,-0.235)); w=w0.lerp(w1,e)+Vector((sgn*0.045*math.sin(math.pi*e),0,-0.02*math.sin(math.pi*e))); arm(s,sgn,w,Vector((sgn*0.45,0.9,-0.75)),(-sgn,0,0),curl=(0.75,0.95,0.80),grab=False); fa=(PB['hand'+s].head-PB['fore1'+s].head).normalized(); _orient(s,fa,Vector((-sgn,0,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('skt_cam',((2.45,YH-1.60,1.20),(0.0,YH-0.10,0.36),42))))
@ex
def dumbbell_weighted_sit_up():
    # Dumbbell_Weighted_Sit_Up: knees bent, a dumbbell in both hands above the chest with the arms extended; sit up until the trunk is upright
    r=sit_up(); f0=r['pose']; db=dumbbell(0.045,0.055,0.065)
    def pose(p):
        f0(p); e=smooth(p); sm=_shmid(); d=Vector((0,-0.04-0.62*e,1.0-0.14*e)).normalized(); c=sm+d*0.565; X=Vector((1,0,0))
        for sgn,s in _XS: W=c+X*sgn*0.134-d*0.085; arm(s,sgn,W,(sgn*1.0,0.25,-0.35),(-sgn,0,0),curl=(0.12,0.18,0.14),grab=False); _orient(s,(d+Vector((-sgn*0.10,0,0))).normalized(),Vector((-sgn,0,0)))
        return dict(c=c)
    r.update(pose=pose,update=lambda st_,p:place(db,st_['c'],Vector((1,0,0))),cam=tuple(OPT.get('dws_cam',((2.45,Y0-1.45,1.35),(0.0,Y0+0.08,0.55),44)))); return r
def _goblet(db,c,up):
    """goblet hold: palms up flat under the top head of an upright dumbbell at c, the fingers wrap its rim (goblet_squat)"""
    Rc=tf('chest').to_3x3(); fw=(Rc@Vector((0,-1,0))).normalized(); xs=(Rc@Vector((1,0,0))).normalized(); HC=c+up*0.11; HR=0.065; HH=0.08
    def dcyl(q):
        v=q-HC; a=v.dot(up); r=(v-up*a).length; aa=abs(a)-HH/2; rr=r-HR; return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
    for sgn,s in _XS:
        hd_=(fw*0.55+xs*sgn*0.85).normalized(); W=HC-up*(HH/2+0.024)+xs*sgn*0.066-hd_*0.080
        for _ in range(4):
            arm(s,sgn,W,Rc@Vector((sgn*0.4,-0.2,-1)),up,grab=False); aim('hand'+s,hd_); upd(); ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized(); w2=(w_-w_.dot(bd)*bd).normalized(); wp=(up-up.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd(); g_=palm_dist(s,dcyl,pt=0.024)
            if abs(g_)<0.0015: break
            W=W+up*g_
        close_fingers(s,0.75); cup_shape(s,dcyl,ft=0.012)
@ex
def kneeling_db_lean_back():
    # Kneeling_Dumbbell_Sissy_Squat_Leg_Extension: kneeling tall with a dumbbell at the chest; lean back in one line from the knees to the shoulders, return with the quadriceps
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.15,1.5); activate(('rectus femoris','vastus'),('rectus abdominis','gluteus maximus','iliacus','psoas')); db=dumbbell(0.065,0.07,0.08); KZ=0.086; KY=Y0-0.05
    def pose(p):
        e=smooth(p); th=R(1+OPT.get('klb_a',38)*e); lt=PB['thighL'].bone.length; reset(); rot('pelvis',-th,'X'); upd(); h=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY+lt*math.sin(th),KZ+lt*math.cos(th)))-Vector((0,h.y,h.z))); rot('neck',R(14*e),'X')
        for sgn,s in _XS: leg(s,sgn,(sgn*0.12,KY+0.415,0.085),(0,-1,-1.2),(0,0.97,-0.25)); aim('toe'+s,(0,1,0.0))
        Tc=tf('chest'); up=(Tc.to_3x3()@Vector((0,0,1))).normalized(); c=Tc@Vector((0,-0.29,1.215)); _goblet(db,c,up); return dict(c=c,up=up)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['up']),cam=tuple(OPT.get('klb_cam',((2.45,Y0-1.75,1.20),(0.0,Y0+0.18,0.58),39))))
