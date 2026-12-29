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
    """ball low between the legs, extend the whole body and throw it over the head backwards; it rolls back between the feet"""
    BR=0.12; YB=Y0+2.3
    def fly(u,A,C):
        if u<0.40: v=u/0.40; e=Vector((0,YB,BR)); return A.lerp(e,v)+Vector((0,0,4*0.42*v*(1-v)))
        v=smooth(min(1.0,max(0.0,(u-0.46)/0.54))); return Vector((0,YB+(C.y-YB)*v,BR+(C.z-BR)*max(0.0,(v-0.90)/0.10)))
    SQ=[(0.0,0.95),(0.10,0.98),(0.27,0.02),(0.45,0.10),(0.62,0.20),(0.82,0.85)]; HG=[(0.0,0.98),(0.10,1.0),(0.27,-0.05),(0.38,-0.12),(0.62,0.30),(0.82,0.92)]; EX=[(0.0,-8),(0.10,-8),(0.28,14),(0.40,16),(0.62,0),(0.82,-6)]; base=_stand_body(SQ,HG,EX,wx=0.245)
    def body(t):
        base(t)
        lift=0.13*max(0.0,math.sin(math.pi*max(0.0,min(1.0,(t-0.255)/0.17)))) if jump else 0.0; tip=smooth(max(0.0,min(1.0,(t-0.17)/0.085)))*(1-smooth(max(0.0,min(1.0,(t-0.40)/0.08))))
        P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,0,lift+0.035*tip))); upd()
        for sgn,s in ((1,'L'),(-1,'R')): f=-46*tip; _ball_leg(s,sgn,(sgn*0.245,Y0-0.150,BZ0+0.002+lift),f,x_out=0.16,pole=(0.32,-1,0.2),toe=(sgn*0.16,-1,-0.55 if lift>0.02 else 0.0))
    return _ball_throw(body,[(0.0,10),(0.09,8),(0.20,95),(0.285,178),(0.38,196),(0.55,120),(0.72,45),(0.88,14)],[(0.0,0.60),(0.09,0.60),(0.20,0.60),(0.285,0.60),(0.38,0.58),(0.55,0.56),(0.72,0.55),(0.88,0.60)],0.90,0.285,fly,BR=BR,cam=((3.35,Y0-1.45,1.55),(0.0,Y0+0.45,1.02),25))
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
def _one_arm_throw(body,AN,RD,TC,TR,fly,BR,s,free,cam,cover=0.0,rolls=4):
    """as _ball_throw with one hand under/behind the ball; the hand pushes from the side opposite to the direction of the throw. free(t) poses the other arm"""
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); mb=_mball(BR); C_={}; xs=Vector((1,0,0)); sg=1 if s=='L' else -1; fl=(TC-TR)%1.0
    def at(t): body(t%1.0); upd(); d=_arm_dir(_per(AN,t)); sh=PB['upper'+s].head.copy(); return d,sh+Vector((sg*0.02,0,0))+d*_per(RD,t)
    def pose(p):
        t=p%1.0
        if not C_: C_['R']=at(TR)[1]; C_['C']=at(TC)[1]
        d,H=at(t); u=((t-TR)%1.0)/fl; air=u<1.0; c=fly(u,C_['R'],C_['C']) if air else H; v=d.cross(xs)*1.0; v=v if v.dot(_arm_dir(_per(AN,t)-8)-d)>0 else -v; _one_ball(s,sg,H,BR,-v*0.92-d*0.40,d,tuple(xs*sg*0.6-v*0.8)); free(t)
        if OPT.get('gdbg'): print('OT %.3f'%t,'air' if air else 'held','ball',tuple(round(q,2) for q in c),'H',tuple(round(q,2) for q in H),'arm %.3f'%(PB['hand'+s].head-PB['upper'+s].head).length,[(k,round((PB['foot'+k].head-PB['thigh'+k].head).length,3)) for k in 'LR'])
        return dict(c=c,t=t)
    def update(st_,p): mb.location=st_['c']; mb.rotation_euler=(-rolls*math.pi*st_['t'],0,0)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bt_cam',cam)))
