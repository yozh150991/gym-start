# ex_b32.py — batch 32 (app партія 33; exec'd by ex_an.py after ex_b31.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _free_hang(s,sgn,dz=0.60):
    """arm hanging relaxed at the side, open hand, fingers down"""
    sh=PB['upper'+s].head.copy(); arm(s,sgn,sh+Vector((sgn*0.08,0.01,-dz)),(sgn*0.3,1,0),(-sgn,0,0),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,0.0,-1))

@ex
def calf_machine_shrug():
    # Calf-Machine_Shoulder_Shrug: standing in a standing calf machine with the shoulder pads on top of the shoulders, torso upright,
    # arms hanging; shrug the shoulders up toward the ears, lower back
    activate(('descending part of trapezius',),('levator scapulae','transverse part of&trapezius'))
    pads={s:box('cmpad'+s,(0,0,0),(0.10,0.18,0.06),PAD) for s in 'LR'}; yk=beam('cmyk',(0,0,0),(0,0,1),0.05,STEEL); arms_={s:beam('cmarm'+s,(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}
    sled=box('cmsled',(0,0,0),(0.40,0.06,0.30),STEEL); YB=Y0+0.42; st=Stack(YB+0.30,0.0,2.10)
    for sx in (1,-1): box('cmrail',(sx*0.24,YB,1.05),(0.05,0.05,2.10),STEEL); box('cmbase',(sx*0.24,YB-0.25,0.03),(0.10,0.60,0.06),STEEL)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); rot('neck',R(-2),'X'); top={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*OPT.get('cs_sh',24)*e),'Y')      # shoulders up toward the ears
        upd()
        for sgn,s in ((1,'L'),(-1,'R')): _free_hang(s,sgn); top[s]=PB['upper'+s].head.copy()+Vector((sgn*OPT.get('cs_px',0.015),0.02,OPT.get('cs_pz',0.05)))
        return dict(top=top)
    def update(st_,p):
        t=st_['top']; zb=(t['L'].z+t['R'].z)/2+0.06
        for s in 'LR': pads[s].location=t[s]
        a=Vector((0.17,YB-0.03,zb)); b=Vector((-0.17,YB-0.03,zb)); setbeam(yk,a,b); sled.location=(0,YB,zb-0.05)
        for sgn,s in ((1,'L'),(-1,'R')): setbeam(arms_[s],t[s]+Vector((0,0.08,0.02)),Vector((sgn*0.17,YB-0.03,zb)))      # pad arms run back to the sled, clear of the neck
        st.set(0.6*smooth(p)*0.10)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cs_cam',((2.35,Y0-2.25,1.55),(0.0,Y0+0.05,1.20),40))))

@ex
def leverage_shrug():
    # Leverage_Shrug: standing between the handles of a lever shrug machine, arms straight, neutral grip on the handles beside the hips,
    # chest up; shrug the shoulders straight up toward the ears, lower back
    OPT.setdefault('pronfix',1)
    activate(('descending part of trapezius',),('levator scapulae','transverse part of&trapezius','flexor carpi'))
    hd={s:cyl('lshd'+s,(0,0,0),(0,0,0.14),RB,KNURL) for s in 'LR'}; lv={s:beam('lslv'+s,(0,0,0),(0,0,1),0.05,STEEL) for s in 'LR'}
    PVY=Y0+0.95; PVZ=0.30
    for sx in (1,-1): box('lspost',(sx*0.36,PVY,PVZ/2),(0.07,0.07,PVZ),STEEL); cyl('lspeg',(sx*0.36,PVY,PVZ),(sx*0.50,PVY,PVZ),0.03,STEEL); cyl('lsplate',(sx*0.44,PVY,PVZ),(sx*0.47,PVY,PVZ),0.20,PLATE if 'PLATE' in globals() else STEEL)
    box('lsbase',(0,PVY-0.20,0.025),(0.90,0.55,0.05),GREY if 'GREY' in globals() else STEEL)
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.15); rot('neck',R(-2),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*OPT.get('ls_sh',24)*e),'Y'); sh=PB['upper'+s].head.copy()
            g[s]=arm(s,sgn,sh+Vector((sgn*0.11,0.0,-OPT.get('ls_dz',0.585))),(sgn*0.3,1,0),(-sgn,0,0),sq=0.05)      # palms in on the handles
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.y<0 else -ka; setcyl(hd[s],gp-ka*0.07,gp+ka*0.07)
            setbeam(lv[s],gp-ka*0.07+Vector((sgn*0.06,0,0)),Vector((sgn*0.36,PVY,PVZ)))      # lever from behind the handle back to the pivot
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ls_cam',((2.35,Y0-2.35,1.45),(0.0,Y0+0.20,1.05),40))))

