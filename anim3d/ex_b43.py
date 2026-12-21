# ======================= batch 44 (2026-12-21)
def _back_hand(s,sgn):
    """free hand resting on the lower back, back of the hand on the spine, elbow out to the side"""
    T=tf('spine1'); T3=T.to_3x3()
    w=T@Vector((sgn*OPT.get('bh_x',0.05),OPT.get('bh_y',0.06),OPT.get('bh_z',1.00)))
    arm(s,sgn,w,T3@Vector((sgn*1.0,0.5,-0.1)),T3@Vector((0,1,0)),curl=FLAT,grab=False); flat_hand(s,T3@Vector((-sgn*1.0,0.15,-0.1)))

def _windmill(mode):
    """kettlebell_windmill with the free arm behind the back (adv) or holding a second bell that hangs straight down (double)"""
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1)
    activate(('external oblique','internal oblique','gluteus medius'),('long head of biceps femoris','semitendinosus','acromial part of deltoid&right','triceps brachii&right','quadratus lumborum'),through=ERECT)
    kb={'R':kettlebell(0.075)}; kl=kettlebell(0.075) if mode=='double' else None
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(-OPT.get('wm_px',0.09)*e,Y0+0.02,ZH-0.03-0.06*e))      # hips pushed out to the right
        rot('pelvis',R(OPT.get('wm_hip',34)*e),'X'); rot('pelvis',R(OPT.get('wm_ptilt',16)*e),(0,1,0))      # hinge, pelvis tips toward the left
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(OPT.get('wm_side',56)*e/4),(0,1,0))      # trunk bends down to the left
        for b in ('spine3','chest'): rot(b,R(OPT.get('wm_open',-12)*e),(PB[b].tail-PB[b].head).normalized())      # chest opens toward the bell
        rot('neck',R(-24*e),(0,1,0)); rot('head',R(-14*e),'X')
        leg('L',1,(0.24,Y0-0.06,0.076),(0.6,-1,0.1),(0.55,-0.78,-0.32)); leg('R',-1,(-0.22,Y0+0.0,0.068),(-0.25,-1,0.1),(-0.08,-0.93,-0.36))
        g={}; sh=PB['upperR'].head.copy()
        g['R']=arm('R',-1,sh+Vector((0,0,OPT.get('wm_top',0.56))),(-1.0,0.3,0.0),(0.2,-1,0),sq=0.03)      # arm stays vertical, bell over the shoulder
        if mode=='double':
            shL=PB['upperL'].head.copy(); g['L']=arm('L',1,shL+Vector((0.0,-0.27,-0.53)).lerp(Vector((-OPT.get('dw_in',0.13),-OPT.get('dw_fy',0.10),-OPT.get('dw_L',0.58))),e),(0.6,0.5,-0.2),(-1,0,0),bar=(0,1,0),sq=0.03)      # left arm hangs straight down with the second bell
        else: _back_hand('L',1)
        return dict(g=g)
    up=_kb_upd(kb)
    def update(st_,p):
        up(st_,p)
        if kl:
            gl=st_['g']['L']; ka=KA['L'].copy(); ka.z=0; ka.normalize(); _place_axes(kl,gl-Vector((0,0,0.128)),ka,(0,0,1))      # the bell hangs under the handle
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wm_cam',((0.85,Y0-3.05,1.30),(0.05,Y0-0.05,1.00),38))))

@ex
def advanced_kettlebell_windmill():
    # Advanced_Kettlebell_Windmill: bell pressed overhead in one hand and locked out, the free arm behind the back, feet turned out 45 deg
    # away from the bell arm; push the hips toward the bell side and lower the trunk as far as possible, pause, come back up
    return _windmill('adv')

@ex
def double_kettlebell_windmill():
    # Double_Kettlebell_Windmill: one bell locked out overhead, the other held in the low hand; push the hips toward the overhead bell and
    # bend down toward the front foot, the low bell travelling straight down along the leg; return
    return _windmill('double')

