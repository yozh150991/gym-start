# ======================= batch 43 (2026-12-21)
def _kb_floor(mode):
    """lying on the floor, the right hand presses a kettlebell from the floor (upper arm down) to locked out over the chest, the left arm
    out on the floor; std = knees bent; legover = right leg straight over the left; ext = right knee bent across the midline and the
    bell pressed in toward the midline"""
    OPT.setdefault('pronfix',1)
    YH=Y0; PZ=0.142; floor_mat(YH+0.20); kb={'R':kettlebell(0.075)}
    activate(('sternocostal head of pectoralis major&right','clavicular head of pectoralis major&right','triceps brachii&right'),('clavicular part of deltoid&right','anconeus&right','serratus anterior&right'))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(6),'X'); g={}
        hipL=PB['thighL'].head.copy(); hipR=PB['thighR'].head.copy()
        if mode=='legover':
            leg('L',1,(0.12,hipL.y-0.80,0.075),(0.1,-0.2,1.0),(0.05,-0.30,0.95)); aL=PB['shinL'].tail.copy()
            leg('R',-1,(0.10,hipR.y-0.78,aL.z+0.085),(-0.1,-0.2,1.0),(0.0,-0.35,0.94))      # right leg straight, its heel resting over the left shin
        elif mode=='ext':
            leg('L',1,(0.14,hipL.y-0.42,0.078),(0.2,-0.4,1.0),(0.05,-0.93,-0.36))
            leg('R',-1,(0.10,hipR.y-0.40,0.078),(0.55,-0.4,1.0),(0.10,-0.93,-0.36))      # right knee bent and dropped across the midline
        else:
            for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,PB['thigh'+s].head.y-0.42,0.078),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        sm=_shmid(); shL=PB['upperL'].head.copy()
        arm('L',1,Vector((shL.x+0.50,shL.y-0.06,0.05)),(0.2,0.3,1.0),(0,0,-1),curl=FLAT,grab=False); flat_hand('L',(1,-0.1,0))      # free arm out to the side on the floor
        top=Vector((-0.17 if mode!='ext' else -0.04,sm.y-0.06,sm.z+OPT.get('kf2_top',0.50))); lo=Vector((-OPT.get('kf2_lx',0.27),sm.y-0.14,OPT.get('kf2_lo',0.37)))
        pd=Vector((1,0,0)).lerp(Vector((0,-0.3,1)),e)      # palm in at the bottom, turned toward the feet at the top
        g['R']=arm('R',-1,lo.lerp(top,e),(-0.55,-0.6,-1.0),tuple(pd),sq=0.03)
        return dict(g=g)
    cam=((2.35,YH-1.45,1.25),(0.0,YH+0.10,0.30),42) if mode!='legover' else ((2.45,YH-1.85,1.35),(0.0,YH-0.05,0.30),42)
    return dict(F=0.0,pose=pose,update=_kb_upd(kb),cam=tuple(OPT.get('kf2_cam',cam)))

@ex
def one_arm_kb_floor_press():
    # One-Arm_Kettlebell_Floor_Press: lying on the floor, upper arm on the floor, the bell held palm in; press it straight up toward the
    # ceiling turning the wrist, lower back to the start
    return _kb_floor('std')

@ex
def leg_over_floor_press():
    # Leg-Over_Floor_Press: lying on the floor with the bell on the chest held by the handle, the working-side leg extended over the other
    # leg, the free arm out to the side; press to lockout, lower until the elbow touches the floor with the bell above the elbow
    return _kb_floor('legover')

@ex
def extended_range_kb_floor_press():
    # Extended_Range_One-Arm_Kettlebell_Floor_Press: lying on the floor, the same-side knee bent and crossed over the midline; press the bell
    # by extending the elbow and bringing the arm in over the body, return
    return _kb_floor('ext')

