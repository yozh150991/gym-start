# batch 74: medicine ball throws against a wall or to a partner — chest pass, overhead throws (standing, supine, one arm), kneeling chest push, return push, scoop and backward throws, one-arm slam.  Cyclic, one repetition
WALLM=mat('wallm',(0.62,0.62,0.60),0.8)
def _mwall(yw,h=2.35,w=1.7): box('wall',(0,yw-0.05,h/2),(w,0.10,h),WALLM)
def _bounce(yw,BR,uh,zh,a1=0.05,a2=0.12):
    """flight from the hands to the wall and back: straight lines in y, shallow arcs in z; uh = share of the flight time until the ball meets the wall at the height zh"""
    def fly(u,A,C):
        W=Vector((0,yw+BR,zh)); 
        if u<uh: v=u/uh; return A.lerp(W,v)+Vector((0,0,4*a1*v*(1-v)))
        v=(u-uh)/(1-uh); return W.lerp(C,v)+Vector((0,0,4*a2*v*(1-v)))
    return fly
def _arm_dir(a): a=R(a); return Vector((0,-math.sin(a),-math.cos(a)))
def _ball_throw(body,AN,RD,TC,TR,fly,BR=0.12,back=0.42,hands=None,cam=None,free=None):
    """body(t) poses the trunk and the legs; the ball in the hands sits at the angle AN (0 down, 90 forward, 180 overhead) and distance RD from the middle of the shoulders; it is held from TC to TR (modulo 1) and flies by fly(u, from, to) otherwise.
    hands(t, H, d) may replace the grip while the ball is away"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); mb=_mball(BR); C_={}; xs=Vector((1,0,0))
    def at(t): body(t%1.0); upd(); d=_arm_dir(_per(AN,t)); return d,_shmid()+d*_per(RD,t)
    fl=(TC-TR)%1.0
    def pose(p):
        t=p%1.0
        if not C_: C_['R']=at(TR)[1]; C_['C']=at(TC)[1]
        d,H=at(t); u=((t-TR)%1.0)/fl; air=u<1.0; c=fly(u,C_['R'],C_['C']) if air else H; dn=xs.cross(d); sp=0.035*math.sin(math.pi*min(1.0,u))**0.5 if air else 0.0
        if not (hands and air and hands(t,H,d,u)):
            N={};F={};P_={}
            for sgn,s in ((1,'L'),(-1,'R')): N[s]=xs*sgn*0.90-d*back; F[s]=d; P_[s]=xs*sgn*0.35+dn*1.0
            _ball_hands(H,BR+sp,N,F,P_)
        if OPT.get('gdbg'): print('BT %.3f'%t,'air' if air else 'held','ball',tuple(round(v,2) for v in c),'H',tuple(round(v,2) for v in H),'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length,[(s,round((PB['foot'+s].head-PB['thigh'+s].head).length,3)) for s in 'LR'])
        return dict(c=c,t=t)
    def update(st_,p): mb.location=st_['c']; mb.rotation_euler=(-4*math.pi*st_['t'],0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bt_cam',cam)))
def _stand_body(SQ,HG,EX=None,NK=None,wx=0.17,stag=0.0,HL=None):
    """standing trunk: SQ squat 0..1, HG hip hinge 0..1 (negative = leaning back), EX extension of the back in degrees; stag = the left foot in front, the right one behind by that much; HL heel lift of the rear foot"""
    def body(t):
        q=_per(SQ,t); h=_per(HG,t); x=_per(EX,t) if EX else 0.0; hl=_per(HL,t) if HL else 0.0; reset(); rot('pelvis',R(4+50*h),'X'); move('pelvis',(0,Y0+0.03+0.14*h,0.808-0.24*q))
        for b,k in (('spine1',0.8),('spine2',1.1),('spine3',1.1),('chest',0.8)): rot(b,R(-x*k/3.8),'X')
        rot('neck',R(-0.35*50*h+0.5*x),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            fy=-stag*0.5 if sgn>0 else stag*0.5; f=-40*hl if (sgn<0 and stag) else 0.0; _ball_leg(s,sgn,(sgn*wx,Y0-0.150+fy,BZ0+0.002-f*0.00024),f,x_out=0.16,pole=(0.32,-1,0.2),toe=(sgn*0.16,-1,0.0))
    return body
THP=('gluteus maximus','rectus femoris','vastus'); WY=Y0-1.38
WCAM=((3.35,Y0-1.35,1.55),(0.0,Y0-0.50,1.02),28)

@ex
def medicine_ball_chest_pass():
    # Medicine_Ball_Chest_Pass: ball at the chest, extend the elbows and throw it straight at the wall, catch the rebound at chest height and absorb it
    activate(('pectoralis major',),('triceps brachii','clavicular part of&deltoid','anconeus','serratus anterior')); _mwall(WY)
    return _ball_throw(_stand_body([(0.0,0.16),(0.14,0.18),(0.30,0.05),(0.62,0.10),(0.82,0.18)],[(0.0,0.10),(0.14,0.06),(0.30,0.18),(0.62,0.12),(0.82,0.12)],stag=0.30,HL=[(0.0,0.2),(0.14,0.0),(0.30,0.8),(0.62,0.5),(0.82,0.3)]),[(0.0,66),(0.12,65),(0.29,84),(0.45,84),(0.66,82),(0.84,67)],[(0.0,0.35),(0.12,0.345),(0.29,0.60),(0.45,0.585),(0.66,0.565),(0.84,0.36)],0.66,0.28,_bounce(WY,0.12,0.42,1.32,0.02,0.05),cam=WCAM)
@ex
def catch_and_overhead_throw():
    # Catch_and_Overhead_Throw: ball behind the head with both hands, throw it forward and a little up at the wall, follow through, catch the rebound overhead and take it back behind the head
    activate(('latissimus dorsi','teres major'),('rectus abdominis','pectoralis major','long head of triceps brachii','clavicular part of&deltoid','serratus anterior')); _mwall(WY,2.55)
    return _ball_throw(_stand_body([(0.0,0.10),(0.12,0.12),(0.30,0.05),(0.60,0.05),(0.84,0.08)],[(0.0,-0.08),(0.12,-0.10),(0.30,0.12),(0.42,0.22),(0.62,0.05),(0.84,-0.05)],[(0.0,14),(0.12,18),(0.30,-4),(0.44,-10),(0.64,2),(0.84,12)],stag=0.32,HL=[(0.0,0.0),(0.12,0.0),(0.30,0.7),(0.62,0.4),(0.84,0.1)]),[(0.0,222),(0.10,228),(0.29,150),(0.42,122),(0.56,138),(0.68,152),(0.86,214)],[(0.0,0.46),(0.10,0.45),(0.29,0.60),(0.42,0.59),(0.56,0.58),(0.68,0.59),(0.86,0.48)],0.68,0.27,_bounce(WY,0.12,0.42,1.95,0.03,0.05),cam=((3.35,Y0-1.40,1.70),(0.0,Y0-0.48,1.18),25.5))
@ex
def two_arm_overhead_throw():
    # Standing_Two-Arm_Overhead_Throw: the ball deep behind the head, knees bent, leaning back; throw it forward violently with the whole body, bending at the hips; it comes back from the wall
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('pectoralis major','latissimus dorsi','rectus abdominis','long head of triceps brachii','serratus anterior')); _mwall(WY,2.55)
    return _ball_throw(_stand_body([(0.0,0.24),(0.13,0.34),(0.29,0.04),(0.42,0.16),(0.66,0.06),(0.86,0.16)],[(0.0,-0.16),(0.13,-0.22),(0.29,0.16),(0.42,0.52),(0.55,0.32),(0.70,0.04),(0.86,-0.10)],[(0.0,22),(0.13,28),(0.29,-2),(0.42,-14),(0.66,0),(0.86,16)],wx=0.19),[(0.0,226),(0.12,236),(0.29,148),(0.42,84),(0.56,116),(0.70,150),(0.86,214)],[(0.0,0.46),(0.12,0.45),(0.29,0.605),(0.42,0.58),(0.56,0.58),(0.70,0.59),(0.86,0.48)],0.70,0.275,_bounce(WY,0.12,0.40,1.75,0.03,0.12),cam=((3.35,Y0-1.40,1.70),(0.0,Y0-0.48,1.18),25.5))

def _scoop(jump):
    """ball low between the legs, extend the whole body and throw it over the head backwards; a partner behind catches it, squats and rolls it back between the feet"""
    BR=0.12; DP=2.45 if jump else 2.25; _partner(0,Y0+DP,0); mb=_mball(BR); OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); TC,TR,T1,T2=0.92,0.285,0.44,0.66; C_={}; xs=Vector((1,0,0))
    SQ=[(0.0,0.95),(0.10,0.98),(0.27,0.02),(0.45,0.10),(0.62,0.20),(0.82,0.85)]; HG=[(0.0,0.98),(0.10,1.0),(0.27,-0.05),(0.38,-0.12),(0.62,0.30),(0.82,0.92)]; EX=[(0.0,-8),(0.10,-8),(0.28,14),(0.40,16),(0.62,0),(0.82,-6)]; base=_stand_body(SQ,HG,EX,wx=0.245)
    AN=[(0.0,10),(0.09,8),(0.20,95),(0.285,178),(0.38,196),(0.55,120),(0.72,45),(0.88,14)]; RD=[(0.0,0.60),(0.09,0.60),(0.20,0.60),(0.285,0.60),(0.38,0.58),(0.55,0.56),(0.72,0.55),(0.88,0.60)]
    # the partner: upright with the hands ready, takes the ball at chest height, squats, lets it roll from the floor
    pbody=_stand_body([(0.0,0.10),(0.30,0.14),(0.44,0.10),(0.50,0.20),(0.64,0.98),(0.70,0.98),(0.88,0.20)],[(0.0,0.06),(0.30,0.10),(0.44,0.06),(0.52,0.22),(0.64,1.0),(0.72,0.98),(0.90,0.14)],wx=0.20); PA=[(0.0,72),(0.30,80),(0.44,84),(0.52,60),(0.64,12),(0.70,22),(0.80,46),(0.92,68)]; PR=[(0.0,0.42),(0.30,0.52),(0.44,0.53),(0.50,0.42),(0.64,0.60),(0.70,0.58),(0.90,0.42)]
    def body(t):
        base(t); lift=0.13*max(0.0,math.sin(math.pi*max(0.0,min(1.0,(t-0.255)/0.17)))) if jump else 0.0; tip=smooth(max(0.0,min(1.0,(t-0.17)/0.085)))*(1-smooth(max(0.0,min(1.0,(t-0.40)/0.08))))
        P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,0,lift+0.035*tip))); upd()
        for sgn,s in ((1,'L'),(-1,'R')): f=-46*tip; _ball_leg(s,sgn,(sgn*0.245,Y0-0.150,BZ0+0.002+lift),f,x_out=0.16,pole=(0.32,-1,0.2),toe=(sgn*0.16,-1,-0.55 if lift>0.02 else 0.0))
    def H1(t): body(t); upd(); d=_arm_dir(_per(AN,t)); return d,_shmid()+d*_per(RD,t)
    def H2(t): pbody(t); upd(); d=_arm_dir(_per(PA,t)); h=_shmid()+d*_per(PR,t); h.z=max(h.z,BR+0.002); return d,h
    def hold(d,H,sp,back):
        dn=xs.cross(d); _ball_hands(H,BR+sp,{'L':xs*0.9-d*back,'R':-xs*0.9-d*back},{'L':d,'R':d},{'L':xs*0.35+dn,'R':-xs*0.35+dn})
    def pose(p):
        t=p%1.0
        if not C_:
            C_['A']=H1(TR)[1]; C_['C']=H1(TC)[1]
            with _As(): C_['P1']=PART['M']@H2(T1)[1]; C_['P2']=PART['M']@H2(T2)[1]
        air=TR<t<TC; u=(t-TR)/(TC-TR); d,H=H1(t); hold(d,H,0.035*math.sin(math.pi*u)**0.5 if air else 0.0,0.42)
        with _As(): d2,h2=H2(t); g=0.0 if T1<=t<=T2 else min(1.0,((T1-t)%1.0)/0.06,((t-T2)%1.0)/0.06); hold(d2,h2,0.045*smooth(g),0.42); h2=PART['M']@h2
        if not air: c=H
        elif t<T1: v=(t-TR)/(T1-TR); c=C_['A'].lerp(C_['P1'],v)+Vector((0,0,4*0.40*v*(1-v)))
        elif t<=T2: c=h2
        else: v=(t-T2)/(TC-T2); q=1-(1-v)**1.6; c=Vector((C_['P2'].x*(1-q),C_['P2'].y+(C_['C'].y-C_['P2'].y)*q,BR+0.002+(C_['C'].z-BR)*smooth(max(0.0,(v-0.90)/0.10))))
        return dict(c=c,t=t)
    def update(st_,p): mb.location=st_['c']; mb.rotation_euler=((st_['c'].y-Y0)/BR,0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bt_cam',((4.6,Y0-1.05,1.75),(0.0,Y0+DP/2-0.05,0.98),30))))
@ex
def scoop_throw():
    # Medicine_Ball_Scoop_Throw: semi-squat with the ball by the feet; thrust the hips, jump, swing the straight arms up and release the ball overhead, throwing it far behind
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('rectus abdominis','gluteus maximus','long head of biceps femoris','semitendinosus','rectus femoris','vastus','longissimus'),through=ERECT); return _scoop(True)
@ex
def backward_ball_throw():
    # Backward_Medicine_Ball_Throw: ball between the legs, squat, come to full extension and toss the ball over the head to the partner behind, who rolls it back
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('gluteus maximus','longissimus','iliocostalis','long head of biceps femoris','rectus femoris','vastus'),through=ERECT); return _scoop(False)

def _sit_body(SU,feet=0.42,CU=None):
    """from lying on the back (0) to sitting (1) with the knees bent, the feet staying on the floor: the spine curls first, then the trunk turns about the hips"""
    YH=Y0+0.10; C_={}
    def body(t):
        e=_per(SU,t); c=max(-0.4,min(1.0,e/0.45)); h=max(0.0,(e-0.20)/0.80); supine(0.142,YH); upd(); H0=(PB['thighL'].head+PB['thighR'].head)/2; C_.setdefault('A',H0.y-feet); supine(0.142,YH,84*h); upd(); H1=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(H0-H1)+Vector((0,0,0.010*h))); upd()
        for b,k in (('spine2',7),('spine3',9),('chest',8)): rot(b,R(k*c),'X')
        rot('neck',R(8+10*max(0.0,c)*(1-h)),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,C_['A'],0.080),(sgn*0.2,-0.4,1.0),(sgn*0.08,-0.93,-0.36))
    return body
SUK=[(0.0,0.0),(0.10,0.0),(0.24,0.55),(0.34,1.0),(0.66,0.98),(0.80,0.62),(0.93,0.04)]; SCAM=((3.20,Y0-1.35,1.45),(0.0,Y0-0.32,0.70),29)
@ex
def supine_two_arm_throw():
    # Supine_Two-Arm_Overhead_Throw: on the back, knees bent, the ball in both hands behind the head, arms long; throw it forward while sitting up, it comes back from the wall, lie back down with it
    activate(('rectus abdominis',),('latissimus dorsi','pectoralis major','clavicular part of&deltoid','external oblique','long head of triceps brachii','iliacus','psoas')); floor_mat(Y0+0.22,1.9,0.80); _mwall(WY,1.9)
    return _ball_throw(_sit_body(SUK),[(0.0,264),(0.09,266),(0.20,196),(0.27,146),(0.38,104),(0.52,112),(0.66,118),(0.80,170),(0.93,254)],[(0.0,0.60),(0.09,0.60),(0.20,0.60),(0.27,0.61),(0.38,0.59),(0.52,0.57),(0.66,0.575),(0.80,0.56),(0.93,0.60)],0.66,0.262,_bounce(WY,0.12,0.42,1.18,0.05,0.10),cam=SCAM)

def _one_ball(s,sgn,c,BR,n,f,pole):
    """one open hand on a ball: n = outward direction of the contact point, f = where the fingers point"""
    n=Vector(n).normalized(); f=Vector(f); f=(f-f.dot(n)*n).normalized(); W=c+n*(BR+0.03)-f*0.06
    for _ in range(7):
        arm(s,sgn,W,pole,-n,curl=FLAT,grab=False,bar=f.cross(n)); _orient(s,f,-n); q=PB['hand'+s].head.lerp(PB['hand'+s].tail,0.75)-n*0.016; e_=c+n*BR-q
        if e_.length<0.0015: break
        W=W+e_
    cup_ball(s,c,BR)
def _snap(s):
    upd(); return PB['hand'+s].head.copy(),PB['fore1'+s].head.copy(),PB['hand'+s].matrix.to_quaternion(),{b:PB[b+s].matrix_basis.to_quaternion() for b in ['%s%d'%(f,k) for f in FING+('thumb',) for k in range(3)]}
def _mixarm(s,sgn,fa,fb,w,bump=None,via=None):
    """arm between two poses: fa() at w=0, fb() at w=1 (the wrist travels, the hand turns, the fingers open)"""
    if w<=0.001: fa(); return
    if w>=0.999: fb(); return
    fa(); A=_snap(s); fb(); B=_snap(s); w=smooth(w); sh=PB['upper'+s].head.copy(); W=A[0].lerp(B[0],w)+(Vector(bump)*4*w*(1-w) if bump else Vector()); el=A[1].lerp(B[1],w); v=W-sh; W=sh+v*min(1.0,0.512/v.length); arm(s,sgn,W,tuple(el-(sh+W)/2),(-sgn,0,0),curl=FLAT,grab=False); upd()
    q=A[2].slerp(B[2],w)
    if via is not None: _orient(s,Vector(via[0]).normalized(),Vector(via[1]).normalized()); M_=PB['hand'+s].matrix.to_quaternion(); q=A[2].slerp(M_,w).slerp(M_.slerp(B[2],w),w)      # via = (fingers, palm) of the hand half way: a half turn of the forearm goes through the thumb-up hand
    pb=PB['hand'+s]; pb.matrix=Matrix.Translation(pb.head)@q.to_matrix().to_4x4(); upd()
    for b,x in A[3].items(): PB[b+s].matrix_basis=x.slerp(B[3][b],w).to_matrix().to_4x4()
    upd()
def _one_arm_throw(body,AN,RD,BT,TC,TR,fly,BR,s,free,cam,W2,GK,rolls=4,bump=(0,0,0)):
    """throw with one hand, catch with both. BT = keys of the side of the ball where the throwing palm lies (deg in the plane of the arm: 0 under the ball, 90 behind it, 180 on top); W2 = keys (0..1) of the catch with both hands: the palms on the two sides of the ball, then the throwing hand slides under it and the other one lets go; GK = keys of the turn of the hand about the palm (0 = fingers forward under the ball, 180 = fingers back, as a waiter's hand going up)"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); mb=_mball(BR); C_={}; xs=Vector((1,0,0)); sg=1 if s=='L' else -1; o='R' if s=='L' else 'L'; fl=(TC-TR)%1.0
    def at(t):
        body(t%1.0); upd(); d=_arm_dir(_per(AN,t)); w=_keys(W2,t%1.0); sh=PB['upper'+s].head.copy(); return d,(sh+Vector((sg*0.02,0,0))).lerp(_shmid(),w)+d*_per(RD,t),w
    def pose(p):
        t=p%1.0
        if not C_: C_['R']=at(TR)[1]; C_['C']=at(TC)[1]
        d,H,w=at(t); u=((t-TR)%1.0)/fl; air=u<1.0; c=fly(u,C_['R'],C_['C']) if air else H; b=R(_per(BT,t)); n1=Vector((0,math.sin(b),-math.cos(b))); dn=xs.cross(d); gp=0.04*math.sin(math.pi*min(1.0,u))**0.5 if air else 0.0
        f1=Matrix.Rotation(-sg*R(_keys(GK,t)),3,n1)@Vector((0,-math.cos(b),-math.sin(b))); n=n1*(1-w)+(xs*sg*0.9-d*0.42)*w; _one_ball(s,sg,H,BR+gp,n,f1*(1-w)+d*w,tuple(xs*sg*0.6+dn*0.8)); _mixarm(o,-sg,lambda:free(t),lambda:_one_ball(o,-sg,H,BR+gp,-xs*sg*0.9-d*0.42,d,tuple(-xs*sg*0.5+dn*1.0)),w,bump)
        if OPT.get('gdbg'): print('OT %.3f'%t,'air' if air else 'held','w2 %.2f'%w,'ball',tuple(round(q,2) for q in c),'H',tuple(round(q,2) for q in H),'arm %.3f'%(PB['hand'+s].head-PB['upper'+s].head).length)
        return dict(c=c,t=t)
    def update(st_,p): mb.location=st_['c']; mb.rotation_euler=(-rolls*math.pi*st_['t'],0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bt_cam',cam)))
@ex
def supine_one_arm_throw():
    # Supine_One-Arm_Overhead_Throw: on the back, knees bent, the ball in one hand with the arm long behind the head; throw it forward while sitting up; it comes back from the wall, both hands catch it in front of the chest, one hand takes it back
    activate(('rectus abdominis',),('latissimus dorsi left','pectoralis major&left','clavicular part of&deltoid&left','external oblique','long head of triceps brachii left','iliacus','psoas')); floor_mat(Y0+0.22,1.9,0.80); _mwall(WY,1.9)
    def free(t): sh=PB['upperR'].head.copy(); hp=PB['thighR'].head.copy(); u=(sh-hp).normalized(); W=hp+Vector((-0.17,0,0))+u*0.03+Vector((0,-0.02,0.0)); W.z=max(W.z,0.05); arm('R',-1,W,(-0.8,0.5,0.1),(0.6,0,-0.8),curl=FLAT,grab=False)
    return _one_arm_throw(_sit_body(SUK),[(0.0,262),(0.09,264),(0.20,196),(0.27,146),(0.38,106),(0.50,86),(0.62,82),(0.72,92),(0.82,170),(0.93,253)],[(0.0,0.585),(0.09,0.585),(0.20,0.585),(0.27,0.59),(0.38,0.575),(0.50,0.50),(0.62,0.50),(0.72,0.40),(0.82,0.50),(0.93,0.585)],[(0.0,20),(0.09,20),(0.20,58),(0.27,96),(0.38,110),(0.52,90),(0.66,70),(0.76,40),(0.86,30)],0.62,0.262,_bounce(WY,0.095,0.42,1.10,0.05,0.10),0.095,'L',free,SCAM,[(0.0,0.0),(0.34,0.0),(0.54,1.0),(0.68,1.0),(0.82,0.0),(1.0,0.0)],[(0.0,180),(0.50,180),(0.60,0),(0.68,0),(0.86,180),(1.0,180)],bump=(-0.16,-0.06,0.10))
@ex
def one_arm_ball_slam():
    # One-Arm_Medicine_Ball_Slam: staggered stance, the ball on the palm of the hand on the side of the back leg; wind the arm up overhead rising onto the toes, slam the ball into the floor in front; it bounces up, both hands catch it, the palm goes under it again
    activate(('rectus abdominis','external oblique'),('latissimus dorsi right','teres major right','scapular spinal part of deltoid right','pectoralis major&right','gluteus maximus'))
    SQ=[(0.0,0.18),(0.12,0.22),(0.32,0.0),(0.46,0.70),(0.56,0.66),(0.72,0.34),(0.90,0.20)]; HG=[(0.0,0.10),(0.12,0.12),(0.32,-0.10),(0.46,0.85),(0.56,0.78),(0.72,0.34),(0.90,0.12)]; base=_stand_body(SQ,HG,[(0.0,0),(0.12,0),(0.32,16),(0.46,-14),(0.56,-12),(0.72,-3),(0.90,0)],stag=0.40,wx=0.13,HL=[(0.0,0.5),(0.12,0.4),(0.32,1.0),(0.46,0.9),(0.56,0.9),(0.90,0.5)])
    def fly(u,A,C):
        F=Vector((A.x*0.5,A.y-0.10,0.097))
        if u<0.16: v=u/0.16; return A.lerp(F,v)
        v=(u-0.16)/0.84; h=C.z+0.10; k=1+math.sqrt((h-C.z)/(h-F.z)); z=h-(h-F.z)*(1-k*v)**2; return Vector((F.x+(C.x-F.x)*v,F.y+(C.y-F.y)*v,z))      # up past the hands, then it drops into them
    def free(t): a=_per([(0.0,20),(0.12,10),(0.32,95),(0.46,-10),(0.56,5),(0.76,20),(0.90,22)],t); _swing_arm('L',1,a,38,out=0.35,inw=-0.05)
    return _one_arm_throw(base,[(0.0,58),(0.10,52),(0.22,120),(0.32,184),(0.37,172),(0.445,62),(0.56,50),(0.70,58),(0.88,60)],[(0.0,0.45),(0.10,0.46),(0.22,0.54),(0.32,0.585),(0.37,0.585),(0.445,0.585),(0.56,0.52),(0.70,0.50),(0.88,0.44)],[(0.0,4),(0.10,4),(0.22,40),(0.32,64),(0.37,86),(0.445,140),(0.56,120),(0.70,50),(0.84,8)],0.70,0.43,fly,0.095,'R',free,((-2.75,Y0-2.35,1.50),(0.0,Y0-0.15,1.02),32),[(0.0,0.0),(0.44,0.0),(0.60,1.0),(0.74,1.0),(0.88,0.0),(1.0,0.0)],[(0.0,0),(0.08,0),(0.28,180),(0.58,180),(0.70,0),(1.0,0)],rolls=2)

@ex
def return_push_from_stance():
    # Return_Push_from_Stance: a low athletic stance, hands ready; rise to receive the pass at chest height and push the ball straight back, drop into the stance again
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('pectoralis major','triceps brachii','serratus anterior')); _mwall(WY)
    return _ball_throw(_stand_body([(0.0,0.62),(0.14,0.60),(0.32,0.26),(0.44,0.22),(0.58,0.06),(0.74,0.22),(0.90,0.56)],[(0.0,0.66),(0.14,0.62),(0.32,0.20),(0.44,0.12),(0.58,0.24),(0.74,0.36),(0.90,0.62)],stag=0.34,wx=0.18,HL=[(0.0,0.6),(0.32,0.4),(0.44,0.2),(0.58,0.9),(0.74,0.6),(0.90,0.6)]),[(0.0,64),(0.14,66),(0.32,82),(0.44,68),(0.57,85),(0.70,82),(0.86,68)],[(0.0,0.40),(0.14,0.42),(0.32,0.56),(0.44,0.35),(0.57,0.60),(0.70,0.56),(0.86,0.42)],0.32,0.565,_bounce(WY,0.12,0.30,1.30,0.02,0.16),cam=WCAM)

@ex
def kneeling_chest_push():
    # Chest_Push_(single and multiple response): kneeling, the ball tight at the chest; explode the hips forward and push the ball away, fall forward and catch yourself on the hands, push back up and receive the ball again
    activate(('pectoralis major',),('triceps brachii','clavicular part of&deltoid','serratus anterior','rectus abdominis','gluteus maximus')); floor_mat(Y0-0.30,2.2,0.80); _mwall(WY-0.30); KY=Y0+0.28; L1=PB['thighL'].bone.length
    FL=[(0.0,2),(0.09,-7),(0.24,24),(0.34,44),(0.42,55),(0.52,57),(0.64,40),(0.76,14),(0.88,3)]; HN=[(0.0,12),(0.09,24),(0.24,-2),(0.34,-4),(0.52,0),(0.70,8),(0.88,10)]      # thigh leaning forward from vertical, hip bend
    def body(t):
        a=R(_per(FL,t)); h=_per(HN,t); reset(); rot('pelvis',a+R(4+h),'X'); move('pelvis',(0,KY,0.5)); upd(); hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY-L1*math.sin(a)-hm.y,0.064+L1*math.cos(a)-hm.z))); rot('neck',R(-0.45*math.degrees(a)),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): k=Vector((sgn*0.12,KY,0.064)); aim('thigh'+s,k-PB['thigh'+s].head); aim('shin'+s,(0,1,0.02)); aim('foot'+s,(0,0.96,-0.28)); aim('toe'+s,(0,1,0.0))
    HY=KY-0.80
    def hands(t,H,d,u):
        w=_keys([(0.0,0.0),(0.26,0.0),(0.40,1.0),(0.56,1.0),(0.72,0.0),(1.0,0.0)],t)
        if w<=0.0: return False
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); A=H+Vector((sgn*0.135,0.09,-0.02)); B=Vector((sgn*0.215,HY,0.055)); W=A.lerp(B,w); hd=d.lerp(Vector((sgn*0.10,-1,0.0)),w).normalized(); pn=Vector((-sgn*0.9,-0.2,0.0)).lerp(Vector((0,0,-1)),w).normalized()
            if w>0.999: _flat_palm(s,sgn,B,Vector((sgn*0.10,-1,0)).normalized(),Vector((0,0,-1)),lambda r:r.z-0.034,(sgn*0.7,1.0,0.3),(0,1,0),bar=(1,0,0))
            else: arm(s,sgn,W,(sgn*0.7,0.9,-0.1),tuple(pn),curl=FLAT,grab=False); _orient(s,hd,pn)
        return True
    return _ball_throw(body,[(0.0,64),(0.09,62),(0.22,92),(0.34,96),(0.52,60),(0.72,80),(0.88,66)],[(0.0,0.345),(0.09,0.34),(0.22,0.60),(0.34,0.58),(0.52,0.45),(0.72,0.56),(0.88,0.36)],0.76,0.21,_bounce(WY-0.30,0.12,0.30,1.05,0.04,0.62),hands=hands,cam=((3.35,Y0-1.55,1.50),(0.0,Y0-0.55,0.80),27))
