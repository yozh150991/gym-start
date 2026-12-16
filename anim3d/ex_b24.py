# ex_b24.py — batch 24 (exec'd by ex_an.py after ex_b23.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _military_bench(YH,ST,BZ):
    """upright press bench: seat at ST and a short backrest that ends at BZ (mid shoulder blades), so a bar can pass behind the head"""
    box('seat',(0,YH+0.01,ST-0.045),(0.30,0.32,0.08),PAD); box('spost',(0,YH-0.02,(ST-0.08)/2),(0.06,0.06,ST-0.08),STEEL)
    yb=YH+0.20; box('back',(0,yb,(ST+BZ)/2+0.02),(0.29,0.08,BZ-ST),PAD,(R(-8),0,0)); box('bpost',(0,yb+0.07,BZ/2),(0.06,0.06,BZ),STEEL)
    for y in (YH-0.10,yb+0.07): box('foot',(0,y,0.025),(0.50,0.06,0.05),STEEL)

def _behind_neck_press(seated):
    """barbell from the upper trapezius behind the head to locked arms overhead; wide overhand grip"""
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',60)      # natural twist here is -15..-20 deg: inside arm()'s iterations it crossed the -30 limit, flipped +360 and left the fist 11 cm off the bar at the bottom (user: grip and bar change at the lowest point)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior','supraspinatus'))
    bb=barbell(0.20,1.0,1); YH=Y0; ST=0.45; PZ=ST+0.13
    if seated: _military_bench(YH,ST,OPT.get('mb_bz',1.02))
    def pose(p):
        e=smooth(p)
        if seated:
            reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,PZ))
            for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.24,YH-0.46,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        else: reset(); stand_legs(wx=0.16)
        kh=smooth(min(1.0,max(0.0,(e-0.35)/0.5))); rot('neck',R(OPT.get('bn_neck',14)*(1-kh)),'X'); sm=_shmid(); g={}      # head stays forward until the bar is above it (it came back into the rising bar: bar through the back of the head at p 0.2-0.3)
        lo=Vector((0,sm.y+OPT.get('bn_y',0.10),sm.z+OPT.get('bn_z',0.17))); hi=Vector((0,sm.y+0.03,sm.z+OPT.get('bn_top',0.545))); c=lo.lerp(hi,e); c.y=lo.y+(hi.y-lo.y)*e*e      # bar rises straight behind the head first, then drifts over it
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('bn_w',0.36),0,0)),Vector((sgn*1.0,0.3,-0.7)),(0,-1,0.2),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('bn_cam',((2.35,Y0+1.85,1.65),(0.0,Y0,1.20),42))))

@ex
def seated_bb_behind_neck_press():
    # Seated_Barbell_Military_Press: sitting on a press bench, bar behind the head on the upper back, grip wider than the shoulders;
    # press it overhead to locked arms, lower it behind the head to ear level
    return _behind_neck_press(True)

@ex
def bb_press_behind_neck():
    # Standing_Barbell_Press_Behind_Neck: standing, bar on the upper back behind the neck, wide overhand grip; press it overhead to
    # locked arms, lower it behind the head
    return _behind_neck_press(False)

@ex
def reverse_grip_bench():
    # Reverse_Triceps_Bench_Press: flat bench, underhand shoulder-width grip, elbows close to the body; lower the bar to the middle of
    # the chest, press back up to locked arms
    activate(('triceps brachii',),('clavicular head of pectoralis major','sternocostal head of pectoralis major','clavicular part of&deltoid','anconeus'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); bb=barbell()
    for sx in (1,-1):
        box('upr',(sx*0.56,YH+0.72,0.62),(0.06,0.06,1.24),STEEL); box('hook',(sx*0.56,YH+0.665,1.02),(0.07,0.06,0.05),STEEL); box('hk2',(sx*0.56,YH+0.64,1.05),(0.07,0.02,0.06),STEEL)
        box('ubase',(sx*0.56,YH+0.72,0.025),(0.12,0.55,0.05),STEEL)
    def pose(p):
        supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); e=smooth(p)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2
        c=Vector((0,(sy-OPT.get('rb_y',0.17))*(1-e)+(sy-0.01)*e,(PZ+OPT.get('rb_z',0.17))*(1-e)+(sz+0.545)*e)); g={}      # p=0: bar on the middle of the chest
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('rb_w',0.21),0,0)),(sgn*0.30,-1.0,-0.55),(0,1,0.15),bar=(1,0,0))      # palms toward the head (underhand), elbows by the sides
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

