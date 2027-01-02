# batch 52: prone band pulldowns (two arms, one arm), bent-over band crossover fly, chain press, rickshaw deadlift, anti-gravity press, squat with a
# plate under one foot, downward facing balance on a ball, tucked bodyweight mid row, cat stretch

def _prone_lie(YH,lift,nk):
    """lying face down on a mat, head toward -Y, chest raised by lift deg"""
    reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH+0.55,0.143)); upd(); rot('spine3',R(-lift*0.4),'X'); rot('chest',R(-lift*0.6),'X'); rot('neck',R(nk),'X')
    for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.80,0.075),(0,0,-1),(0,0.97,-0.20)); aim('toe'+s,(0,1,-0.05))

def _band_two_fists(o,g):
    x=(g['L']-g['R']).normalized(); setcyl(o,g['L']+x*0.05,g['R']-x*0.05)

@ex
def band_prone_lat_pulldown():
    # Band_Prone_Lat_Pulldown: face down on a mat, arms overhead with a band a little wider than the shoulders; drive the elbows down to the sides of
    # the torso ("into the pockets"), the band travelling over the head to shoulder level, chest up, return slowly
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH+0.20,2.30)
    activate(('latissimus dorsi',),('rhomboid','transverse part of&trapezius','teres major','biceps brachii','brachialis'))
    OPT.setdefault('hinge',1); bnd=cyl('bpl',(0,0,0),(0,0,1),0.009,BANDM)
    def pose(p):
        e=p; _prone_lie(YH,12*e,OPT.get('bp_nk',2))
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,OPT.get('bp_ret',10)*e,-6*e)
        R3=tf('chest').to_3x3(); g={}; up=(R3@Vector((0,0,1))).normalized(); xs=(R3@Vector((1,0,0))).normalized(); bk=(R3@Vector((0,1,0))).normalized()
        lf=OPT.get('bp_z0',0.05)+(OPT.get('bp_z1',0.135)-OPT.get('bp_z0',0.05))*smooth(min(1.0,e/0.5))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+xs*sgn*(0.12+(OPT.get('bp_x1',0.17)-0.12)*e)+up*(0.53+(OPT.get('bp_u1',0.02)-0.53)*e)+bk*lf
            po=(xs*sgn*(1.0-0.30*e)-up*(0.1+1.4*e)-bk*(0.10+0.25*e)).normalized(); g[s]=arm(s,sgn,w,po,(-bk*(1-0.75*e)+up*0.9*e-up*0.2*(1-e)).normalized(),bar=tuple(xs),sq=0.03)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:_band_two_fists(bnd,st_['g']),cam=tuple(OPT.get('bp_cam',((1.95,Y0-1.85,1.65),(0.0,Y0+0.22,0.22),45))))

@ex
def band_prone_one_arm_lat_pulldown():
    # Band_Prone_One_Arm_Lat_Pulldown: face down, the left hand holds the band stretched forward and stays still as an anchor; the right hand pulls its end down and
    # back, the elbow going to the waist, the torso not turning
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH+0.20,2.30)
    activate(('latissimus dorsi right',),('rhomboid major right','rhomboid minor right','teres major right','biceps brachii right','brachialis right','transverse part of trapezius right'))
    OPT.setdefault('hinge',1); bnd=cyl('bpo',(0,0,0),(0,0,1),0.009,BANDM)
    def pose(p):
        e=p; _prone_lie(YH,OPT.get('bo_lift',9),OPT.get('bo_nk',8)); _clav('R',-1,OPT.get('bo_ret',12)*e,-6*e)
        R3=tf('chest').to_3x3(); g={}; up=(R3@Vector((0,0,1))).normalized(); xs=(R3@Vector((1,0,0))).normalized(); bk=(R3@Vector((0,1,0))).normalized()
        shL=PB['upperL'].head.copy(); wl=shL+xs*OPT.get('bo_ax',0.10)+up*OPT.get('bo_au',0.53)+bk*OPT.get('bo_ab',0.10); wl.z=max(wl.z,0.06)
        lf=OPT.get('bo_z0',0.10)+(OPT.get('bo_z1',0.135)-OPT.get('bo_z0',0.10))*smooth(min(1.0,e/0.5)); sh=PB['upperR'].head.copy()
        w=sh-xs*(0.10+(OPT.get('bo_x1',0.17)-0.10)*e)+up*(0.53+(OPT.get('bo_u1',-0.02)-0.53)*e)+bk*lf; d=(wl-w).normalized()
        g['L']=arm('L',1,wl,tuple(xs*1.0-up*0.2-bk*0.25),tuple(-bk-up*0.2),bar=tuple(xs),sq=0.03)
        po=(-xs*(1.0-0.30*e)-up*(0.1+1.4*e)-bk*(0.10+0.25*e)).normalized(); g['R']=arm('R',-1,w,tuple(po),tuple(-bk*(1-0.75*e)+up*0.9*e-up*0.2*(1-e)),bar=tuple(xs),sq=0.03)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:_band_two_fists(bnd,st_['g']),cam=tuple(OPT.get('bo_cam',((-1.95,Y0-1.85,1.65),(0.0,Y0+0.22,0.22),45))))

