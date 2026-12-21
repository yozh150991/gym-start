# ======================= batch 46 (2026-12-21)
@ex
def plyo_push_up():
    # Plyo_Push-up: straight body on the toes, hands about shoulder width; lower the chest toward the floor, then push up as fast as possible
    # so the hands leave the floor, land and absorb into the next rep (cycle2, one rep)
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus','serratus anterior','rectus abdominis'))
    body=_pu_body(Y0+0.62); C_={}; hi=OPT.get('pp_hi',0.53); lo=OPT.get('pp_lo',0.24)
    ZS=[(0.0,0.0),(0.30,-1.0),(0.42,0.0),(0.50,OPT.get('pp_air',0.42)),(0.58,0.02),(0.66,-0.22),(0.84,0.0),(1.0,0.0)]      # shoulder height: <0 below the top (x(hi-lo)), >0 above it (x0.3 m)
    def pose(p):
        t=p%1.0; v=_cr(ZS,t); z=hi+(v*(hi-lo) if v<0 else v*0.30)
        if 'HY' not in C_: _bisect(body,R(45),R(89),hi); C_['HY']=_shmid().y-0.01
        _bisect(body,R(40),R(89),z); lift=max(0.0,z-hi)*0.85      # hands come off the floor a little less than the shoulders rise
        for sgn,s in ((1,'L'),(-1,'R')): _palm(s,sgn,sgn*0.25,C_['HY'],0.05,(0.55,1.0,0.35),lift=lift,pd=(0,0.6,-0.8))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('pp_cam',((2.35,Y0-2.05,1.15),(0.0,Y0+0.10,0.32),46))))

def _lunge_jump(mode):
    """jump from a lunge (cycle2): split = feet come together in the air and go back to the same lunge; scissors = legs switch in the air"""
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('long head of biceps femoris','semitendinosus','soleus','medial head of gastrocnemius','adductor magnus'),through=ERECT)
    Q=[(0.0,1.0),(0.12,1.0),(0.32,0.0),(0.62,0.0),(0.82,1.0),(1.0,1.0)]      # lunge depth (1 = rear knee near the floor)
    AIR=[(0.0,0.0),(0.30,0.0),(0.34,0.04),(0.47,OPT.get('lj_h',0.26)),(0.60,0.04),(0.64,0.0),(1.0,0.0)]
    TOE=[(0.0,0.0),(0.24,0.0),(0.32,1.0),(0.60,1.0),(0.66,0.0),(1.0,0.0)]
    SW=[(0.0,0.0),(0.33,0.0),(0.61,1.0),(1.0,1.0)]      # scissors: legs switch while airborne
    TG=[(0.0,0.0),(0.33,0.0),(0.47,1.0),(0.61,0.0),(1.0,0.0)]      # split: feet together at the top
    ARM=[(0.0,-0.35),(0.26,-0.45),(0.40,1.0),(0.52,0.9),(0.70,0.05),(1.0,-0.35)]
    FY,BY=OPT.get('lj_fy',0.40),OPT.get('lj_by',0.44)
    def foot(front,sgn,d):
        """ground ankle target and foot direction for the front or the rear leg at lunge depth d"""
        if front: return Vector((sgn*0.12,Y0-FY,0.075)),Vector((sgn*0.06,-0.93,-0.36))
        return Vector((sgn*0.12,Y0+BY,OPT.get('lj_rz',0.168)+0.02*(1-d))),Vector((0,-0.45,-0.89))      # rear heel up, on the ball of the foot
    def pose(p):
        t=p%1.0; half=0 if t<0.5 else 1; u=(t%0.5)/0.5
        d=max(0.0,min(1.0,_cr(Q,u))); h=max(0.0,_cr(AIR,u)); tp=max(0.0,min(1.0,_cr(TOE,u))); am=_cr(ARM,u)
        if mode=='scissors': fr0='L' if half==0 else 'R'; sw=max(0.0,min(1.0,_cr(SW,u))); tg=0.0
        else: fr0='L'; sw=0.0; tg=max(0.0,min(1.0,_cr(TG,u)))
        reset(); pz=OPT.get('lj_z1',0.80)-OPT.get('lj_dz',0.28)*d+h+0.05*tp; py=Y0+0.02
        rot('pelvis',R(4+4*d),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-4),'X'); rot('neck',R(-6),'X')
        hip=(PB['thighL'].head+PB['thighR'].head)/2
        for sgn,s in ((1,'L'),(-1,'R')):
            fA,dA=foot(s==fr0,sgn,d); fB,dB=foot(s!=fr0,sgn,d)
            a_=fA.lerp(fB,smooth(sw)); fd=dA.lerp(dB,smooth(sw)).normalized()
            under=Vector((sgn*0.12,hip.y+0.02,0.10)); a_=a_.lerp(under,tg)      # split: both feet under the hips at the top
            mid=4*sw*(1-sw); a_=a_+Vector((0,0,h+0.10*tp+0.20*mid))      # the swinging feet pass under the body with bent knees
            fd=(fd+Vector((0,0,-0.6*tp))).normalized()
            fr=(s==fr0)!=(sw>0.5)
            kp=(sgn*0.1,-1,0.2) if fr else (sgn*0.05,-0.4,-1.0)
            leg(s,sgn,a_,kp,tuple(fd))
            if not fr and h<0.01: aim('toe'+s,(0,-1,0.10))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=0.56; a=R(10+120*am) if am>=0 else R(10+70*am)
            w=sh+Vector((sgn*(0.06+0.08*max(0.0,math.cos(a))),-math.sin(a)*L,-math.cos(a)*L))      # arms swing forward and up for lift
            arm(s,sgn,w,(sgn*1.0,0.2,0.0),Vector((-sgn,0,0)),grab=False,curl=FLAT,via=(0,-1,0)); flat_hand(s,(w-sh).normalized())
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lj_cam',((2.55,Y0-1.85,1.40),(0.0,Y0+0.02,0.95),40))))