@ex
def jm_press():
    # JM_Press: flat bench, close grip, bar over the upper chest on locked arms, elbows in; lower the bar toward the chin as in a lying
    # triceps extension with the elbows drifting toward the feet, press back up
    OPT.setdefault('pronfix',1)
    activate(('triceps brachii',),('clavicular head of pectoralis major','clavicular part of&deltoid','anconeus'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); bb=barbell()
    def pose(p):
        supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); e=smooth(p)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2
        top=Vector((0,sy-0.04,sz+0.545)); bot=Vector((0,sy+OPT.get('jm_y',0.06),PZ+OPT.get('jm_z',0.30))); c=top.lerp(bot,e); g={}      # p=0 locked out over the upper chest
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.19,0,0)),(sgn*0.30,-1.0,-0.20),(0,-1,0.15),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.45,YH-0.95,1.55),(0.0,YH+0.30,0.70),44))

@ex
def incline_db_fly_twist():
    # Incline_Dumbbell_Flyes_-_With_A_Twist: 30 deg incline, dumbbells overhead with the palms turned toward the face (little fingers
    # together); lower the arms out to the sides turning the palms up, raise them back turning the palms in toward the face
    OPT.setdefault('pronfix',1)
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','biceps brachii','coracobrachialis'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}; A=R(30)
    t=Vector((0,math.cos(A),math.sin(A))); nu=Vector((0,-math.sin(A),math.cos(A))); X=Vector((1,0,0))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90+30),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-6),'X'); feet_floor(YH,0.40)
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=OPT.get('fly_L',0.53)      # slight bend at the elbows
            ph0=math.asin(max(-0.5,min(0.5,(OPT.get('fly_x0',0.145)-abs(sh.x))/L))); ph=ph0+(R(74)-ph0)*e      # p=0: dumbbells end to end over the chest, little fingers together (user: hands were wide apart at the top)
            Zv=Vector((0,0,1)); Yh=Vector((0,1,0)); vu=nu.lerp(Zv,OPT.get('fly_vert',1.0)).normalized(); fh=t.lerp(Yh,OPT.get('fly_vert',1.0)).normalized()      # arc in the vertical plane: arms point straight up over the upper chest (perpendicular to the 30 deg pad they leaned over the face; user: arms looked crossed at the top)
            w=sh+X*sgn*math.sin(ph)*L+vu*math.cos(ph)*L-fh*OPT.get('fly_dy',0.03)
            up=X*(-sgn*math.cos(ph))+vu*math.sin(ph); face=fh      # palms toward the face (thumbs out, little fingers in)
            pd=face.lerp(up,e).normalized(); bx=(X*sgn*(1-e)+fh*e).normalized()      # handle across the knuckles: along X at the top (dumbbells end to end), along the body at the bottom (palms up); X*sgn: with +X for both the right hand's mid-arc line was ~90 deg off its knuckles and the wrist deviation flipped (user: right arm jerks)
            g[s]=arm(s,sgn,w,X*sgn*0.35+fh*0.35-vu,pd,bar=bx,tw=R(OPT.get('fly_tw0',-20)+(OPT.get('fly_tw1',-3)-OPT.get('fly_tw0',-20))*e))      # explicit twist: the bar-derived palm flipped the right forearm (-42 -> 172)
            if OPT.get('flydbg'): print('FLY',s,'p %.3f'%p,'KA',tuple(round(v,2) for v in KA[s]),'bx',tuple(round(v,2) for v in bx),'hand',tuple(round(v,2) for v in (PB['hand'+s].tail-PB['hand'+s].head).normalized()))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=tuple(OPT.get('fly_cam',((1.15,YH-2.75,1.65),(0.0,YH+0.10,0.98),58))))