@ex
def band_chest_fly_bent_over():
    # Band_Chest_Fly_Bent_Over: standing on the middle of a band, torso leaning about 30 deg, soft knees; almost straight arms start low and wide and come
    # together in front of the chest in an upward arc until the wrists cross, open again slowly
    OPT.setdefault('pronfix',1)
    activate(('pectoralis major',),('clavicular part of&deltoid','coracobrachialis','serratus anterior')); B=_band_rig()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('cf_a',31)),'X'); move('pelvis',(0,Y0+0.13,0.775)); rot('spine3',R(4),'X'); rot('neck',R(-16),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.25,-1,0.1),(sgn*0.12,-0.92,-0.36))
        R3=tf('chest').to_3x3(); g={}; xs=Vector((1,0,0)); fw=(R3@Vector((0,-1,0))).normalized(); dn=(R3@Vector((0,0,-1))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,OPT.get('cf_ret',6)-OPT.get('cf_pro',16)*e,0)
        a=R(OPT.get('cf_q0',8)+(OPT.get('cf_q1',112)-OPT.get('cf_q0',8))*e); up_=R(OPT.get('cf_u0',-50)+(OPT.get('cf_u1',10)-OPT.get('cf_u0',-50))*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); h=xs*sgn*math.cos(a)+fw*math.sin(a); f=(h*math.cos(up_)-dn*math.sin(up_)).normalized(); mv=(-xs*sgn*math.sin(a)+fw*math.cos(a)).normalized()
            w=sh+f*(OPT.get('cf_r',0.545)-0.03*e)-dn*(sgn*OPT.get('cf_lv',0.05)*e); g[s]=arm(s,sgn,w,tuple(-mv*1.0+dn*0.3),tuple(mv),bar=tuple(-dn+fw*0.3),sq=0.03)      # left wrist passes above the right one
        return dict(g=g,ka={s:KA[s].copy() for s in 'LR'},ft=_band_feet(False,0.07))
    return dict(F=0.0,pose=pose,update=lambda st_,p:_band_set(B,st_['g'],st_['ka'],st_['ft']),cam=tuple(OPT.get('cf_cam',((-2.0,Y0-2.75,1.45),(0.0,Y0-0.05,0.82),36))))

def _chain_set(NL=46):
    PT=0.040; hs={s:(cyl('chg'+s,(0,0,0),(0,0,0.12),RB,PAD),[cyl('chf%s%d'%(s,i),(0,0,0),(0,0,0.1),0.005,STEEL) for i in (0,1)],[_torus('lnk',(0,0,0),(0,0,1),0.017,0.0055,STEEL) for _ in range(NL)]) for s in 'LR'}
    A=Matrix((Vector((1,0,0)),Vector((0,0,1)),Vector((0,-1,0)))).transposed().to_euler(); B_=Matrix((Vector((0,1,0)),Vector((0,0,1)),Vector((1,0,0)))).transposed().to_euler()
    def put(s,c,ax=Vector((1,0,0))):
        """handle at the fist c, chain straight down from its stirrup, the rest in a spiral on the floor"""
        h,fr,lk=hs[s]; k=c-Vector((0,0,0.105)); setcyl(h,c-ax*0.06,c+ax*0.06); setcyl(fr[0],c-ax*0.057,k); setcyl(fr[1],c+ax*0.057,k); z=k.z-0.012; q=0.0; rr=0.028
        for i,o in enumerate(lk):
            o.scale=(1,1.5,1)
            if z>0.03: o.location=(k.x,k.y,z); o.rotation_euler=A if i%2 else B_; z-=PT; continue
            q+=PT/rr; rr+=0.030*PT/rr/(2*math.pi); o.location=(k.x+rr*math.cos(q)-0.028,k.y+rr*math.sin(q),0.012+(0.012 if i%2 else 0.0))
            o.rotation_euler=Matrix((Vector((math.cos(q),math.sin(q),0)),Vector((-math.sin(q),math.cos(q),0)),Vector((0,0,1)))).transposed().to_euler()
    return put