@ex
def pull_through():
    # Pull_Through: standing with the back to a low pulley, feet wide astride the cable, rope held in both hands in front of the hips;
    # hinge at the hips reaching the rope back between the legs, knees soft, arms straight; drive the hips forward to stand tall
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus'),('short head of biceps femoris','adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    st,pp=_low_stack(Y0+OPT.get('pt_ty',0.95),-1); rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); pz=0.83-0.07*e; py=Y0+OPT.get('pt_py',0.22)*e
        rot('pelvis',R(2+OPT.get('pt_hip',70)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-3*e),'X'); rot('neck',R(-30*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('pt_fx',0.33),Y0-0.03,0.068),(sgn*0.6,-1,0.05),(sgn*0.25,-0.90,-0.36))      # wide stance, knees out
        sm=_shmid(); b=R(OPT.get('pt_b0',-21)+OPT.get('pt_b1',30)*e); g={}      # arms hang from the shoulders: a little forward standing, back between the legs at the bottom
        c=Vector((0,sm.y,sm.z))+Vector((0,math.sin(b),-math.cos(b)))*OPT.get('pt_reach',0.575)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.035,0,0)),(sgn*0.6,1.0,0.1),(-sgn,0,0),sq=0.05)      # rope ends, palms facing
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(pp-m).normalized()*OPT.get('pt_knot',0.13)
        for s in 'LR': setcyl(rp[s],g[s],kn)
        setcyl(c1,kn,pp); st.set(0.22*(1.0-smooth(p)))      # the rope goes out as the hips extend: the stack is up at the top
    return dict(F=-0.005,pose=pose,update=update,cam=tuple(OPT.get('pt_cam',((2.65,Y0-1.35,1.25),(0.0,Y0+0.25,0.70),40))))

def _pull_body(BZ,py0,dpy,top,lean,neck,hang=0.585):
    """hanging from a bar at BZ: shoulders rise from a dead hang (BZ-hang) to BZ-top; the body can move dpy in y and lean"""
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.18,-1)); aim('shin'+s,(0,0.35,-1)); aim('foot'+s,(0,-0.45,-0.9))
    def place_(e):
        py=py0+dpy*e
        def at(pz):
            reset(); move('pelvis',(0,py,pz)); rot('pelvis',R(lean*e),'X'); rot('spine3',R(-5*e),'X'); rot('neck',R(neck*e),'X'); legs(); return _shmid().z
        z_hang=BZ-hang; _bisect(at,0.6,2.0,z_hang+(BZ-top-z_hang)*e)
    return place_

@ex
def wide_grip_rear_pullup():
    # Wide-Grip_Rear_Pull-Up: hanging from a bar with a wide overhand grip, torso and head inclined forward so the bar lines up with the
    # back of the head; pull up until the bar is by the nape, shoulders and forearms moving down and back, lower down
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',60)      # free twist (reads -32 at the top, but the knuckles stay along the bar); a fixed tw 14 + hinge turned the hands 65 deg across the bar (user: palms inside the bar)
    BZ=2.30; _pullbar(BZ)
    activate(*LAT_ACT)
    place_=_pull_body(BZ,Y0+0.01,-OPT.get('rp_dy',0.15),OPT.get('rp_top',0.16),OPT.get('rp_lean',8),OPT.get('rp_neck',24),OPT.get('rp_hang',0.52))      # the body passes in front of the bar
    def pose(p):
        e=smooth(p); place_(e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-14*e)),'Y')
            g[s]=arm(s,sgn,(sgn*OPT.get('rp_gx',0.44),Y0-0.02,BZ),(sgn*1.0,0.5,-0.4),(0,-1,0),bar=(1,0,0),tw=R(OPT['rp_tw']) if OPT.get('rp_tw') is not None else None)
            if OPT.get('hfdbg'): print('HF',s,'palm',tuple(round(x,2) for x in hand_frame(s)[2]),'ka',tuple(round(x,2) for x in hand_frame(s)[0]),'hand',tuple(round(x,2) for x in hand_frame(s)[1]))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('rp_cam',((2.45,Y0+2.65,1.65),(0.0,Y0,1.50),38))))