def _pu_body(TY,spread=0.0):
    """straight body from the toes (toe tips at TY), feet spread apart by `spread` on each side; returns a function of the pitch"""
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(PB['thigh'+s].tail-PB['thigh'+s].head).normalized()+Vector((sgn*spread,0,0))); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('toe_z',0.046)-toe.z)))
        return _shmid().z
    return body

def _palm(s,sgn,x,y,hd,pole,lift=0.0,pd=(0,1,0)):
    _flat_palm(s,sgn,Vector((x,y,0.06+lift)),Vector((sgn*hd,-1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-0.012-OPT.get('pu_lift',0.022)-lift,(sgn*pole[0],pole[1],pole[2]),pd,bar=(1,0,0))

@ex
def single_arm_push_up():
    # Single-Arm_Push-Up: weight on the toes and one straight arm placed under the shoulder, feet wider apart than in a normal push-up,
    # the free hand behind the back; lower until the chest nearly touches the floor, push back up
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('sternocostal head of pectoralis major&right','clavicular head of pectoralis major&right','triceps brachii&right'),('clavicular part of deltoid&right','anconeus&right','serratus anterior&right','rectus abdominis','external oblique'))
    body=_pu_body(Y0+0.62,OPT.get('sa_spread',0.14)); C_={}; hi=OPT.get('sa_hi',0.53); lo=OPT.get('sa_lo',0.30)
    def pose(p):
        e=smooth(p)
        if 'HY' not in C_: _bisect(body,R(45),R(89),hi); C_['HY']=_shmid().y-0.01
        _bisect(body,R(45),R(89),lo+(hi-lo)*(1-e))
        _palm('R',-1,-OPT.get('sa_x',0.15),C_['HY'],0.02,(1.0,0.6,0.3))
        _back_hand('L',1)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sa_cam',((2.35,Y0-2.05,1.15),(0.0,Y0+0.10,0.30),46))))

@ex
def pushups_close_and_wide():
    # Pushups_Close_and_Wide_Hand_Positions: straight body on the toes; one rep with the hands closer than shoulder width, then step the hands
    # out (one at a time) and do one rep with the hands wider than the shoulders, step back in (cycle: close 0..0.5, wide 0.5..1)
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('pectoralis major',),('triceps brachii','clavicular part of&deltoid','serratus anterior','rectus abdominis'))
    body=_pu_body(Y0+0.62); C_={}
    P_=({'x':0.11,'pole':Vector((0.25,1.0,0.30)),'lo':0.27,'hi':0.535,'hd':-0.05},{'x':0.36,'pole':Vector((1.0,0.45,0.35)),'lo':0.20,'hi':0.512,'hd':0.12})
    def pose(p):
        t=p%1.0; half=0 if t<0.5 else 1; q=(t%0.5)/0.5; cur=P_[half]; prv=P_[1-half]
        if 'HY' not in C_: _bisect(body,R(45),R(89),0.535); C_['HY']=_shmid().y-0.01
        ms={}
        for i,s in enumerate('LR'):
            a=0.10*i; m=smooth(min(1.0,max(0.0,(q-a)/0.10))); ms[s]=m      # left hand steps first, then the right
        k=0.0 if q<0.2 else (1-math.cos(2*math.pi*(q-0.2)/0.8))/2
        hi=prv['hi']+(cur['hi']-prv['hi'])*min(ms['L'],ms['R'])
        _bisect(body,R(45),R(89),hi-(hi-cur['lo'])*k)
        for sgn,s in ((1,'L'),(-1,'R')):
            m=ms[s]; x=prv['x']+(cur['x']-prv['x'])*m; hd=prv['hd']+(cur['hd']-prv['hd'])*m; pole=prv['pole'].lerp(cur['pole'],m)
            _palm(s,sgn,sgn*x,C_['HY'],hd,tuple(pole),lift=0.035*math.sin(math.pi*m))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cw_cam',((2.35,Y0-2.05,1.15),(0.0,Y0+0.10,0.30),46))))