@ex
def split_jump():
    # Split_Jump: lunge stance, front knee bent over the midfoot, rear knee nearly touching the floor; extend both legs and jump as high as
    # possible swinging the arms, bring the feet together in the air and back to the same lunge as you land, absorbing into the next rep
    return _lunge_jump('split')

@ex
def scissors_jump():
    # Scissors_Jump: lunge stance; extend both legs and jump as high as possible swinging the arms, switch the legs in the air (front leg back,
    # rear leg forward) and land in the opposite lunge, absorbing the impact; repeat (cycle: left front 0..0.5, right front 0.5..1)
    return _lunge_jump('scissors')

def _hop(mode):
    """countermovement jump in place (cycle2): kick2 = both heels kicked up to the buttocks; kick1 = standing on the left leg with the right
    knee raised, hop on the left leg and kick that heel to the buttock"""
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'),('long head of biceps femoris','semitendinosus','semimembranosus','soleus'),through=ERECT)
    SQ=[(0.0,0.0),(0.28,1.0),(0.38,0.0),(0.66,0.0),(0.76,0.6),(0.90,0.05),(1.0,0.0)]
    AH=OPT.get('hp_h',0.26 if mode=='kick2' else 0.18)
    AIR=[(0.0,0.0),(0.36,0.0),(0.39,0.03),(0.51,AH),(0.63,0.03),(0.66,0.0),(1.0,0.0)]
    TOE=[(0.0,0.0),(0.32,0.0),(0.38,1.0),(0.62,1.0),(0.68,0.0),(1.0,0.0)]
    KK=[(0.0,0.0),(0.40,0.0),(0.50,1.0),(0.55,1.0),(0.63,0.0),(1.0,0.0)]      # heel kick in the air
    def pose(p):
        t=p%1.0; q=max(0.0,min(1.0,_cr(SQ,t))); h=max(0.0,_cr(AIR,t)); tp=max(0.0,min(1.0,_cr(TOE,t))); kk=max(0.0,min(1.0,_cr(KK,t)))
        reset(); dz=0.18 if mode=='kick2' else 0.14
        pz=0.82-dz*q+h+0.09*tp; py=Y0+0.02+0.06*q
        rot('pelvis',R(3+20*q),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-5*q),'X'); rot('neck',R(-8*q),'X')
        if mode=='kick1':
            aim('thighR',(-0.04,-0.97,-0.10)); aim('shinR',(0,-0.12,-1)); aim('footR',(0,-0.75,-0.66))      # right knee held up in front, hip at 90 deg
        for sgn,s in ((1,'L'),(-1,'R')):
            if mode=='kick1' and s=='R': continue
            x=0.15 if mode=='kick2' else 0.09
            an_=Vector((sgn*x,Y0-0.04+0.05*tp,0.074+h+0.10*tp)); fz=-0.36-0.55*tp
            hip=PB['thigh'+s].head.copy(); bk=Vector((sgn*(x-0.01),hip.y+OPT.get('hp_ky',0.26),hip.z-OPT.get('hp_kz',0.18))); an_=an_.lerp(bk,kk)      # heel flicked up behind toward the buttock
            kp=knee_over_toes(s,sgn,tuple(an_),18) if h<0.01 else (sgn*0.15,-1.0,-0.6)
            leg(s,sgn,an_,kp,(sgn*0.15,-0.88+0.4*tp+0.5*kk,fz+0.4*kk))
        g={}; T3=tf('chest').to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); sw=math.sin(2*math.pi*t)*(0.12 if mode=='kick1' else 0.0)*sgn
            w=sh+Vector((sgn*0.10,-0.18-sw,-0.30))      # elbows bent about 90 deg at the sides (kick1: arms swing a little, opposite)
            arm(s,sgn,w,(sgn*0.4,0.8,-0.5),Vector((-sgn,0,0)),grab=True)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('hp_cam',((2.40,Y0-2.45,1.50),(0.0,Y0+0.05,1.10),44))))