@ex
def chain_press():
    # Chain_Press: flat bench, cable handles with chains hanging to the floor, wrists pronated; lower until the elbows are at 90 deg, part of the chain settling on the
    # floor, press back up to lockout
    OPT.setdefault('pronfix',1); BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); activate(*BENCH_ACT); put=_chain_set(44)
    def pose(p): return press_pose(PZ,YH,0,(0,-0.23-OPT.get('cp_h',0.115),1.20),(0,0.0,0.53),0.38,0.29,(0.9,-0.35,-0.45),(0.9,-0.3,-0.2),1.0-p,'bar')      # p=0 arms straight, p=1 elbows at 90
    def update(st_,p):
        for s in 'LR': put(s,st_['g'][s])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ch_cam',((2.45,YH-1.45,1.75),(0.0,YH+0.16,0.66),38))))

@ex
def rickshaw_deadlift():
    # Rickshaw_Deadlift: standing inside a loaded frame between its two handles, hips down, back arched, head up; drive through the heels to stand tall,
    # shoulder blades together, lower the frame by hinging at the hips
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('long head of biceps femoris','semitendinosus','semimembranosus','adductor magnus','longissimus','iliocostalis','descending part of&trapezius'),through=ERECT)
    HX=0.29; HY=Y0-0.03; H0=OPT.get('rk_h0',0.34); XR=0.40; YE=0.78; m=KNURL
    parts=[]      # (object, base location): the whole frame only moves up and down
    def add(o): parts.append((o,o.location.copy())); return o
    for sx in (1,-1):
        add(beam('rkr',(sx*XR,HY-YE,0.16),(sx*XR,HY+YE,0.16),0.05,m)); add(cyl('rkh',(sx*HX,HY-0.09,H0),(sx*HX,HY+0.09,H0),RB,KNURL))
        for sy in (1,-1):
            add(beam('rkc',(sx*HX,HY+sy*0.09,H0),(sx*XR,HY+sy*0.20,0.17),0.026,m)); add(beam('rkl',(sx*XR,HY+sy*(YE-0.04),0.0),(sx*XR,HY+sy*(YE-0.04),0.16),0.05,m))
            add(cyl('rks',(sx*(XR+0.02),HY+sy*0.62,0.24),(sx*(XR+0.22),HY+sy*0.62,0.24),0.025,STEEL)); add(beam('rku',(sx*XR,HY+sy*0.62,0.16),(sx*XR,HY+sy*0.62,0.27),0.045,m))
            for k in range(2): add(cyl('rkp',(sx*(XR+0.045+0.04*k),HY+sy*0.62,0.24),(sx*(XR+0.08+0.04*k),HY+sy*0.62,0.24),0.20,IRON))
            add(cyl('rkb',(sx*(XR+0.04),HY+sy*0.62,0.24),(sx*(XR+0.125),HY+sy*0.62,0.24),0.045,BOLT))
    for sy in (1,-1): add(beam('rkx',(-XR,HY+sy*YE,0.16),(XR,HY+sy*YE,0.16),0.05,m))
    def pose(p):
        e=smooth(p); hz=H0+(OPT.get('rk_top',0.745)-H0)*e; return dict(g=_side_dead(e,hz,HX,HY,34),dz=hz-H0)
    def update(st_,p):
        for o,b in parts: o.location=b+Vector((0,0,st_['dz']))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rk_cam',((2.45,Y0-2.55,1.55),(0.0,Y0-0.02,0.66),36))))