@ex
def v_bar_pullup():
    # V-Bar_Pullup: a V-handle hooked over the middle of a pull-up bar, hanging from its two handles with the palms facing, chest out
    # and leaning back a little; pull up until the chest nears the handle, lower down
    BZ=2.30; _pullbar(BZ); HZ=BZ-OPT.get('vb_hd',0.13); HX=0.06; YB=Y0-0.02
    for sx in (1,-1): beam('vbarm',(0,YB,BZ),(sx*HX,YB,HZ+0.01),0.03,STEEL); cyl('vbh',(sx*HX,YB-0.065,HZ),(sx*HX,YB+0.065,HZ),RB,KNURL)
    cyl('vbhook',(0,YB,BZ-0.015),(0,YB,BZ+0.03),0.022,STEEL)
    activate(('latissimus dorsi','teres major','brachialis','biceps brachii'),('rhomboid','ascending part of&trapezius','brachioradialis','scapular spinal part of deltoid','infraspinatus'))
    place_=_pull_body(HZ,Y0+0.03,OPT.get('vb_dy',0.07),OPT.get('vb_top',0.18),OPT.get('vb_lean',-10),OPT.get('vb_neck',-10))      # lean back: chest toward the handle
    def pose(p):
        e=smooth(p); place_(e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*e)),'Y')
            g[s]=arm(s,sgn,(sgn*HX,YB,HZ),(sgn*0.35,-1.0,-0.4),(-sgn,0,0),bar=(0,1,0),via=(0,-1,0.2))      # palms facing, elbows forward
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('vb_cam',((2.75,Y0-2.55,1.55),(0.0,Y0,1.45),36))))

@ex
def lying_cg_bb_tri_ext_behind_head():
    # Lying_Close-Grip_Barbell_Triceps_Extension_Behind_The_Head: lying on a flat bench with the head near its end, barbell overhead
    # on straight arms parallel to the floor, overhand shoulder-width grip; bend the elbows to lower the bar toward the floor behind the
    # head until the forearms meet the biceps, extend back to straight arms
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('lb_tw',180)      # user: the arms turned while lowering (free twist 145 -> 58): fixed forearm, the humerus rolls; 180 keeps the knuckles along the bar (140 left it 48 deg across = bar through the palms; kadbg)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','latissimus dorsi'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+OPT.get('lb_by',0.18),BT,L=1.0); bb=barbell(0.12,0.62,1)      # bench ends under the shoulders' far side: the bar drops past it
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        u=Vector((0,1.0,OPT.get('lb_uz',0.22))).normalized(); bk=Vector((0,0,-1)); bk=(bk-bk.dot(u)*u).normalized()      # upper arms beyond the head, a little above level
        th=R(OPT.get('lb_t0',22)+OPT.get('lb_rng',104)*e)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=_overhead_ext(s,sgn,u,bk,th,OPT.get('lb_in',0.02),tw=R(OPT['lb_tw']) if OPT.get('lb_tw') is not None else None)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('lb_cam',((2.45,YH-0.35,1.25),(0.0,YH+0.60,0.60),40))))