@ex
def single_arm_cable_crossover():
    # Single-Arm_Cable_Crossover: between two high pulleys, staggered stance, leaning forward, both hands together in front; keep the
    # left hand there and let the right arm open out to the side with a soft elbow, bring it back in
    activate(('sternocostal head of pectoralis major right','clavicular head of pectoralis major right'),('clavicular part of deltoid&right','short head of biceps brachii&right','serratus anterior&right'))
    TX=1.05; ty=Y0+0.15; stw={sx:Stack(ty,0.0,2.30,x0=sx*TX) for sx in (1,-1)}
    PT={sx:Vector((sx*(TX-0.14),ty-0.12,2.08)) for sx in (1,-1)}
    for sx in (1,-1): pulley(tuple(PT[sx])); beam('pbr',(sx*(TX-0.14),ty-0.02,PT[sx].z+0.075),PT[sx]+Vector((0,0,0.075)),0.03,STEEL)
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}; L0={}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.0,ZH-0.04)); spine(OPT.get('cx_lean',14)); rot('neck',R(-8),'X')
        leg('L',1,(0.13,Y0-0.24,0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36)); leg('R',-1,(-0.13,Y0+0.24,0.068),(0,-1,0.15),(-0.06,-0.93,-0.36))
        g={}; Rr=0.52
        for sgn,s,th in ((1,'L',R(-15)),(-1,'R',R(-15+OPT.get('sx_rng',93)*e))):      # p=0 hands together in front (th<0 crosses in); the right arm opens
            sh=PB['upper'+s].head.copy(); k=(th-R(-15))/R(93); w=sh+Vector((sgn*math.sin(th)*Rr,-math.cos(th)*Rr,-0.28+0.30*k))
            pd=Vector((-sgn,0,-0.25)).lerp(Vector((0,-1,0.15)),k)
            g[s]=arm(s,sgn,w,(sgn*0.6,0.8,-0.5),pd,sq=0.04)
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); setcyl(cb[s],gp,PT[sgn]); L=(PT[sgn]-gp).length
            if s not in L0: L0[s]=L
            stw[sgn].set(max(0.0,0.3+(L0[s]-L)*0.8))      # both stacks held up; the right one drops as its arm opens
    return dict(F=0.0,pose=pose,update=update,cam=((1.65,Y0-3.05,1.55),(0.0,Y0-0.05,1.10),38))

@ex
def cable_hip_adduction():
    # Cable_Hip_Adduction: standing on the right leg, cuff on the left ankle from a low pulley on the left, left hand on the tower;
    # pull the straight left leg across in front of the standing leg, let it back out toward the pulley
    activate(('adductor longus&left','adductor magnus&left','gracilis&left','adductor brevis&left'),('pectineus&left',))
    st,pp=_side_tower(1,Y0-0.05,0.13,X=OPT.get('ha_tx',0.88)); cuff=cyl('cuff',(0,0,0),(0,0,0.06),0.05,PAD); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); spine(2); g={}
        leg('R',-1,(-0.13,Y0-0.02,0.068),(-0.25,-1,0.15),(-0.10,-0.93,-0.36))
        hip=PB['thighL'].head.copy(); a0=Vector((OPT.get('ha_x0',0.42),Y0-0.02,0)); a1=Vector((OPT.get('ha_x1',-0.10),Y0-OPT.get('ha_y1',0.16),0))
        a=a0.lerp(a1,e); a.y-=0.05*math.sin(math.pi*e); d2=(a.x-hip.x)**2+(a.y-hip.y)**2; a.z=max(0.10,hip.z-math.sqrt(max(0.0,0.76**2-d2)))      # straight leg sweeps across in front of the standing foot
        leg('L',1,a,(0.0,-1,0.15),(0.04,-0.93,-0.30))
        shL=PB['upperL'].head.copy(); g['L']=arm('L',1,Vector((pp.x+0.0,pp.y+0.10,shL.z-0.28)),(0.4,0.8,-0.6),Vector(OPT.get('ha_pd',(0,-1,0))),bar=(0,0,1))      # left hand on the tower upright
        _waist_hand('R',-1)
        return dict(g=g,a=PB['shinL'].tail.copy(),sd=(PB['shinL'].tail-PB['shinL'].head).normalized())
    def update(st_,p):
        a=st_['a']; sd=st_['sd']; setcyl(cuff,a-sd*0.07,a-sd*0.01); m=a-sd*0.04; m=m+(pp-m).normalized()*0.055; setcyl(c1,m,pp); L=(pp-m).length      # cable leaves the outer face of the cuff
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.6))
    return dict(F=-0.005,pose=pose,update=update,cam=((0.85,Y0-3.05,1.20),(0.15,Y0-0.05,0.75),40))

@ex
def cable_shoulder_press():
    # Cable_Shoulder_Press: standing between two low pulleys, handles at shoulder height, palms forward; press them together overhead,
    # lower back to the shoulders
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    st,pp=_low_towers(Y0,OPT.get('cp_xp',1.05))
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.17); spine(-1); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.32,sh.y-0.05,sh.z+0.06)); hi=Vector((sgn*0.10,sh.y-0.03,sh.z+0.56))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.15,-0.6),(0,-1,0.1))
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=((1.45,Y0-3.25,1.50),(0.0,Y0,1.10),40))