@ex
def double_leg_butt_kick():
    # Double_Leg_Butt_Kick: standing with the knees slightly bent; dip quickly and jump for maximum height, flexing the knees to kick the heels
    # up toward the buttocks, land with the knees partly bent absorbing the impact
    return _hop('kick2')

@ex
def single_leg_butt_kick():
    # Single_Leg_Butt_Kick: standing on one leg with the other knee raised; counter-jump off the standing leg, flick that heel up to the buttock,
    # bring the leg back under the hips and land; the raised leg stays put
    return _hop('kick1')

@ex
def vertical_swing():
    # Vertical_Swing: a dumbbell held in both hands hanging between the legs, back straight, head up; swing it back between the legs bending at
    # the hips and knees, then drive the hips, knees and ankles to jump and swing the dumbbell overhead; land softly, bring it down to the torso
    # and back between the legs (cycle2, one rep)
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus'),('rectus femoris','vastus','clavicular part of&deltoid','acromial part of&deltoid','longissimus','soleus'),through=ERECT)
    db=dumbbell(0.06,0.07,0.08)
    HG=[(0.0,0.62),(0.22,1.0),(0.36,0.15),(0.46,0.0),(0.62,0.0),(0.74,0.3),(0.88,0.75),(1.0,0.62)]      # hip hinge
    KN=[(0.0,0.5),(0.22,0.75),(0.36,0.1),(0.46,0.0),(0.62,0.05),(0.70,0.45),(0.88,0.5),(1.0,0.5)]      # knee bend
    AIR=[(0.0,0.0),(0.38,0.0),(0.41,0.02),(0.50,OPT.get('vs_h',0.12)),(0.59,0.02),(0.62,0.0),(1.0,0.0)]
    TOE=[(0.0,0.0),(0.34,0.0),(0.40,1.0),(0.60,1.0),(0.66,0.0),(1.0,0.0)]
    PH=[(0.0,-2.0),(0.22,-12.0),(0.36,40.0),(0.48,168.0),(0.56,168.0),(0.70,70.0),(0.82,20.0),(1.0,-2.0)]      # arm angle from hanging (0) forward to overhead (168); negative: back between the legs
    def pose(p):
        t=p%1.0; hg=_cr(HG,t); kn=_cr(KN,t); h=max(0.0,_cr(AIR,t)); tp=max(0.0,min(1.0,_cr(TOE,t))); ph=R(_cr(PH,t))
        reset(); pz=0.82-0.20*kn+h+0.08*tp; py=Y0+0.04+0.10*hg
        rot('pelvis',R(4+48*hg),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-12*hg),'X'); rot('neck',R(-22*hg),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=Vector((sgn*0.24,Y0-0.04+0.05*tp,0.074+h+0.10*tp)); fz=-0.36-0.55*tp
            leg(s,sgn,an_,knee_over_toes(s,sgn,tuple(an_),22) if h<0.01 else (sgn*0.3,-1,0.1),(sgn*0.30,-0.85+0.4*tp,fz))
        Tc=tf('chest'); R3=Tc.to_3x3(); fw=(R3@Vector((0,-1,0))).normalized(); up=(R3@Vector((0,0,1))).normalized()
        sm=_shmid(); L=OPT.get('vs_L',0.58); d=(-up*math.cos(ph)+fw*math.sin(ph)).normalized(); H=sm+d*L; xs=(R3@Vector((1,0,0))).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,H+xs*sgn*0.045,(sgn*1.0,0.3,0.0),-d.cross(xs) if math.sin(ph)>=0 else d.cross(xs),bar=tuple(xs),sq=0.03,via=tuple(fw),tw=R(OPT.get('vs_tw',160)))      # both fists side by side on the handle, overhand; fixed twist (the free one flipped -20 -> 172 going overhead)
        return dict(g=g,xs=xs,d=d)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; d=st_['d']; place(db,c+d*OPT.get('vs_dd',0.24),d)      # the dumbbell hangs on end below the cupped hands (held across it would not fit between the thighs)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('vs_cam',((2.45,Y0-2.45,1.60),(0.0,Y0+0.05,1.20),46))))