@ex
def isometric_wipers():
    # Isometric_Wipers: push-up position with the hands just outside shoulder width; shift the body weight as far as possible to one side,
    # that elbow bending as the body lowers, push back up through the middle and drop to the other side (cycle: left 0..0.5, right 0.5..1)
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('pectoralis major','triceps brachii'),('rectus abdominis','external oblique','clavicular part of&deltoid','serratus anterior'))
    body=_pu_body(Y0+0.62); C_={}; hi=OPT.get('iw_hi',0.525); lo=OPT.get('iw_lo',0.38)
    def pose(p):
        t=p%1.0; side=1 if t<0.5 else -1; q=(t%0.5)/0.5; k=(1-math.cos(2*math.pi*q))/2
        if 'HY' not in C_: _bisect(body,R(45),R(89),hi); C_['HY']=_shmid().y-0.01
        _bisect(body,R(45),R(89),hi-(hi-lo)*k); upd()
        toe=(PB['toeL'].tail+PB['toeR'].tail)/2; sm=_shmid(); d=sm-toe; d.z=0
        ya=math.atan2(side*OPT.get('iw_sh',0.16)*k,d.length)      # the body swings sideways about the toes
        PB['pelvis'].matrix=Matrix.Translation(toe)@Matrix.Rotation(ya,4,'Z')@Matrix.Translation(-toe)@PB['pelvis'].matrix; upd()
        sm=_shmid(); ax=(sm-toe).normalized(); ph=R(OPT.get('iw_roll',18))*k
        for sg in (1,-2):
            PB['pelvis'].matrix=Matrix.Translation(toe)@Matrix.Rotation(sg*ph,4,ax)@Matrix.Translation(-toe)@PB['pelvis'].matrix; upd()
            zl=PB['upperL'].head.z; zr=PB['upperR'].head.z
            if (side==1 and zl<=zr) or (side==-1 and zr<=zl) or k<1e-4: break      # the shoulder on the loaded side goes down
        dz=OPT.get('toe_z',0.046)-min(PB['toeL'].tail.z,PB['toeR'].tail.z)
        if dz>0: P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,0,dz)))      # the roll pushed the lower foot into the floor: lift the body back onto the toes
        for sgn,s in ((1,'L'),(-1,'R')): _palm(s,sgn,sgn*OPT.get('iw_x',0.30),C_['HY'],0.08,(1.0,0.45,0.35))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('iw_cam',((1.35,Y0-2.55,1.25),(0.0,Y0+0.10,0.30),44))))

@ex
def crunch_legs_on_ball():
    # Crunch_-_Legs_On_Exercise_Ball: lying on the back, the lower legs resting on an exercise ball with the knees bent 90 deg, hands lightly
    # at the sides of the head with the elbows in; roll the shoulders off the floor pressing the lower back down, lower back
    YH=Y0; PZ=0.142; floor_mat(YH+0.30,2.10)
    activate(('rectus abdominis',),('external oblique','internal oblique'))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0,segments=48,ring_count=24); bl=bpy.context.object; bl.name='fitball'; bl.data.materials.append(mat('fitball',(0.12,0.30,0.62),0.45)); bpy.ops.object.shade_smooth(); C_={}
    def pose(p):
        e=smooth(p); supine(PZ,YH)
        for b,k in (('spine2',9),('spine3',11),('chest',9)): rot(b,R(k*e),'X')
        rot('neck',R(6+12*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.07,hip.y-OPT.get('cb_ay',0.40),hip.z+OPT.get('cb_az',0.42)),(sgn*0.15,0.0,1.0),(-sgn*0.12,-0.75,0.65))      # thighs vertical, shins level on the ball, toes in
        if 'B' not in C_:
            an=(PB['shinL'].tail+PB['shinR'].tail)/2; kn=(PB['shinL'].head+PB['shinR'].head)/2; c=an.lerp(kn,OPT.get('cb_bk',-0.05))
            r=(c.z-OPT.get('cb_gap',0.055))/2; C_['B']=(Vector((0,c.y,r)),r)      # ball on the floor, calves resting on its top
        Th=tf('head'); Rh=Th.to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Th@Vector((sgn*OPT.get('cb_hx',0.135),OPT.get('cb_hy',-0.07),OPT.get('dk_hz',1.56)))
            arm(s,sgn,w,Rh@Vector((sgn*0.45,-1.0,-0.35)),Rh@Vector((-sgn,0.0,0.0)),curl=FLAT,grab=False)      # fingertips at the temples, elbows in
        return {}
    def update(st_,p):
        c,r=C_['B']; bl.location=c; bl.scale=(r,r,r)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cb_cam',((2.45,YH-1.20,1.25),(0.0,YH+0.0,0.35),42))))