@ex
def kneeling_cable_crunch_twist():
    # Kneeling_Cable_Crunch_With_Alternating_Oblique_Twists: kneeling in front of a high pulley, rope ends by the ears; crunch down
    # turning the torso so the right elbow goes to the left knee, rise, then the left elbow to the right knee (one rep each side, 'cycle1')
    ty=Y0-0.95; H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty+0.13,H-0.11)); beam('arm',(0,ty,H),(0,ty+0.18,H),0.07,STEEL); pulley(tuple(PP))
    floor_mat(Y0+0.05)
    activate(('external oblique','rectus abdominis'),('internal oblique',))
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        t=p%1.0; kL=(1-math.cos(4*math.pi*t))/2 if t<0.5 else 0.0; kR=(1-math.cos(4*math.pi*(t-0.5)))/2 if t>=0.5 else 0.0; k=kL+kR
        reset(); move('pelvis',(0,Y0+0.0,OPT.get('ck_z',0.47))); rot('pelvis',R(OPT.get('ck_hip',14)),'X')
        spine(OPT.get('ck_t0',6)+OPT.get('kt_rng',50)*k,(0.0,0.34,0.34,0.32))
        tw=R(OPT.get('kt_tw',22))*(kL-kR)
        for b in ('spine2','spine3','chest'): rot(b,tw/3,(PB[b].tail-PB[b].head).normalized())      # kL: right shoulder turns down toward the left knee
        rot('neck',R(10+14*k),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0+0.36,OPT.get('kn_az',0.085)),(0,-1,-1.2),tuple(OPT.get('kn_fd',(0,0.97,-0.25)))); aim('toe'+s,tuple(OPT.get('kn_td',(0,1,0.0))))      # feet flatter behind: pointing down, the toes went 3.7-4.9 cm into the floor (FLOOR check)
        g={}; Th=tf('head').to_3x3(); hup=(Th@Vector((0,0,1))).normalized(); hfw=(Th@Vector((0,-1,0))).normalized(); hcen=PB['head'].head+hup*0.09
        Tc=tf('chest').to_3x3(); hx=(Th@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            w=hcen+hx*sgn*OPT.get('ck_x',0.165)+hfw*OPT.get('ck_f',0.03)
            g[s]=arm(s,sgn,w,Tc@Vector((sgn*0.6,0.2,-1.0)),-hx*sgn,sq=0.04)
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(PP-m).normalized()*OPT.get('ck_knot',0.55)      # knot further up: the rope tails clear the turned head
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(rp[s],g[s]+(g[s]-kn).normalized()*0.04,kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=0.0,pose=pose,update=update,cam=((2.25,Y0-1.65,1.35),(0.0,Y0-0.25,0.75),40))

@ex
def cable_wood_chop():
    # Standing_Cable_Wood_Chop: right side to a high pulley, handle in both hands above the right shoulder, arms long; pull it down
    # and across to the outside of the left knee turning the torso, feet planted; return along the same path
    activate(('external oblique','rectus abdominis'),('internal oblique','clavicular part of deltoid','latissimus dorsi','serratus anterior'))
    X0=-1.15; ty=Y0-0.10; H=2.25; st=Stack(ty,-0.005,H,x0=X0); PP=Vector((X0+0.24,ty,2.02)); beam('parm',(X0,ty,2.10),(X0+0.26,ty,2.10),0.06,STEEL); pulley(tuple(PP))
    hdl=cyl('dh',(0,0,0),(0,0,0.14),RB,PAD); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.22); tw=R(-OPT.get('wc_t0',30)+OPT.get('wc_rng',62)*e)
        for b in ('spine1','spine2','spine3','chest'): rot(b,tw/4,(PB[b].tail-PB[b].head).normalized())      # + turns the chest to the left
        rot('spine2',R(OPT.get('wc_fl',18)*e),'X'); rot('neck',-tw*0.3,'Z')
        H0=Vector((-0.28,Y0-0.32,1.62)); H1=Vector((0.22,Y0-0.38,0.95)); hc=H0.lerp(H1,e)+Vector((0,-0.10*math.sin(math.pi*e),0))      # both ends inside the reach of both arms
        ax=(H1-H0).normalized().cross(Vector((0,-1,0))).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,hc+ax*(-0.045 if s=='L' else 0.045),Vector((sgn*0.4,0.6,-0.9)),Vector(OPT.get('wc_pd'+s,(0,0.5,-1) if s=='R' else (-0.6,0.3,0.6))),sq=0.04,bar=ax)      # palm per hand: both forearms stay in range over the whole chop
        return dict(g=g,hc=hc,ax=ax)
    def update(st_,p):
        hc=st_['hc']; ax=st_['ax']; setcyl(hdl,hc-ax*0.10,hc+ax*0.10); setcyl(c1,hc,PP); L=(PP-hc).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.6))
    return dict(F=-0.005,pose=pose,update=update,cam=((0.65,Y0-3.25,1.45),(-0.15,Y0-0.10,1.15),40))