def _kb_one_press(mode):
    """standing, one bell in the right hand pressed overhead: side = from the rack, up and out with a lean away; para = elbow out to the
    side, palm forward, pressed up and out"""
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid&right','acromial part of deltoid&right'),('triceps brachii&right','descending part of trapezius right','serratus anterior&right','external oblique'))
    kb={'R':kettlebell(0.075)}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.17)
        if mode=='side':
            for b in ('spine2','spine3'): rot(b,R(-OPT.get('ks_lean',5)*e),(0,1,0))      # trunk leans a little away from the pressing arm
            rot('neck',R(10*e),(0,1,0)); rot('head',R(-8*e),'X')
        else: rot('neck',R(4*e),(0,1,0))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}; sh=PB['upperR'].head.copy()
        if mode=='side':
            lo=_kb_rack(-1,'R',sh,T3); pd0=T3@Vector((1,0,0))
        else:
            lo=sh+Vector((-OPT.get('kp_lx',0.24),-0.06,0.06)); pd0=Vector((0,-1,0.1))      # bell beside the shoulder, elbow out, palm forward
        top=sh+Vector((-OPT.get('ks_out',0.13 if mode=='side' else 0.11),0.02,OPT.get('ks_top',0.565)))
        pd=Vector(pd0).lerp(Vector((OPT.get('kb_pin',0.2),-1,0)),e)
        pole=(T3@Vector((-0.25,-0.3,-1.0)) if mode=='side' else Vector((-1.0,0.15,-0.6))).lerp(Vector((-1.0,0.2,0.0)),e)
        g['R']=arm('R',-1,lo.lerp(top,e),pole,pd,sq=0.03)
        _waist_hand('L',1)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kb),cam=tuple(OPT.get('ks_cam',((1.85,Y0-2.65,1.55),(-0.05,Y0+0.0,1.15),36))))

@ex
def one_arm_kb_press_to_side():
    # One-Arm_Kettlebell_Military_Press_To_The_Side: bell cleaned to the shoulder, palm in; looking at the bell press it up and out to
    # lockout overhead, lower back to the rack
    return _kb_one_press('side')

@ex
def one_arm_kb_para_press():
    # One-Arm_Kettlebell_Para_Press: bell at the shoulder with the elbow out to the side and the palm forward; press it up and out to
    # lockout, lower back
    return _kb_one_press('para')

@ex
def one_arm_overhead_kb_squat():
    # One-Arm_Overhead_Kettlebell_Squats: bell pressed overhead and locked out in the right hand, looking ahead; squat down with the chest
    # up and the bell kept straight above the shoulder, drive back up
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','soleus','acromial part of deltoid&right','triceps brachii&right','external oblique'),through=ERECT)
    kb={'R':kettlebell(0.075)}
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('oq_dz',0.32)*e; py=Y0+0.02+0.10*e
        rot('pelvis',R(3+18*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-10*e),'X'); rot('neck',R(-8*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.19,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,22),(sgn*0.35,-0.87,-0.36))
        g={}; sh=PB['upperR'].head.copy()
        g['R']=arm('R',-1,Vector((sh.x-0.05,Y0-0.01,sh.z+OPT.get('oq_top',0.56))),(-1.0,0.2,0.0),(0.2,-1,0),sq=0.03)      # arm locked with the bell straight above the middle of the feet
        shL=PB['upperL'].head.copy(); arm('L',1,shL+Vector((0.48,-0.20,-0.05)),(0.3,0.5,-1.0),(0,0,-1),curl=FLAT,grab=False); flat_hand('L',(1,-0.3,0))      # free arm out for balance
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kb),cam=tuple(OPT.get('oq_cam',((2.40,Y0-2.40,1.50),(0.0,Y0+0.05,1.05),38))))