@ex
def janda_sit_up():
    # Janda_Sit-Up: basic sit-up position, knees at 90 deg, feet flat, arms crossed over the chest; squeeze the glutes and hamstrings and
    # rise slowly (3-6 s) until the torso is up, lower back down under control
    OPT.setdefault('su_feet',0.40); base=sit_up(); bp=base['pose']
    activate(('rectus abdominis',),('external oblique','internal oblique','gluteus maximus','long head of biceps femoris','semitendinosus'))
    def pose(p):
        bp(p)
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=PB['shin'+s].tail.copy(); leg(s,sgn,(an_.x,an_.y,OPT.get('js_az',0.078)),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))      # feet flat: at 0.07 the soles were 8 mm in the floor
        Tc=tf('chest'); Rc=Tc.to_3x3()
        for sgn,s,dy in ((1,'L',0.0),(-1,'R',-OPT.get('js_dy',0.04))):      # hands on the opposite shoulders, the right forearm over the left
            w=Tc@Vector((-sgn*OPT.get('js_x',0.12),OPT.get('js_y',-0.245)+dy,OPT.get('js_z',1.12)))
            arm(s,sgn,w,Rc@Vector((sgn*0.6,-0.5,-1.0)),Rc@Vector((0,1,0)),curl=FLAT,grab=False,tw=R(OPT.get('js_tw',2))); flat_hand(s,Rc@Vector((-sgn*0.45,0,1.0)))      # fixed twist: the free one flipped 0 -> 172 on the right arm as the torso rose
        return dict(g={})
    base['pose']=pose; return base

@ex
def wrist_rotations_straight_bar():
    # Wrist_Rotations_with_Straight_Bar: standing, a bar held overhand with the hands shoulder width apart and the arms straight in front;
    # alternate the hands, one wrist extending while the other flexes, as if rolling up a newspaper, then roll the other way
    OPT.setdefault('pronfix',1)
    activate(('extensor carpi radialis','extensor carpi ulnaris','flexor carpi'),('brachioradialis','extensor digitorum right','extensor digitorum left','palmaris longus','clavicular part of&deltoid'))
    bb=barbell(0.12,0.62,1); C_={}
    def pose(p):
        t=p%1.0; reset(); spine(3); stand_legs(); g={}; lu,lf=_arm_len(); A=R(OPT.get('wq_amp',32))
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',math.pi)):
            w=A*math.sin(4*math.pi*t+ph)      # the hands roll in turn: one wrist extends while the other flexes
            sh=PB['upper'+s].head.copy(); fz=-0.03
            for it in range(4 if s in C_ else 1):
                f=Vector((0,-1,fz)).normalized(); E_=sh+f*lu
                _pin_arm(s,sgn,E_,f,lf,(0,0,-1),sq=0.0,bar=(1,0,0),curl=CURL_RING,bend=(0,0,-1))
                ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); rot('hand'+s,-(w if s in C_ else 0.0),ka*sgn); upd(); g[s]=grip(s)
                if s not in C_: C_[s]=g[s].z; break
                fz-=(g[s].z-C_[s])/0.62      # the arm pitches a little so the bar stays level: the bar rolls in the hands instead of see-sawing
            if it==0 and w!=0.0:
                f=Vector((0,-1,fz)).normalized(); E_=sh+f*lu
                _pin_arm(s,sgn,E_,f,lf,(0,0,-1),sq=0.0,bar=(1,0,0),curl=CURL_RING,bend=(0,0,-1))
                ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); rot('hand'+s,-w,ka*sgn); upd(); g[s]=grip(s)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('wq_cam',((1.75,Y0-1.75,1.55),(0.0,Y0-0.45,1.20),36))))