@ex
def anti_gravity_press():
    # Anti-Gravity_Press: face down on an incline bench, barbell held in a pronated grip near the chest under the chin; press it straight out in front of the head,
    # the arms parallel to the floor, and bring it back
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid','scapular spinal part of deltoid'),('transverse part of&trapezius','ascending part of&trapezius','rhomboid','triceps brachii'))
    bb=barbell(0.13,0.75,1); TH=R(OPT.get('ag_th',52)); YP=Y0+0.30; PZ=OPT.get('ag_pz',0.80); built={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',TH,'X'); move('pelvis',(0,YP,PZ)); rot('neck',R(OPT.get('ag_nk',-24)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,YP+0.30,0.068),(sgn*0.15,-1,0.1),(sgn*0.10,-0.93,-0.36))
        Tc=tf('chest'); Rc=Tc.to_3x3(); up=(Rc@Vector((0,0,1))).normalized(); fw=(Rc@Vector((0,-1,0))).normalized()
        if 'pad' not in built:
            c=Tc@Vector((0,-0.155,1.08))+fw*0.04; a=math.atan2(up.z,abs(up.y)); box('ipad',tuple(c),(0.30,0.08,0.58),PAD,(math.pi/2-a,0,0))
            low=c-up*0.14+fw*0.07; box('ipost',(0,low.y,low.z/2),(0.06,0.06,max(0.05,low.z)),STEEL); box('ibase',(0,low.y,0.03),(0.08,0.50,0.06),STEEL)
            hi_=c+up*0.14+fw*0.07; box('ipost2',(0,hi_.y,hi_.z/2),(0.06,0.06,hi_.z),STEEL); box('ibase2',(0,hi_.y,0.03),(0.50,0.08,0.06),STEEL); built['pad']=c
        g={}; sm=_shmid(); y=OPT.get('ag_y0',0.24)+(OPT.get('ag_y1',0.55)-OPT.get('ag_y0',0.24))*e; z=OPT.get('ag_z0',-0.06)*(1-e)+OPT.get('ag_z1',0.0)*e
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*OPT.get('ag_x',0.25),sm.y-y,sm.z+z)),(sgn*0.9,0.35,-0.45),(0,-1,-0.35),bar=(1,0,0),sq=0.03)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('ag_cam',((2.55,Y0-1.75,1.55),(0.0,Y0-0.02,0.82),38))))

@ex
def squat_with_plate_movers():
    # Squat_with_Plate_Movers: barbell on the upper back, wide stance, toes a little out, the right foot standing on a weight plate; squat until the thighs pass
    # parallel, drive up through the heels
    OPT.setdefault('devmax',50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','soleus','gastrocnemius'),through=ERECT)
    bb=barbell(0.225,1.05,1); PH_=0.035; pc=(-0.27,Y0-0.10); cyl('spm',(pc[0],pc[1],0.0),(pc[0],pc[1],PH_),0.20,IRON); cyl('spmh',(pc[0],pc[1],0.0),(pc[0],pc[1],PH_+0.001),0.03,BOLT)
    def pose(p):
        e=smooth(p); reset(); pz=0.815-0.34*e; py=Y0+0.02+0.19*e; rot('pelvis',R(4+34*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-12*e),'X'); rot('head',R(-6*e),'X')
        for sgn,s,dz in ((1,'L',0.0),(-1,'R',PH_)): an=(sgn*0.26,Y0-0.04,0.068+dz); leg(s,sgn,an,(sgn*0.65,-1,0.1),(sgn*0.38,-0.85,-0.36)); _foot_level(s)
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized(); g=_bar_back_arms(Tc,c,ax); return dict(g=g,c=c,ax=ax)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=tuple(OPT.get('sm_cam',((-2.45,Y0-1.95,1.40),(0.0,Y0+0.08,0.80),36))))

@ex
def downward_facing_balance():
    # Downward_Facing_Balance: stomach on an exercise ball, hands on the floor in front, toes on the floor behind; straighten the elbows and the knees and raise both
    # legs until the body balances level on the ball, lower back
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','longissimus','iliocostalis','multifidus','rectus abdominis'),through=ERECT)
    RB_=OPT.get('db_R',0.232); bl=_fitball(RB_); YH=Y0; C_={}
    def pose(p):
        e=smooth(p); reset(); t_=OPT.get('db_t0',97)+(OPT.get('db_t1',97)-OPT.get('db_t0',103))*e; rot('pelvis',R(t_),'X'); move('pelvis',(0,YH+OPT.get('db_y',0.16),2*RB_+OPT.get('db_z',0.145)))
        for b,k in (('spine1',6),('spine2',2),('spine3',-2),('chest',-4)): rot(b,R(k*(1-e)+k*e),'X')
        rot('neck',R(-16-8*e),'X'); a=R(OPT.get('db_l0',-47)*(1-e)+OPT.get('db_l1',8)*e); kn=R(OPT.get('db_k0',34)*(1-e)+4*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*0.07,math.cos(a),math.sin(a))); sa=a+(kn if e<1 else kn); aim('shin'+s,(sgn*0.02,math.cos(sa),math.sin(sa))); fa=sa-R(80*(1-e)+25*e); aim('foot'+s,(sgn*0.05,math.cos(fa),math.sin(fa))); aim('toe'+s,(0,math.cos(fa-R(0)+R(70*(1-e))),math.sin(fa+R(70*(1-e)))))
        sm=_shmid()
        if 'HY' not in C_: C_['HY']=sm.y-0.02
        for sgn,s in ((1,'L'),(-1,'R')): _flat_palm(s,sgn,Vector((sgn*0.21,C_['HY'],0.06)),Vector((sgn*0.10,-1,0)).normalized(),Vector((0,0,-1)),lambda q:q.z-0.022,(sgn*0.8,0.8,0.4),(0,1,0),bar=(1,0,0))
        if OPT.get('dbdbg'): print('DB %.2f toe'%p,[round(PB['toe'+s].tail.z,3) for s in 'LR'],'sh',round(sm.z,3))
        return {}
    def update(st_,p): bl.location=(0,YH+OPT.get('db_by',-0.06),RB_)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('db_cam',((2.35,Y0-1.75,1.30),(0.0,Y0+0.10,0.48),36))))