@ex
def kettlebell_pistol_squat():
    # Kettlebell_Pistol_Squat: holding a bell by the horns in front of the chest, one leg held straight off the floor; squat down on the other
    # leg sitting back with the hips, hold the bottom, drive back up through the heel keeping the head and chest up
    activate(('rectus femoris&left','vastus&left','gluteus maximus&left'),('adductor magnus&left','soleus&left','iliacus&right','psoas&right','rectus femoris right'),through=ERECT)
    kb=kettlebell(0.075)
    def pose(p):
        e=smooth(p); reset(); pz=0.80-OPT.get('ps_dz',0.38)*e; py=Y0+0.02+0.16*e
        rot('pelvis',R(4+OPT.get('ps_lean',34)*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-8*e),'X'); rot('neck',R(-14*e),'X')
        an_=(0.08,Y0-0.04,0.068); leg('L',1,an_,knee_over_toes('L',1,an_,12),(0.20,-0.93,-0.36))
        hip=PB['thighR'].head.copy(); a=R(OPT.get('ps_l0',28)+OPT.get('ps_l1',56)*e)      # free leg raised straight in front, higher as the hips drop
        d=Vector((-0.04,-math.sin(a),-math.cos(a))); leg('R',-1,hip+d*0.80,(-0.1,-0.3,1.0),(-0.05,-math.cos(a)*0.5-math.sin(a)*0.9,math.sin(a)*0.5-math.cos(a)*0.9))
        Tc=tf('chest'); R3=Tc.to_3x3(); fw=(R3@Vector((0,-1,0))).normalized(); up=(R3@Vector((0,0,1))).normalized(); xs=(R3@Vector((1,0,0))).normalized()
        B=Tc@Vector((0,-OPT.get('ps_cy',0.30),1.16)); Z=Vector((0,0,1)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,B+Z*0.105+xs*sgn*0.06,(sgn*0.6,0.3,-1.0),-xs*sgn,bar=(0,0,1),sq=0.03)      # fists on the horns, palms in
        return dict(B=B,xs=xs,g=g)
    def update(st_,p): _place_axes(kb,st_['B'],st_['xs'],(0,0,1))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ps_cam',((2.55,Y0-1.85,1.35),(0.0,Y0+0.0,0.75),38))))

@ex
def kettlebell_windmill():
    # Kettlebell_Windmill: bell locked out overhead in the right hand, feet wider than the hips with the toes turned out to the left; keeping
    # the arm vertical and the eyes on the bell, push the hips right and hinge down to the left, the left hand sliding down the left leg; return
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1)
    activate(('external oblique','internal oblique','gluteus medius'),('long head of biceps femoris','semitendinosus','acromial part of deltoid&right','triceps brachii&right','quadratus lumborum'),through=ERECT)
    kb={'R':kettlebell(0.075)}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(-OPT.get('wm_px',0.09)*e,Y0+0.02,ZH-0.03-0.06*e))      # hips pushed out to the right
        rot('pelvis',R(OPT.get('wm_hip',34)*e),'X'); rot('pelvis',R(OPT.get('wm_ptilt',16)*e),(0,1,0))      # hinge, pelvis tips toward the left
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(OPT.get('wm_side',56)*e/4),(0,1,0))      # trunk bends down to the left
        for b in ('spine3','chest'): rot(b,R(OPT.get('wm_open',-12)*e),(PB[b].tail-PB[b].head).normalized())      # chest opens toward the bell
        rot('neck',R(-24*e),(0,1,0)); rot('head',R(-14*e),'X')
        leg('L',1,(0.24,Y0-0.06,0.076),(0.6,-1,0.1),(0.55,-0.78,-0.32)); leg('R',-1,(-0.22,Y0+0.0,0.068),(-0.25,-1,0.1),(-0.08,-0.93,-0.36))
        g={}; sh=PB['upperR'].head.copy()
        g['R']=arm('R',-1,sh+Vector((0,0,OPT.get('wm_top',0.56))),(-1.0,0.3,0.0),(0.2,-1,0),sq=0.03)      # arm stays vertical, bell over the shoulder
        thL=PB['thighL']; kn=PB['shinL'].head.copy(); hp=thL.head.lerp(kn,0.70).lerp(kn.lerp(PB['shinL'].tail,0.30),e)
        arm('L',1,hp+Vector((0.04,-0.15+0.015*e,0.0)),(0.6,0.4,-0.2),(0,1,0),curl=FLAT,grab=False); flat_hand('L',(0.05,-0.15,-1))      # left hand slides down the front of the left leg
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kb),cam=tuple(OPT.get('wm_cam',((0.85,Y0-3.05,1.30),(0.05,Y0-0.05,1.00),38))))