@ex
def straight_bar_bench_mid_rows():
    # Straight_Bar_Bench_Mid_Rows: standing on a flat bench behind a loaded bar, hinged at the hips with the chest up and a neutral spine,
    # medium overhand grip; row the bar to the mid torso squeezing the shoulder blades, lower it all the way below the bench top
    OPT.setdefault('pronfix',1)
    BT=OPT.get('bm_bt',0.40); YH=Y0+0.12; PZ=0.77+BT
    flat_bench(Y0+OPT.get('bm_by',0.42),BT,L=0.90,W=0.40)
    activate(('latissimus dorsi','teres major','rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','infraspinatus','teres minor','longissimus','iliocostalis'))
    bb=barbell(0.17,1.0,1)      # smaller plates: the bar hangs just in front of the bench end
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('bm_hip',50)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-22),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,BT+0.068),(sgn*0.15,-1,0.1),(sgn*0.12,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.245,1.06)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*0.25,sh.y-0.04,sh.z-OPT.get('bm_low',0.545))); high=Vector((sgn*0.25,belly.y,belly.z))
            g[s]=arm(s,sgn,low.lerp(high,e),(sgn*0.45,1.0,0.3),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('bm_cam',((2.55,Y0-1.55,1.65),(0.0,Y0+0.05,0.95),42))))

@ex
def standing_low_pulley_one_arm_tri_ext():
    # Standing_Low-Pulley_One-Arm_Triceps_Extension: back to a low pulley, single handle in the left hand overhead, palm forward, upper
    # arm vertical by the head, the right hand steadying the left upper arm; lower the handle behind the head, extend back up
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); OPT.setdefault('lp_tw',150)      # user: the arm turned in the joint and jerked: the free twist sat on the 172 pronation clamp and the IK flipped (9.5 cm miss) -> fixed forearm
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    st,pp=_low_stack(Y0+OPT.get('lp_ty',0.78),-1); hdl=cyl('lph',(0,0,0),(0,0,0.12),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.15); rot('neck',R(OPT.get('lp_neck',10)),'X'); g={}
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized()
        u=(up-fw*0.06).normalized(); bk=_behind(u,fw); th=R(OPT.get('lp_t0',25)+OPT.get('lp_rng',101)*e)
        g['L']=_overhead_ext('L',1,u,bk,th,OPT.get('lp_in',0.08),tw=R(OPT['lp_tw']) if OPT.get('lp_tw') is not None else None)
        _waist_hand('R',-1)      # user: the right hand on the left elbow crossed the face and jumped about -> hand on the waist
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,'L',0.7),cam=tuple(OPT.get('lp_cam',((2.65,Y0-2.05,1.55),(0.0,Y0+0.15,1.30),42))))

@ex
def cable_reverse_crunch():
    # Cable_Reverse_Crunch: lying on a mat with the feet toward a pulley, cuffs on the ankles, thighs vertical and knees bent 90 deg in line
    # with the cable, hands behind the head; pull the knees toward the chest lifting the pelvis off the floor, lower back to 90 deg
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',12)
    YH=Y0; PZ=0.142; floor_mat(YH-0.10)
    activate(('rectus abdominis',),('external oblique','iliacus','psoas'))
    ty=YH-OPT.get('cr_ty',1.30); st=Stack(ty,0.0,1.9); PP=Vector((0,ty+0.14,OPT.get('cr_pz',0.56))); pulley(tuple(PP)); box('crcarr',(0,ty+0.08,PP.z),(0.08,0.12,0.14),STEEL)
    cuff={s:box('crcf'+s,(0,0,0),(0.07,0.025,0.04),mat('cuff',(0.08,0.08,0.09),0.7)) for s in 'LR'}; c1=cable((0,0,0),(0,0,1)); strap={s:cable((0,0,0),(0,0,1),0.006) for s in 'LR'}; L0=[None]
    def pose(p):
        e=smooth(p); supine(PZ,YH)
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*0.03,-0.04,1)); aim('shin'+s,(0,-1,0.06)); aim('foot'+s,(0,-0.35,0.94)); aim('toe'+s,(0,-0.4,0.92))
        upd(); piv=PB['spine2'].head.copy(); c=-R(OPT.get('cr_ang',34))*e
        PB['pelvis'].matrix=Matrix.Translation(piv)@Matrix.Rotation(c,4,'X')@Matrix.Translation(-piv)@PB['pelvis'].matrix; upd()
        rot('spine2',-c,'X'); rot('neck',R(OPT.get('cr_neck',38)),'X')      # hands behind the head: neck flexed so the knuckles clear the mat (RULES)
        Th=tf('head'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Th@Vector((sgn*0.055,OPT.get('su_hy',0.075),OPT.get('su_hz',1.55)))
            g[s]=arm(s,sgn,w,(Th.to_3x3()@Vector((sgn*1.0,-0.35,0.1))),Th.to_3x3()@Vector((-sgn*0.3,-1.0,0.0)),grab=False,tw=R(OPT.get('su_tw',172)))
        an={s:PB['foot'+s].head.copy() for s in 'LR'}
        return dict(an=an)
    def update(st_,p):
        an=st_['an']; m=(an['L']+an['R'])/2+Vector((0,-0.02,0))
        for sgn,s in ((1,'L'),(-1,'R')): cuff[s].location=an[s]+Vector((0,-OPT.get('cr_cy',0.068),0.0)); setcyl(strap[s],an[s]+Vector((0,-OPT.get('cr_cy',0.068)-0.012,0)),m+Vector((0,-0.12,0)))      # D-ring on the front of each ankle cuff
        k=m+Vector((0,-0.12,0)); setcyl(c1,k,PP); L=(PP-k).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.8))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cr_cam',((2.55,YH-1.45,1.15),(0.0,YH-0.30,0.40),40))))

