# batch 80 (library of 965, exercises added 2026-12-24): band versions of the dumbbell lifts, body-weight calf raise, hip thrust and reverse lunge, knee push-up, captain's chair, straight-arm plank
def _tail_tuck(cu,C_):
    """roll the pelvis up by cu with the lower spine rounding, the chest and the shoulders stay where they were"""
    if 'sm0' not in C_: C_['sm0']=1
    upd(); s0=_shmid().copy(); rot('pelvis',-cu,'X')
    for b,k in (('spine1',0.55),('spine2',0.45)): rot(b,cu*k,'X')
    upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+s0-_shmid()); upd()
def _bare(base,cam=None):
    """a dumbbell exercise without the dumbbells"""
    n0={o.name for o in bpy.data.objects}; r=base()
    for o in [o for o in bpy.data.objects if o.name not in n0 and o.name.split('.')[0] in ('dumbbell','dbh','dbhead')]: bpy.data.objects.remove(o,do_unlink=True)
    r['update']=lambda st_,p:None
    if cam: r['cam']=cam
    return r
def _arms_front(sp=0.055,y=-0.30,z=-0.10):
    """arms bent in front of the chest for balance, palms facing each other"""
    Tc=tf('chest').to_3x3(); sm=_shmid()
    for sgn,s in _XS: arm(s,sgn,sm+Tc@Vector((sgn*sp,y,z)),tuple(Tc@Vector((sgn*1.0,0.1,-0.5))),tuple(Tc@Vector((-sgn,0,0))),curl=FLAT,grab=False); _orient(s,Tc@Vector((-sgn*0.32,-0.75,0.60)),Tc@Vector((-sgn,-0.2,0)))
def _arms_crossed(dy=-0.018,dz=-0.035):
    """each hand on the front of the opposite shoulder, the left forearm in front of the right one; a little lower and farther out than in the jump squat so that the lifted head has room"""
    Tc=tf('chest'); T3=Tc.to_3x3()
    for sgn,s in _XS:
        lf=s=='L'; w=Tc@Vector((-0.10,-0.229,1.335) if lf else (0.060,-0.210+dy,1.318+dz)); f_=(T3@Vector((-0.75,0.62,0.15) if lf else (0.72,0.14,0.45))).normalized(); pn=T3@Vector((-0.2,0.7,-0.65) if lf else (0.12,1.0,-0.10)); pn=(pn-f_*pn.dot(f_)).normalized()
        arm(s,sgn,w,T3@Vector((sgn*0.45,-0.95,-0.85)),pn,curl=(0.15,0.25,0.2),grab=False); _orient(s,f_,pn)
@ex
def banded_biceps_curl():
    # Banded_Biceps_Curl: standing on the band, palms forward, elbows at the sides; curl to the shoulders
    return _band(db_curl)
@ex
def banded_bent_over_row():
    # Banded_Bent_Over_Row: standing on the band, flat back leaning forward; elbows back and up toward the hips
    return _band(db_bent_row)
@ex
def banded_romanian_deadlift():
    # Banded_Romanian_Deadlift: standing on the band, hands slide down along the thighs as the hips go back
    r=_band(db_rdl,out=OPT.get('brd_o',0.085)); f0=r['pose']
    def pose(p):
        st_=f0(p); g={}
        for sgn,s in _XS:      # fists in front of the thighs, palms toward them
            sh=PB['upper'+s].head.copy(); x=sgn*OPT.get('brd_x',0.205); y=sh.y; h,k,a=PB['thigh'+s].head,PB['shin'+s].head,PB['foot'+s].head
            for _ in range(8):
                z=_hang_z(sh,x,y,0.580); q=h.lerp(k,(h.z-z)/(h.z-k.z)) if z>k.z else k.lerp(a,min(1.0,(k.z-z)/(k.z-a.z))); y=0.5*y+0.5*min(sh.y-0.02,q.y-OPT.get('brd_y',0.118))
            g[s]=arm(s,sgn,(x,y,_hang_z(sh,x,y,0.580)),(sgn*0.8,1.0,0.0),(0,1,0),sq=0.05)
        st_['g']=g; st_['ka']={s:KA[s].copy() for s in 'LR'}; return st_
    r['pose']=pose; return r