@ex
def push_up_to_side_plank():
    # Push_Up_to_Side_Plank: push-up position on the toes, hands just outside shoulder width; do one push-up, and as you come up shift onto the
    # left hand and turn into a side plank with the right arm reaching to the ceiling; lower the arm back, do another push-up, turn to the
    # other side (cycle: left side plank 0..0.5, right 0.5..1)
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('pectoralis major','triceps brachii','external oblique'),('internal oblique','rectus abdominis','clavicular part of&deltoid','acromial part of&deltoid','gluteus medius','serratus anterior'))
    body=_pu_body(Y0+0.62); C_={}; hi=OPT.get('ps2_hi',0.53); lo=OPT.get('ps2_lo',0.24)
    def pose(p):
        t=p%1.0; side='L' if t<0.5 else 'R'; q=(t%0.5)/0.5
        k=(1-math.cos(2*math.pi*min(1.0,q/0.40)))/2 if q<0.40 else 0.0      # the push-up
        rr=smooth(max(0.0,min(1.0,(q-0.40)/0.18)))*smooth(max(0.0,min(1.0,(0.97-q)/0.20)))      # turn into the side plank and back
        if 'HY' not in C_: _bisect(body,R(45),R(89),hi); C_['HY']=_shmid().y-0.01
        _bisect(body,R(40),R(89),hi-(hi-lo)*k); upd()
        sg=1 if side=='L' else -1; ss='L' if side=='L' else 'R'; fs='R' if side=='L' else 'L'
        P_=Vector((sg*0.30,C_['HY']-0.02,0.03)); T_=PB['toe'+ss].tail.copy(); S_=PB['upper'+ss].head.copy(); ax=(S_-T_).normalized(); ang=R(OPT.get('ps2_rot',86))*rr      # roll about the support shoulder-to-foot line: the support arm stays under the shoulder
        for sgx in (1,-2):
            PB['pelvis'].matrix=Matrix.Translation(T_)@Matrix.Rotation(sgx*ang if sgx==1 else -2*ang,4,ax)@Matrix.Translation(-T_)@PB['pelvis'].matrix; upd()
            if rr<1e-4 or PB['upper'+fs].head.z>=PB['upper'+ss].head.z: break      # the free side's shoulder turns up to the ceiling
        dz=OPT.get('toe_z',0.046)-min(PB['toeL'].tail.z,PB['toeR'].tail.z)+OPT.get('ps2_fe',0.034)*rr
        if dz>0: P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,0,dz)))      # keep the lower foot on the floor (on its side the outer edge sat 3 cm below the toe tip)
        _palm(ss,sg,P_.x,P_.y,0.08,(1.0,0.45,0.35),pd=(0,0.6,-0.8))      # support hand stays planted
        shf=PB['upper'+fs].head.copy(); sgf=-sg; fl=Vector((sgf*0.30,C_['HY']-0.02,0.0))
        if rr<0.02: _palm(fs,sgf,fl.x,fl.y,0.08,(1.0,0.45,0.35),pd=(0,0.6,-0.8))
        else:
            top=shf+Vector((0,0,0.60)); a=fl+Vector((0,0,0.05+(OPT.get('ps2_a0',0.13)-0.05)*min(1.0,rr/0.15))); bul=math.sin(math.pi*rr)
            w=a.lerp(top,rr)+Vector((sgf*0.15*bul,-0.05*bul,0.10*bul))      # the free arm lifts off the floor and reaches up to the ceiling
            arm(fs,sgf,w,(sgf*1.0,0.6,0.3),Vector((0,1,0)).lerp(Vector((-sgf,0,0)),rr).normalized(),grab=False,curl=FLAT,tw=R(157+(OPT.get('ps2_ftw',100)-157)*rr)); flat_hand(fs,Vector((0,-1,-0.05)).lerp((w-shf).normalized(),min(1.0,rr*2)).normalized())      # twist eased from the flat palm (157): the free one flipped 12 -> 172
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ps2_cam',((1.75,Y0-2.75,1.55),(0.0,Y0+0.05,0.58),48))))