@ex
def gorilla_chin_crunch():
    # Gorilla_Chin_Crunch: hanging from a chin-up bar with an underhand grip slightly wider than the shoulders, knees bent 90 deg with the
    # calves level; pull up while crunching the knees to the chest until the nose reaches the bar, lower back to the start
    BZ=2.30; _pullbar(BZ)
    activate(('rectus abdominis','latissimus dorsi','biceps brachii'),('brachialis','iliacus','psoas','external oblique','teres major','rectus femoris'))
    def legs(e):
        for sgn,s in ((1,'L'),(-1,'R')):
            td=Vector((sgn*0.03,-0.04,-1)).lerp(Vector((sgn*0.07,-1.0,OPT.get('gc_tz',0.40))),e); aim('thigh'+s,td)      # thighs from vertical up to the chest
            sd=Vector((0,1,-0.06)).lerp(Vector((0,0.12,-1)),e).normalized(); aim('shin'+s,sd)      # calves level behind, then hanging under the knees
            an=Vector((0,sd.z,-sd.y)); aim('foot'+s,(an*0.7+sd*0.7).normalized())
    def pose(p):
        e=smooth(p); py=Y0+0.01+0.07*e
        def at(pz):
            reset(); move('pelvis',(0,py,pz)); rot('pelvis',R(-OPT.get('gc_pt',12)*e),'X'); rot('spine2',R(9*e),'X'); rot('spine3',R(6*e),'X'); rot('neck',R(-8*e),'X'); legs(e); return _shmid().z
        z_hang=BZ-0.585; z_top=BZ-OPT.get('gc_top',0.16)
        _bisect(at,0.6,2.0,z_hang+(z_top-z_hang)*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*e)),'Y')
            g[s]=arm(s,sgn,(sgn*OPT.get('gc_gx',0.24),Y0-0.02,BZ),(sgn*0.35,-1.0,-0.4),(0,1,0),bar=(1,0,0),via=(0,-1,0.2))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('gc_cam',((2.75,Y0-2.55,1.55),(0.0,Y0,1.45),36))))

@ex
def one_arm_floor_press():
    # One_Arm_Floor_Press: lying on the floor with the knees bent, a barbell held in the middle by one hand with a neutral grip (palm toward
    # the torso), the arm almost straight; lower the bar until the elbow touches the floor, press it back up; the free hand by the side
    OPT.setdefault('pronfix',1)
    YH=Y0; PZ=0.142; floor_mat(YH+0.20); bb=barbell(OPT.get('of_r',0.12),OPT.get('of_half',0.52),1)
    activate(('sternocostal head of pectoralis major&right','triceps brachii&right'),('clavicular part of deltoid&right','anconeus&right','clavicular head of pectoralis major&right'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(6),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,PB['thigh'+s].head.y-0.42,0.078),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        sm=_shmid(); shL=PB['upperL'].head.copy()
        arm('L',1,Vector((shL.x+0.14,shL.y-0.42,0.05)),(1.0,0.3,0.6),(0,0,-1),curl=FLAT,grab=False); flat_hand('L',(0.15,-1,0))      # free hand on the floor by the side
        top=Vector((-OPT.get('of_tx',0.17),sm.y-0.04,sm.z+OPT.get('of_top',0.50))); lo=Vector((-OPT.get('of_lx',0.24),sm.y-OPT.get('of_ly',0.02),OPT.get('of_lo',0.38)))
        g['R']=arm('R',-1,top.lerp(lo,e),(-0.6,-0.2,-1.0),(1,0,0),bar=(0,1,0),sq=0.03)      # starts with the arm almost straight, elbow down to the floor
        return dict(g=g)
    def update(st_,p): place(bb,st_['g']['R'],KA['R'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('of_cam',((2.55,YH-1.25,1.45),(0.0,YH+0.0,0.35),44))))