@ex
def smith_machine_hip_raise():
    # Smith_Machine_Hip_Raise: flat bench in a Smith machine, lying with the legs straight up and the soles pressed against the bar, hands
    # holding the bench edges; tilt the pelvis and curl the lower spine to lift the hips off the bench, knees soft, lower back down
    OPT.setdefault('pronfix',1)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('rectus abdominis',),('external oblique','iliacus','psoas','gluteus maximus'))
    bb=barbell(0.20,1.0,1); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); supine(PZ,YH); upd(); piv=PB['spine2'].head.copy(); c=-R(OPT.get('sh_ang',18))*e
        PB['pelvis'].matrix=Matrix.Translation(piv)@Matrix.Rotation(c,4,'X')@Matrix.Translation(-piv)@PB['pelvis'].matrix; upd()
        rot('spine2',-c,'X'); rot('neck',R(6),'X')
        upd(); hm=(PB['thighL'].head+PB['thighR'].head)/2; Lg=PB['thighL'].bone.length+PB['shinL'].bone.length
        if 'ay' not in st0: st0['ay']=hm.y+OPT.get('sh_ay',-0.02)      # ankles stay on one vertical line under the bar (the Smith bar cannot move in y)
        dy=st0['ay']-hm.y; az=hm.z+math.sqrt(max(0.01,(Lg*OPT.get('sh_k',0.975))**2-dy*dy))
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.11,st0['ay'],az),(0,1,0.0),(sgn*0.0,1,0.05)); aim('toe'+s,(0,1,0.04))      # legs up with the hips flexed 90: kneecaps and toes point toward the head, soles flat to the ceiling (user: the feet were turned the wrong way, soles down)
        upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*OPT.get('sh_hx',0.17),sh.y-OPT.get('sh_hy',0.30),BT-0.02),(sgn*1.0,0.2,0.3),(-sgn,0,0.3),grab=False)      # hands wrapped round the bench sides
        fL=PB['footL']; fR=PB['footR']; mid=(fL.head+fL.tail+fR.head+fR.tail)/4
        c_=Vector((0,mid.y,mid.z+OPT.get('sh_sole',0.072)))      # bar across the middle of both soles
        if 'cy' not in st0: st0['cy']=c_.y; _smith_frame(c_.y)
        return dict(c=Vector((0,st0['cy'],c_.z)),ax=Vector((1,0,0)))
    def update(st_,p):
        place(bb,st_['c'],st_['ax'])
        for sx in (1,-1): sl[sx].location=(sx*0.66,st_['c'].y,st_['c'].z)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sh_cam',((1.6,YH-2.3,1.6),(0.0,YH+0.10,0.95),40))))
