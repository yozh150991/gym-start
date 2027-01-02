# batch 85: rows under a bar with the feet on a box, benches and plate-loaded machines (library of 965, exercises added 2026-12-24)
def _box_row(x,px,d1):
    OPT.setdefault('ir_bz',1.13); OPT.setdefault('ir_hz',0.445); OPT.setdefault('ir_x',x); OPT.setdefault('ir_px',px); OPT.setdefault('ir_d1',d1); r=inverted_row(); box('plyo',(0,Y0-0.66,0.19),(0.62,0.46,0.38),mat('plyo',(0.48,0.34,0.20),0.65),None,0.008); r['cam']=tuple(OPT.get('bxr_cam',((2.85,Y0-1.30,1.50),(0.0,Y0+0.08,0.64),36))); return r
@ex
def close_grip_inverted_row():
    # Close_Grip_Inverted_Row: under a bar at hip height, heels on a box, hands just inside the shoulders; the elbows pass close to the body, lower chest to the bar
    return _box_row(0.155,0.25,0.175)
@ex
def wide_grip_inverted_row():
    # Wide_Grip_Inverted_Row: the same with a wide overhand grip, elbows out to the sides, shoulder blades together
    r=_box_row(0.40,1.0,0.165); activate(('rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('latissimus dorsi','teres major','infraspinatus','descending part of&trapezius','biceps brachii','brachialis')); return r
@ex
def incline_bench_leg_raise():
    # Incline_Bench_Lying_Leg_Raise: head at the top of a low incline bench, hands holding its end behind the head; straight legs up to the ceiling, then the hips curl off the bench
    OPT.setdefault('pronfix',1); A=R(18); YH=Y0; PZ=0.50; t=Vector((0,math.cos(A),math.sin(A))); n=Vector((0,-math.sin(A),math.cos(A))); PH=Vector((0,YH,PZ)); c=PH-n*(0.122+0.04)+t*0.27; L_=1.02; box('pad',c,(0.30,L_,0.08),PAD,(A,0,0)); box('spine',c-n*0.065,(0.07,L_-0.08,0.05),STEEL,(A,0,0))
    for q,w in ((-0.36,0.50),(0.38,0.50)): m=c-n*0.085+t*q; box('ipost',(0,m.y,m.z/2),(0.056,0.06,m.z),STEEL); box('ifoot',(0,m.y,0.025),(w,0.07,0.05),STEEL); [box('cap',(sx*w/2,m.y,0.025),(0.045,0.08,0.056),RUB) for sx in (1,-1)]
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','internal oblique','rectus femoris','tensor fasciae'))
    def pose(p):
        supine(PZ,YH,18); rot('neck',R(8),'X'); a=R(-14+104*smooth(min(1.0,p/0.72))); k=R(30)*smooth(max(0.0,(p-0.52)/0.48)); _roll_hips(k); g={}
        for sgn,s in _XS: _leg_line(s,sgn,a,0.02,R(3))
        for sgn,s in _XS: q=PH+t*0.735-n*0.150+Vector((sgn*0.165,0,0)); g[s]=arm(s,sgn,q,t*0.35+n*0.9+Vector((sgn*0.75,0,0)),Vector((-sgn,0,0)),bar=tuple(t),sq=0.02,via=tuple(n))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ibl_cam',((2.75,YH-1.75,1.45),(0.0,YH+0.03,0.66),37))))
@ex
def incline_db_overhead_triceps():
    # Incline_Dumbbell_Overhead_Triceps_Extension: back on a slightly inclined bench, upper arms up and a little behind the head, palms facing; lower the dumbbells beside the head, straighten the arms
    OPT.setdefault('pronfix',1); A=OPT.get('ido_a',32); ST=0.45; PZ=ST+0.13; YH=Y0; _short_incline(Vector((0,YH,PZ)),ST,A,0.62); dbs={s:dumbbell(0.045,0.060,0.06) for s in 'LR'}; activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','clavicular part of&deltoid'))
    def pose(p):
        e=1-smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(6),'X'); g={}; u=Vector((0,0.30,1.0)).normalized(); bk=Vector((0,1.0,-0.30)).normalized(); th=R(10+100*e); lu,lf=_arm_len()
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); f=(u*math.cos(th)+bk*math.sin(th)).normalized(); g[s]=_pin_arm(s,sgn,sh+(u+Vector((-sgn*0.03,0,0))).normalized()*lu,f,lf,(-sgn,0,0),sq=0.0,bend=bk)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=tuple(OPT.get('ido_cam',((2.80,YH-1.60,1.50),(0.0,YH+0.16,0.74),36))))
@ex
def kelso_shrug():
    # Kelso_Shrug: chest on the pad of a row machine, straight arms at shoulder height; only the shoulder blades move apart and together, the elbows stay straight
    OPT.setdefault('pronfix',1); r=chest_supported_row(); f0=r['pose']; activate(('transverse part of&trapezius','descending part of&trapezius','ascending part of&trapezius'),('rhomboid','scapular spinal part of deltoid','infraspinatus','teres minor'))
    def pose(p):
        f0(0.0); e=smooth(p); g={}
        for sgn,s in _XS: rot('clav'+s,R(sgn*(-7+31*e)),'Z')
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,sh+Vector((sgn*0.035,-0.555,-0.060)),(sgn*0.5,1,-0.2),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    r['pose']=pose; return r
@ex
def machine_hip_thrust():
    # Machine_Hip_Thrust: upper back on the pad, the lap pad of the machine across the hips, feet on the platform; drive the hips up until the trunk and the thighs are level
    n0={o.name for o in bpy.data.objects}; OPT.setdefault('pronfix',1); r=hip_thrust()
    for o in [o for o in bpy.data.objects if o.name not in n0]: bpy.data.objects.remove(o,do_unlink=True)
    BT=0.42; YE=Y0+0.40; YP=YE+0.16; box('mpad',(0,YP,BT-0.05),(0.72,0.30,0.10),PAD); box('mbeam',(0,YP,BT-0.14),(0.86,0.08,0.08),STEEL); PX=0.47; PVY=YP+0.10; PVZ=0.36
    for sx in (1,-1):
        box('mside',(sx*PX,YP+0.06,0.20),(0.07,0.10,0.40),STEEL); box('mrail',(sx*PX,Y0-0.18,0.03),(0.08,1.75,0.06),STEEL)
    box('mplat',(0,Y0-0.55,0.006),(0.84,0.62,0.012),GREY); box('mcross',(0,Y0-0.98,0.027),(0.86,0.08,0.05),STEEL)
    lap=cyl('lap',(-0.24,0,0),(0.24,0,0),0.062,PAD); ax_=cyl('lapb',(-0.62,0,0),(0.62,0,0),0.014,STEEL); lv={s:beam('mlv'+s,(0,0,0),(0,0,1),0.05,STEEL) for s in 'LR'}; pl={s:cyl('mpl'+s,(0,0,0),(0,0,0.05),0.17,IRON) for s in 'LR'}; hb={s:cyl('mhb'+s,(0,0,0),(0,0,0.054),0.045,BOLT) for s in 'LR'}
    def update(st_,p):
        c=st_['c']; X=Vector((1,0,0)); setcyl(lap,c-X*0.24,c+X*0.24); setcyl(ax_,c-X*0.62,c+X*0.62)
        for sgn,s in _XS: q=c+X*sgn*PX; setbeam(lv[s],Vector((sgn*PX,PVY,PVZ)),q); m=c+X*sgn*(PX+0.065); setcyl(pl[s],m-X*0.025,m+X*0.025); setcyl(hb[s],m-X*0.027,m+X*0.027)
    r.update(update=update,cam=tuple(OPT.get('mht_cam',((2.65,Y0-1.65,1.35),(0.0,Y0-0.03,0.42),35)))); return r