@ex
def kettlebell_pirate_ships():
    # Kettlebell_Pirate_Ships: wide stance, one bell in both hands hanging at the waist on straight arms; turn to one side swinging the bell
    # to head height, pause, let it drop as you turn to the other side and raise it there (cycle: left 0..0.5, right 0.5..1)
    OPT.setdefault('pronfix',1)
    activate(('external oblique','internal oblique','clavicular part of&deltoid','acromial part of&deltoid'),('rectus abdominis','gluteus medius','descending part of&trapezius'))
    kb=kettlebell(0.08)
    def pose(p):
        t=p%1.0; side=1 if t<0.5 else -1; q=(t%0.5)/0.5; k=(1-math.cos(2*math.pi*q))/2      # up and back down within each half
        reset(); stand_legs(wx=0.26,foot_out=0.18); tw=R(OPT.get('pi_tw',44))*k*side
        for b in ('spine1','spine2','spine3','chest'): rot(b,tw/4,(PB[b].tail-PB[b].head).normalized())
        sm=_shmid(); Tc=tf('chest'); R3=Tc.to_3x3(); fw=(R3@Vector((0,-1,0))); fw.z=0; fw.normalize(); xs=Vector((-fw.y,fw.x,0))
        el=R(-70+OPT.get('pi_el',82)*k); hz=R(OPT.get('pi_hz',22))*k*side
        d=(fw*math.cos(hz)+xs*math.sin(hz))*math.cos(el)+Vector((0,0,1))*math.sin(el); H=sm+d.normalized()*OPT.get('pi_L',0.49)
        ax=Vector((0,0,1)).cross(d).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,H+ax*sgn*0.045,(sgn*0.5,0.4,-0.6),tuple(-(d.cross(ax)).normalized()),bar=tuple(ax),sq=0.03)      # both fists side by side on the handle
        return dict(H=H,ax=ax,d=d.normalized())
    def update(st_,p):
        H,ax,d=st_['H'],st_['ax'],st_['d']; up=d.cross(ax).normalized()
        if up.z>0: up=-up
        _place_axes(kb,H-Vector((0,0,0.128)),ax,(0,0,1))      # the bell hangs under the handle
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pi_cam',((1.35,Y0-3.05,1.45),(0.0,Y0-0.10,1.10),38))))

@ex
def plate_twist():
    # Plate_Twist: sitting on the floor leaning back, a plate held by its sides in front of the abdomen on slightly bent arms, legs crossed
    # at the ankles and lifted off the floor with the knees a little bent; twist the torso to one side, then the other
    YH=Y0+0.05; floor_mat(YH)
    activate(('external oblique','internal oblique'),('rectus abdominis','iliacus','psoas','rectus femoris'))
    PR=OPT.get('pt_r',0.14); pl=cyl('ptpl',(0,0,0),(0,0,0.03),PR,IRON); hb=cyl('pthb',(0,0,0),(0,0,0.034),0.04,BOLT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-52),'X'); move('pelvis',(0,YH+0.10,0.135)); tw=R(OPT.get('pt_ang',36))*(2*e-1)
        for b in ('spine1','spine2','spine3','chest'): rot(b,tw/4,(PB[b].tail-PB[b].head).normalized())
        rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,Vector((-sgn*0.03,hip.y-0.66,OPT.get('pt_az',0.20)+(0.0 if s=='L' else 0.06))),(sgn*0.15,-0.3,1.0),(sgn*0.05,-0.80,0.55))      # ankles crossed, right over left, feet off the floor
        Tc=tf('chest'); R3=Tc.to_3x3(); xs=(R3@Vector((1,0,0))).normalized(); fw=(R3@Vector((0,-1,0))).normalized(); td=(PB['chest'].head-PB['spine1'].head).normalized()
        c=PB['spine2'].head+fw*OPT.get('pt_fw',0.33)-td*0.02; up=fw.cross(xs).normalized()
        if up.z<0: up=-up
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+xs*sgn*(PR+0.004),R3@Vector((sgn*0.8,0.3,-0.6)),-xs*sgn,bar=tuple(up),sq=0.03)      # fists on the rim at the sides, palms in
        return dict(c=c,fw=fw,g=g)
    def update(st_,p):
        c,fw=st_['c'],st_['fw']; setcyl(pl,c-fw*0.015,c+fw*0.015); setcyl(hb,c-fw*0.017,c+fw*0.017)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('pt_cam',((2.45,Y0-1.35,1.25),(0.0,Y0+0.0,0.40),40))))