@ex
def bodyweight_mid_row():
    # Bodyweight_Mid_Row: hanging from a bar with an overhand grip, torso level face up, knees tucked to the chest in front of the bar; pull the
    # body up with the elbows driving down and back until the legs meet the bar, lower to straight arms
    OPT.setdefault('pronfix',1); BZ=2.10; _pullbar(BZ); BY=Y0-0.02
    activate(('rhomboid','transverse part of&trapezius','latissimus dorsi'),('biceps brachii','brachialis','teres major','scapular spinal part of deltoid','rectus abdominis'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('bm_t',-80)),'X'); rot('neck',R(OPT.get('bm_nk',16)),'X'); upd(); sm=_shmid(); P=PB['pelvis'].head.copy(); r=OPT.get('bm_r0',0.565)+(OPT.get('bm_r1',0.25)-OPT.get('bm_r0',0.565))*e
        move('pelvis',P+Vector((0,BY+OPT.get('bm_y0',0.0)+OPT.get('bm_dy',0.09)*e-sm.y,BZ-r-sm.z)))
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,-6+16*e,0)
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.06,OPT.get('bm_hy',0.42),0.90)); aim('shin'+s,(-sgn*0.02,-0.96,OPT.get('bm_sz',0.05))); aim('foot'+s,(0,-0.55,0.83)); aim('toe'+s,(0,-0.45,0.89))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*OPT.get('bm_x',0.30),BY,BZ),(sgn*0.8,0.35,-1.0),(0,-1,0.1),bar=(1,0,0),via=(0,-0.2,1))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('bm_cam',((2.6,Y0-2.35,1.60),(0.0,Y0-0.10,1.42),36))))

@ex
def cat_stretch():
    # Cat_Stretch: on hands and knees; pull the stomach in and round the lower, middle and upper back toward the ceiling, the head dropping, hold, return
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10,1.60)
    activate(('longissimus','iliocostalis','multifidus'),('transverse part of&trapezius','rhomboid','latissimus dorsi','rectus abdominis'),through=ERECT); C_={}
    def torso(e,x=(0.0,0.0)):
        reset(); rot('pelvis',R(88-OPT.get('ct_pl',32)*e),'X'); move('pelvis',(0,Y0+0.30,0.52)); c=OPT.get('ct_c',22)*e
        for b,k in (('spine1',0.9),('spine2',1.0),('spine3',0.9),('chest',0.7)): rot(b,R(c*k+x[0]*k),'X')
        rot('neck',R(-14+44*e),'X'); upd()
    def pose(p):
        e=smooth(p); torso(e); L1=PB['thighL'].bone.length; hm=(PB['thighL'].head+PB['thighR'].head)/2; sm=_shmid()
        if 'KY' not in C_: P=PB['pelvis'].head.copy(); C_['KY']=hm.y+0.01; C_['HY']=sm.y-0.02
        KZ=0.062; dy=OPT.get('ct_dy',0.02)*e; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,C_['KY']-0.01+dy-hm.y,KZ+math.sqrt(L1*L1-(0.01-dy)**2)-hm.z))); upd()
        for sgn,s in ((1,'L'),(-1,'R')): k=Vector((sgn*0.11,C_['KY'],KZ)); aim('thigh'+s,k-PB['thigh'+s].head); aim('shin'+s,(0,1,0.03)); aim('foot'+s,(0,0.96,-0.28)); aim('toe'+s,(0,1,0.0))
        for sgn,s in ((1,'L'),(-1,'R')): _flat_palm(s,sgn,Vector((sgn*0.19,C_['HY'],0.06)),Vector((sgn*0.06,-1,0)).normalized(),Vector((0,0,-1)),lambda q:q.z-0.012-0.022,(sgn*0.4,1.0,0.3),(0,1,0),bar=(1,0,0))
        if OPT.get('ctdbg'): sm=_shmid(); print('CT %.2f'%p,'reach',[round((PB['hand'+s].head-PB['upper'+s].head).length,3) for s in 'LR'],'sh',round(sm.z,3))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ct_cam',((2.55,Y0-1.05,1.20),(0.0,Y0+0.05,0.36),40))))