@ex
def back_extension_barbell():
    # 45_Degree_Back_Extension_With_Barbell_Plates: 45-degree bench, a loaded barbell hanging on straight arms; hinge until the plates are near the floor, rise into one line
    OPT.setdefault('pronfix',1); r=back_extension(); f0=r['pose']; bb=barbell(0.20,0.95,1); FL=ZH-0.86
    def pose(p):
        q=0.30+0.70*p; f0(q); g={}
        for sgn,s in _XS: sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*0.245,sh.y-0.02,_hang_z(sh,sgn*0.245,sh.y-0.02)),(sgn*0.8,1.0,0.0),(0,1,0),bar=(1,0,0),sq=0.03)
        return dict(g=g)
    r.update(pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('bxb_cam',((2.85,Y0-1.95,FL+1.45),(0.0,Y0-0.06,FL+0.72),41)))); return r
@ex
def cable_hip_abduction():
    # Cable_Standing_Hip_Abduction: the right side to a low pulley, the cuff on the far (left) ankle; the straight left leg goes out to the side and slowly back
    activate(('gluteus medius&left','gluteus minimus&left'),('tensor fasciae&left','gluteus maximus&left','piriformis left')); st,pp=_side_tower(-1,Y0-0.18,0.13,X=0.86); cuff=cyl('cuff',(0,0,0),(0,0,0.06),0.05,PAD); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); spine(2); rot('pelvis',R(-4*e),'Y'); leg('R',-1,(-0.12,Y0-0.00,0.068),(-0.20,-1,0.15),(-0.08,-0.93,-0.36)); hip=PB['thighL'].head.copy(); a=R(-3+38*e); d=Vector((math.sin(a),-0.17+0.10*e,-math.cos(a))).normalized(); leg('L',1,hip+d*0.757,(0.0,-1,0.15),tuple(Vector((0.06,-0.93,-0.33)).lerp(Vector((-0.05,-0.86,-0.50)),e)))
        sR=PB['upperR'].head.copy(); g=arm('R',-1,Vector((pp.x,pp.y+0.10,sR.z-0.28)),(-0.4,0.8,-0.6),(0,-1,0),bar=(0,0,1)); _waist_hand('L',1); return dict(a=PB['shinL'].tail.copy(),sd=(PB['shinL'].tail-PB['shinL'].head).normalized())
    def update(st_,p):
        a=st_['a']; sd=st_['sd']; setcyl(cuff,a-sd*0.07,a-sd*0.01); m=a-sd*0.04; m=m+(pp-m).normalized()*0.055; setcyl(c1,m,pp); L=(pp-m).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.8))
    return dict(F=-0.005,pose=pose,update=update,cam=tuple(OPT.get('cha_cam',((0.95,Y0-3.25,1.25),(-0.10,Y0-0.05,0.80),37))))