def _fitball(R=0.275):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0,segments=48,ring_count=24); b=bpy.context.object; b.name='fitball'; b.data.materials.append(mat('fitball',(0.12,0.30,0.62),0.45)); bpy.ops.object.shade_smooth(); b.scale=(R,R,R); return b

def _cross_arms(dy=0.04):
    """forearms crossed on the chest, hands on the opposite shoulders (as janda_sit_up), fixed twist"""
    Tc=tf('chest'); Rc=Tc.to_3x3()
    for sgn,s,d in ((1,'L',0.0),(-1,'R',-dy)):
        w=Tc@Vector((-sgn*0.12,-0.245+d,1.12))
        arm(s,sgn,w,Rc@Vector((sgn*0.6,-0.5,-1.0)),Rc@Vector((0,1,0)),curl=FLAT,grab=False,tw=R(2)); flat_hand(s,Rc@Vector((-sgn*0.45,0,1.0)))

@ex
def exercise_ball_crunch():
    # Exercise_Ball_Crunch: lying back on an exercise ball with the lower back on its curve, knees bent and feet pressed into the floor, the upper
    # torso hanging back off the top of the ball, arms crossed on the chest; curl the shoulders up keeping the hips still, lower back to the stretch
    activate(('rectus abdominis',),('external oblique','internal oblique'))
    RB_=0.275; bl=_fitball(RB_); YH=Y0+0.10; PZ=OPT.get('eb_pz',0.66); C_={}
    def pose(p):
        e=smooth(p); supine(PZ,YH,OPT.get('eb_tilt',-4))
        for b,k0,k1 in (('spine2',-7,9),('spine3',-9,12),('chest',-7,10)): rot(b,R(k0+(k1-k0)*e),'X')      # over the ball (extended) -> curled up
        rot('neck',R(6+10*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.20,hip.y-OPT.get('eb_ay',0.50),0.075),(sgn*0.3,-0.4,1.0),(sgn*0.08,-0.93,-0.36))      # feet flat on the floor, knees bent
        _cross_arms()
        if 'B' not in C_:
            l=PB['spine1'].head.lerp(PB['spine2'].head,0.5); C_['B']=Vector((0,l.y,RB_))
        return {}
    def update(st_,p): bl.location=C_['B']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('eb_cam',((2.45,Y0-1.25,1.35),(0.0,Y0+0.10,0.55),42))))

@ex
def push_ups_feet_on_ball():
    # Push-Ups_With_Feet_On_An_Exercise_Ball: hands wide on the floor with the arms straight, toes on top of an exercise ball so the body is
    # raised; lower until the chest nearly touches the floor, press back up and squeeze the chest
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.05)
    activate(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','serratus anterior','rectus abdominis'))
    RB_=0.275; bl=_fitball(RB_); TZ=2*RB_+0.035; OPT['toe_z']=TZ
    body=_pu_body(Y0+0.80); C_={}; hi=OPT.get('fb_hi',0.53); lo=OPT.get('fb_lo',0.22)
    def pose(p):
        e=smooth(p)
        if 'HY' not in C_: _bisect(body,R(70),R(125),hi); C_['HY']=_shmid().y-0.01
        _bisect(body,R(70),R(125),hi-(hi-lo)*e)
        for sgn,s in ((1,'L'),(-1,'R')): _palm(s,sgn,sgn*OPT.get('fb_x',0.42),C_['HY'],0.12,(1.0,0.45,0.35))
        if 'B' not in C_: tt=(PB['toeL'].tail+PB['toeR'].tail)/2; C_['B']=Vector((0,tt.y+0.02,RB_))
        return {}
    def update(st_,p): bl.location=C_['B']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('fb_cam',((2.45,Y0-1.85,1.20),(0.0,Y0+0.30,0.35),46))))