@ex
def bodyweight_calf_raise():
    # Bodyweight_Standing_Calf_Raise: flat floor, arms relaxed at the sides; up onto the balls of the feet, heels slowly back to the floor
    activate(('medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('fibularis longus','tibialis posterior','flexor hallucis longus'))
    def pose(p):
        e=smooth(p); reset(); a=R(21+36*e); lf=PB['footL'].bone.length; ball=Vector((0,Y0-0.14,0.020+OPT.get('bcr_u',0.015)*e)); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf)); move('pelvis',(0,ank.y+0.03,ank.z+0.745))
        for sgn,s in _XS:
            leg(s,sgn,(sgn*0.11,ank.y,ank.z),(sgn*0.2,-1,0.1),(sgn*0.08,-math.cos(a),-math.sin(a))); aim('toe'+s,(sgn*0.05,-1,0.02+0.12*e))
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.085,sh.y-0.03,sh.z-0.485),(sgn*0.3,1,0),(-sgn,0,0),curl=(0.22,0.30,0.20),grab=False); _orient(s,Vector((0,-0.12,-1)),Vector((-sgn,0.1,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('bcr_cam',((2.45,Y0-2.05,1.15),(0.0,Y0-0.02,0.84),35))))
@ex
def bodyweight_hip_thrust():
    # Bodyweight_Hip_Thrust: upper back on the edge of a bench, arms crossed on the chest; hips up until the trunk and the thighs are level
    n0={o.name for o in bpy.data.objects}; r=hip_thrust()
    for o in [o for o in bpy.data.objects if o.name not in n0 and o.name.split('.')[0] not in ('pad','frame','leg','foot')]: bpy.data.objects.remove(o,do_unlink=True)
    f0=r['pose']
    def pose(p): f0(p); _arms_crossed(); return {}
    r.update(pose=pose,update=lambda st_,p:None); return r
@ex
def bodyweight_reverse_lunge():
    # Bodyweight_Reverse_Lunge: a big step straight back, the rear knee just above the floor, arms bent in front of the chest
    r=_bare(db_rear_lunge); f0=r['pose']
    def pose(p): f0(p); _arms_front(); return {}
    r['pose']=pose; return r
@ex
def knee_push_up():
    # Knee_Push_Up: on the knees, one line from the knees to the head, ankles crossed off the floor; chest almost to the mat, press back up
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.0,1.75); activate(('pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus','serratus anterior','rectus abdominis')); KY=Y0+0.34; HY=[None]; KZ=[0.0]; hi=OPT.get('kp_hi',0.545); lo=OPT.get('kp_lo',0.215)
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X'); u=Vector((0,math.sin(beta),-math.cos(beta)))
        for sgn,s in _XS: aim('thigh'+s,u+Vector((sgn*0.03,0,0)))
        upd(); k=(PB['shinL'].head+PB['shinR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY-k.y,OPT.get('kp_kz',0.068)+KZ[0]-k.z)))
        for sgn,s in _XS: aim('shin'+s,(-sgn*0.20,0.80,0.44+(0.13 if s=='L' else 0.0))); aim('foot'+s,(-sgn*0.15,0.95,0.15)); aim('toe'+s,(0,0.95,0.05))
        return _shmid().z
    def pose(p):
        e=smooth(p)
        if HY[0] is None: _bisect(body,R(35),R(89),hi); HY[0]=_shmid().y-0.01
        KZ[0]=0.016*(1-e)**2; _bisect(body,R(35),R(89),lo+(hi-lo)*e)
        for sgn,s in _XS: arm(s,sgn,Vector((sgn*0.25,HY[0],0.074)),(sgn*0.55,1.0,0.35),(0,1,0),curl=FLAT,grab=False); flat_hand(s,(0,-1,-0.04))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('kp_cam',((2.45,Y0-1.85,1.05),(0.0,Y0-0.10,0.30),42))))
@ex
def captains_chair_knee_raise():
    # Captain_S_Chair_Knee_Raise: forearms on the pads, back on the pad; bent knees up toward the chest, the pelvis rolls up at the top
    OPT.setdefault('kh_curl',16); r=knee_hip_raise_on_parallel_bars(); f0=r['pose']
    def pose(p):
        st_=f0(p); e=smooth(p); a=R(3+108*e); b=R(8+104*smooth(min(1.0,1.25*e)))
        for sgn,s in _XS: aim('thigh'+s,(sgn*0.03,-math.sin(a),-math.cos(a))); aim('shin'+s,(sgn*0.0,-math.sin(a-b),-math.cos(a-b))); c=a-b; aim('foot'+s,Vector((0,-math.cos(c),math.sin(c)))*0.55+Vector((0,-math.sin(c),-math.cos(c)))*0.83)
        return st_
    r['pose']=pose; return r
@ex
def shoulder_width_pulldown():
    # Shoulder_Width_Lat_Pulldown: overhand grip at shoulder width, elbows down and slightly back, bar to the upper chest
    OPT.setdefault('lp_hx',0.215); OPT.setdefault('lp_px',0.55); return lat_pulldown()
@ex
def straight_arm_plank():
    # Straight_Arm_Plank: hands under the shoulders, feet hip-width on the toes, one line from head to heels; hold and breathe
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10); activate(('rectus abdominis','external oblique'),('serratus anterior','gluteus maximus','rectus femoris','vastus','clavicular part of&deltoid','acromial part of&deltoid','pectoralis major')); body=_pu_body(Y0+0.62); HY=[None]
    def pose(p):
        _bisect(body,R(45),R(89),OPT.get('sp_h',0.560)-0.004*p); upd()
        if HY[0] is None: HY[0]=_shmid().y
        for sgn,s in _XS: arm(s,sgn,Vector((sgn*0.19,HY[0],0.074)),(sgn*0.55,1.0,0.35),(0,1,0),curl=FLAT,grab=False); flat_hand(s,(0,-1,-0.04))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,Y0-1.85,1.05),(0.0,Y0+0.10,0.32),48),glowf=lambda q:0.55+0.25*q,breathf=lambda q:q)