@ex
def wide_grip_cable_row():
    # Wide_Grip_Seated_Cable_Row: low-row station, a straight bar in a wide overhand grip; pull it to the lower chest with the elbows out
    OPT.setdefault('pronfix',1); activate(('rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('latissimus dorsi','teres major','ascending part of&trapezius','infraspinatus','biceps brachii','brachialis')); BT=0.40; YH=Y0+0.05; st,PP=_row_station(YH,BT,0.62); bar=cyl('wbar',(-0.52,0,0),(0.52,0,0),RB,STEEL); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); _row_sit(YH,BT,4-8*e); g={}
        for sgn,s in _XS: rot('clav'+s,R(sgn*(-9+21*e)),'Z')
        sm=_shmid(); lo=Vector((0,sm.y-0.500,sm.z-0.130)); hi=Vector((0,sm.y-0.185,sm.z-0.215)); c=lo.lerp(hi,e)
        for sgn,s in _XS: g[s]=arm(s,sgn,c+Vector((sgn*0.36,0,0)),(sgn*1.0,0.35+0.35*e,-0.10),(0,0.1,-1),bar=(1,0,0),sq=0.04)
        return dict(g=g)
    def update(st_,p):
        m=(st_['g']['L']+st_['g']['R'])/2; X=Vector((1,0,0)); setcyl(bar,m-X*0.52,m+X*0.52); setcyl(c1,m,PP); L=(PP-m).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.8))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wcr_cam',((2.45,YH+2.05,1.55),(0.0,YH-0.38,0.72),41))))
@ex
def lever_bench_press():
    # Plate_Loaded_Lever_Bench_Press: on a flat bench under two plate-loaded levers, handles at the chest; press them up and a little toward the feet
    OPT.setdefault('pronfix',1); BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); activate(*BENCH_ACT); HX=0.335; PX=0.47; hd={s:cyl('lbh'+s,(0,0,0),(0.1,0,0),RB,PAD) for s in 'LR'}; lk={s:cyl('lbk'+s,(0,0,0),(0.1,0,0),0.014,STEEL) for s in 'LR'}; lv={s:beam('lbv'+s,(0,0,0),(0,0,1),0.05,STEEL) for s in 'LR'}; pl={s:cyl('lbp'+s,(0,0,0),(0,0,0.05),0.19,IRON) for s in 'LR'}; hb={s:cyl('lbb'+s,(0,0,0),(0,0,0.054),0.045,BOLT) for s in 'LR'}; PV=Vector((0,YH+1.24,0.92)); C_={}
    for sx in (1,-1): box('lbpost',(sx*PX,PV.y,PV.z/2),(0.07,0.08,PV.z),STEEL); box('lbbase',(sx*PX,PV.y-0.10,0.03),(0.09,0.95,0.06),STEEL); cyl('lbpin',(sx*(PX-0.05),PV.y,PV.z),(sx*(PX+0.05),PV.y,PV.z),0.022,BOLT)
    box('lbcross',(0,PV.y,0.35),(2*PX,0.07,0.07),STEEL)
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        if 'r' not in C_: q=tf('chest')@Vector((0,-0.205,1.235)); sm=_shmid(); C_['a0']=math.atan2(q.z-PV.z,PV.y-q.y); C_['r']=math.hypot(q.z-PV.z,PV.y-q.y); C_['a1']=math.asin((sm.z+0.525-PV.z)/C_['r'])
        a=C_['a0']+(C_['a1']-C_['a0'])*e; c=Vector((0,PV.y-C_['r']*math.cos(a),PV.z+C_['r']*math.sin(a)))
        for sgn,s in _XS: g[s]=arm(s,sgn,c+Vector((sgn*(HX-0.055*0),0,0)),(sgn*1.0,-0.35,-0.45),(0,-0.15,1),bar=(1,0,0),sq=0.03)
        return dict(g=g,c=c)
    def update(st_,p):
        c=st_['c']; X=Vector((1,0,0)); d=(c-PV).normalized()
        for sgn,s in _XS: o=c+X*sgn*HX; setcyl(hd[s],o-X*0.075,o+X*0.075); setcyl(lk[s],o+X*sgn*0.07,c+X*sgn*PX); setbeam(lv[s],PV+X*sgn*PX,c+X*sgn*PX); m=PV+d*(c-PV).length*0.66+X*sgn*(PX+0.065); setcyl(pl[s],m-X*0.025,m+X*0.025); setcyl(hb[s],m-X*0.027,m+X*0.027)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lbp_cam',((2.75,YH-1.75,1.75),(0.0,YH+0.32,0.60),38))))