@ex
def supine_one_arm_throw():
    # Supine_One-Arm_Overhead_Throw: on the back, knees bent, the ball in one hand with the arm long behind the head; throw it forward while sitting up; it comes back from the wall into the hand
    activate(('rectus abdominis',),('latissimus dorsi left','pectoralis major&left','clavicular part of&deltoid&left','external oblique','long head of triceps brachii left','iliacus','psoas')); floor_mat(Y0+0.22,1.9,0.80); _mwall(WY,1.9)
    def free(t): sh=PB['upperR'].head.copy(); hp=PB['thighR'].head.copy(); u=(sh-hp).normalized(); W=hp+Vector((-0.17,0,0))+u*0.03+Vector((0,-0.02,0.0)); W.z=max(W.z,0.05); arm('R',-1,W,(-0.8,0.5,0.1),(0.6,0,-0.8),curl=FLAT,grab=False)
    return _one_arm_throw(_sit_body(SUK),[(0.0,262),(0.09,264),(0.20,196),(0.27,146),(0.38,106),(0.52,114),(0.66,120),(0.80,170),(0.93,253)],[(0.0,0.585),(0.09,0.585),(0.20,0.585),(0.27,0.59),(0.38,0.575),(0.52,0.56),(0.66,0.565),(0.80,0.55),(0.93,0.585)],0.66,0.262,_bounce(WY,0.095,0.42,1.18,0.05,0.10),0.095,'L',free,SCAM)
@ex
def one_arm_ball_slam():
    # One-Arm_Medicine_Ball_Slam: staggered stance, the ball in the hand on the side of the back leg; wind the arm up overhead rising onto the toes, slam the ball into the floor in front, catch it on the bounce
    activate(('rectus abdominis','external oblique'),('latissimus dorsi right','teres major right','scapular spinal part of deltoid right','pectoralis major&right','gluteus maximus'))
    SQ=[(0.0,0.18),(0.12,0.22),(0.32,0.0),(0.48,0.70),(0.60,0.72),(0.76,0.40),(0.90,0.20)]; HG=[(0.0,0.10),(0.12,0.12),(0.32,-0.10),(0.48,0.85),(0.60,0.90),(0.76,0.45),(0.90,0.14)]; base=_stand_body(SQ,HG,[(0.0,0),(0.12,0),(0.32,16),(0.48,-14),(0.60,-14),(0.76,-4),(0.90,0)],stag=0.40,wx=0.13,HL=[(0.0,0.5),(0.12,0.4),(0.32,1.0),(0.48,0.9),(0.60,0.9),(0.90,0.5)])
    def fly(u,A,C):
        F=Vector((A.x*0.6-0.02,A.y-0.05,0.095))
        if u<0.22: v=u/0.22; return A.lerp(F,v)
        v=(u-0.22)/0.78; return Vector((F.x+(C.x-F.x)*v,F.y+(C.y-F.y)*v,F.z+(C.z-F.z)*(1-(1-v)**2)))
    def free(t): sh=PB['upperL'].head.copy(); a=_per([(0.0,20),(0.12,10),(0.32,95),(0.48,-10),(0.60,-20),(0.76,5),(0.90,18)],t); _swing_arm('L',1,a,38,out=0.35,inw=-0.05)
    return _one_arm_throw(base,[(0.0,40),(0.12,34),(0.22,110),(0.32,186),(0.37,172),(0.455,62),(0.58,40),(0.72,46),(0.88,44)],[(0.0,0.52),(0.12,0.53),(0.22,0.56),(0.32,0.585),(0.37,0.585),(0.455,0.585),(0.58,0.57),(0.72,0.55),(0.88,0.52)],0.70,0.44,fly,0.095,'R',free,((-2.75,Y0-2.35,1.50),(0.0,Y0-0.15,1.02),32),rolls=2)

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