@ex
def exercise_ball_pull_in():
    # Exercise_Ball_Pull-In: push-up position on straight arms, the lower shins on top of an exercise ball and the legs straight; keeping the
    # back flat and the upper body still, pull the knees in toward the chest rolling the ball forward, return to the start
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.20)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','rectus femoris','serratus anterior','triceps brachii'))
    RB_=0.275; bl=_fitball(RB_); S=Vector((0,Y0-OPT.get('pi_sy',0.30),OPT.get('pi_sz',0.535))); AZ=2*RB_+0.09; C_={}
    def pose(p):
        e=smooth(p); ph=R(OPT.get('pi_p0',-4)+(OPT.get('pi_p1',-34)-OPT.get('pi_p0',-4))*e)      # torso from the shoulders toward the hips: below the horizontal (negative = hips higher)
        u=Vector((0,-math.cos(ph),math.sin(ph)))      # hips -> shoulders (ph < 0: the hips sit higher than the shoulders)
        reset(); rot('pelvis',math.atan2(-u.y,u.z),'X'); rot('neck',R(-14),'X'); rot('head',R(-6),'X'); upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+(S-_shmid())); upd()
        hip=(PB['thighL'].head+PB['thighR'].head)/2
        if 'd0' not in C_: Ll=(PB['thighL'].bone.length+PB['shinL'].bone.length)*OPT.get('pi_lf',0.985); C_['d0']=math.sqrt(max(0.0,Ll**2-(hip.z-AZ)**2))      # start just within reach (0.80 m was out of reach: the knee popped once it came in range)
        if 'a0' not in C_: C_['a0']=hip.y+C_['d0']
        ay=C_['a0']+(S.y+OPT.get('pi_a1',0.58)-C_['a0'])*e
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.09,ay,AZ),(sgn*0.05,0.1,-1.0),(sgn*0.03,0.95,-0.30))      # shins on the ball, tops of the feet back
        for sgn,s in ((1,'L'),(-1,'R')): _palm(s,sgn,sgn*0.22,S.y-0.01,0.05,(0.5,1.0,0.35),pd=(0,0.6,-0.8))
        K=(PB['shinL'].head+PB['shinR'].head)/2; A=(PB['shinL'].tail+PB['shinR'].tail)/2
        def gap(y):
            c=Vector((0,y,RB_)); d=A-K; u_=max(0.0,min(1.0,(c-K).dot(d)/d.dot(d))); return (K+d*u_-c).length-(RB_+OPT.get('pi_cg',0.06))
        lo_,hi_=A.y-0.05,A.y+0.45
        for _ in range(24):
            m=(lo_+hi_)/2
            if gap(m)<0: lo_=m
            else: hi_=m
        C_['B']=Vector((0,(lo_+hi_)/2,RB_))
        return {}
    def update(st_,p): bl.location=C_['B']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pi_cam',((2.45,Y0-1.65,1.25),(0.0,Y0+0.25,0.42),44))))

@ex
def ball_leg_curl():
    # Ball_Leg_Curl: on the back with the heels on top of an exercise ball and the legs straight; raise the hips so the weight is on the
    # shoulder blades and the feet, curl the knees pulling the ball in toward the hips, pause, roll it back out
    OPT.setdefault('pronfix',1); YH=Y0+0.25; floor_mat(YH-0.10,2.20)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'))
    RB_=0.275; bl=_fitball(RB_); AZ=2*RB_+OPT.get('bl_az',0.10); SZ=OPT.get('bl_sz',0.105); C_={}
    def pose(p):
        e=smooth(p); ps=R(OPT.get('bl_p0',24)+(OPT.get('bl_p1',36)-OPT.get('bl_p0',24))*e)      # hips raised: torso angle up from the floor toward the feet
        supine(0.3,YH,-math.degrees(ps)); upd(); P=PB['pelvis'].head.copy(); sm=_shmid(); move('pelvis',P+(Vector((0,YH+0.42,SZ))-sm)); upd()
        rot('neck',R(math.degrees(ps)+OPT.get('bl_nk',10)),'X'); hip=(PB['thighL'].head+PB['thighR'].head)/2      # chin tucked so the head lies on the mat (in line with the raised torso it went 8 cm into the floor)
        if 'a0' not in C_: C_['a0']=hip.y-math.sqrt(max(0.0,0.79**2-(AZ-hip.z)**2))
        ay=C_['a0']+(hip.y-OPT.get('bl_d1',0.50)-C_['a0'])*e
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.09,ay,AZ),(sgn*0.05,-0.2,1.0),(sgn*0.03,-0.30,0.95))      # heels on the ball, toes up
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.45,0.05),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))      # palms on the mat beside the hips
        an=(PB['shinL'].tail+PB['shinR'].tail)/2; C_['B']=Vector((0,an.y-OPT.get('bl_by',0.03),RB_))      # the ball rolls under the heels
        return {}
    def update(st_,p): bl.location=C_['B']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bl_cam',((2.45,Y0-1.25,1.25),(0.0,Y0+0.0,0.40),44))))
