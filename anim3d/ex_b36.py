# ex_b36.py — batch 36 (app партія 37; exec'd by ex_an.py after ex_b35.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def chair_squat():
    # Chair_Squat: smith bar across the back of the shoulders, feet about 45 cm in front of the bar line, shoulder width, toes a little out;
    # sit back and down as onto a chair until the thighs are about parallel, keeping the shins near vertical, stand back up
    OPT.setdefault('sm_fy',OPT.get('ch_fy',0.36)); OPT.setdefault('sm_lean',OPT.get('ch_lean',10)); OPT.setdefault('sm_dz',OPT.get('ch_dz',0.30)); OPT.setdefault('sm_z0',OPT.get('ch_z0',0.76)); OPT.setdefault('sm_y0',OPT.get('ch_y0',-0.10))      # user: the feet left the floor at the top (5.7 cm, legs short of the forward feet): hips start 12 cm nearer the feet
    r=smith_squat(); r['cam']=tuple(OPT.get('ch_cam',((2.55,Y0-2.05,1.40),(0.0,Y0+0.0,0.85),38))); return r

@ex
def deficit_deadlift():
    # Deficit_Deadlift: standing on a low platform (about 5 cm), bar over the middle of the feet, hip-width stance, overhand grip a shoulder
    # width apart; from the floor (a longer pull than a normal deadlift) drive up to standing, lower back to the floor
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus','rectus femoris','vastus'),('adductor magnus','longissimus','iliocostalis','multifidus','descending part of&trapezius','latissimus dorsi'),through=ERECT)
    DH=OPT.get('dd_h',0.05); bb=barbell(0.225,1.05,1); box('dplat',(0,Y0-0.05,DH/2),(0.80,0.62,DH),PAD,None,0.004)
    def pose(p):
        e=smooth(p); pz=DH+(0.52-OPT.get('dd_dz',0.035))*(1-e)+0.815*e; py=Y0+(0.20+OPT.get('dd_dy',0.02))*(1-e); reset(); zb=0.225*(1-e)+(0.73+DH)*e
        rot('pelvis',math.acos(max(-1.0,min(1.0,(zb+OPT.get('dd_sd',0.572)-pz)/0.507))),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-28*(1-e)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.14,Y0-0.03,DH+0.068),(sgn*0.10,-1,0.05),(sgn*0.10,-0.93,-0.36))
        z=zb+OPT.get('dd_cz',0.0)*e; y=(Y0-0.115)*(1-e)+(Y0-0.165)*e-0.035*math.sin(math.pi*e)
        for s_ in 'LR':           # the bar slides up the front of the legs, never through them
            for b_,r_ in (('thigh',0.09),('shin',0.095)):
                a_=PB[b_+s_].head; t_=PB[b_+s_].tail
                if min(a_.z,t_.z)<=z<=max(a_.z,t_.z): k_=(z-a_.z)/(t_.z-a_.z+1e-9); y=min(y,a_.y+(t_.y-a_.y)*k_-r_-0.05)
        c=Vector((0,y,z)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.29,0,0)),(sgn*0.5,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        if OPT.get('dddbg'): print('DD err',tuple(round(x,3) for x in (g['L']-c-Vector((0.29,0,0)))),'sh-c',round((PB['upperL'].head-c-Vector((0.29,0,0))).length,3))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('dd_cam',((2.75,Y0-1.95,1.30),(0.0,Y0+0.05,0.70),36))))

@ex
def good_morning_off_pins():
    # Good_Morning_off_Pins: bar resting on the safety pins of a rack at about stomach height; bent over under it, the bar across the rear of
    # the shoulders, knees soft, back flat and tight, torso near parallel to the floor; drive the hips forward and lift the torso to standing,
    # lower the bar back down onto the pins
    OPT.setdefault("devmax",50)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    bb=barbell(0.20,1.05,1); built={}
    def body(e):
        reset(); pz=0.83-0.05*e; py=Y0+0.02+0.17*e
        rot('pelvis',R(4+OPT.get('gp_hip',70)*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(OPT.get('gm_neck',2)-14*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.2,-1,0.05),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized(); return Tc,c,ax
    def pose(p):
        e=1.0-smooth(p)      # p=0: bent over with the bar on the pins
        if 'pin' not in built:
            ys=[];zs=[]
            for k_ in range(11): c_=body(k_/10)[1]; ys.append(c_.y); zs.append(c_.z)
            Tc,c,ax=body(1.0); built['pin']=c.copy(); y0_=min(ys)-0.12; y1_=max(ys)+0.12; zp=c.z-0.0145-0.02
            if OPT.get('gpdbg'): print('GP bar y %.3f..%.3f z %.3f..%.3f pin top %.3f'%(min(ys),max(ys),min(zs),max(zs),zp+0.02))
            for sx in (1,-1):      # power rack: posts in front of and behind the whole bar path (one post at c.y+0.10 stood in the path and the bar went through it; user)
                for y_ in (y0_,y1_): box('upr',(sx*0.62,y_,0.90),(0.07,0.07,1.80),STEEL)
                box('ubase',(sx*0.62,(y0_+y1_)/2,0.03),(0.12,y1_-y0_+0.12,0.06),STEEL)
                box('pin',(sx*0.62,(y0_+y1_)/2,zp),(0.05,y1_-y0_,0.04),STEEL)      # safety pin just under the bar at the bottom, post to post
            for y_ in (y0_,y1_): box('utop',(0,y_,1.80),(1.31,0.07,0.07),STEEL)
        Tc,c,ax=body(e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('gp_cam',((1.6,Y0-2.9,1.55),(0.0,Y0-0.15,0.98),34))))

@ex
def front_raise_and_pullover():
    # Front_Raise_And_Pullover: lying on a flat bench, barbell in an overhand grip about 38 cm wide resting on the upper thighs, arms straight
    # with a soft elbow; raise it in a half circle over the chest and on behind the head until the arms are level with the floor and the
    # palms face the ceiling (about 180 deg), then bring it back the same way to the thighs
    OPT.setdefault('pronfix',1); OPT.setdefault('shr',[0.06,0.13])
    activate(('latissimus dorsi','sternocostal head of pectoralis major','clavicular part of&deltoid'),('long head of triceps brachii','serratus anterior','teres major','clavicular head of pectoralis major'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.25,BT); bb=barbell(0.11,0.62,1)
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        a=R(-OPT.get('fr_a0',78)+OPT.get('fr_rng',162)*e); Rr=OPT.get('fr_r',0.585)      # -86: bar on the thighs, 0: over the chest, 84: behind the head, arms level
        sm=_shmid(); d=Vector((0,math.sin(a),math.cos(a))); H=sm+d*Rr; t=Vector((0,math.cos(a),-math.sin(a)))
        for sgn,s in ((1,'L'),(-1,'R')):
            pole=Vector((sgn*1.0,OPT.get('fr_py',0.0),OPT.get('fr_pz',-0.3))) if OPT.get('fr_tw') is None else Vector((sgn*1.0,0,0))+t*OPT.get('fr_pt',0.3)
            g[s]=arm(s,sgn,H+Vector((sgn*0.19,0,0)),tuple(pole),-t,sq=0.03,bar=(1,0,0),tw=R(OPT['fr_tw']) if OPT.get('fr_tw') is not None else None,via=(0,0,1) if OPT.get('fr_via',1) else None)      # via straight up: the arm swings in the sagittal plane (from the feet side to the head side the shortest turn was ambiguous, so the humerus rolled and the forearm spun 172->53; user)      # palms down on the thighs, toward the feet over the chest, up behind the head
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('fr_cam',((2.55,YH-1.25,1.55),(0.0,YH+0.30,0.70),42))))

@ex
def kneeling_squat():
    # Kneeling_Squat: kneeling on a mat behind the bar, bar racked across the back of the shoulders, blades squeezed; looking forward, sit
    # back with the hips until the glutes touch the calves, then drive the hips forward back to tall kneeling
    OPT.setdefault("devmax",50)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus'),('rectus femoris','vastus','adductor magnus','longissimus','iliocostalis'),through=ERECT)
    floor_mat(Y0+0.15); bb=barbell(0.20,1.05,1); built={}
    def body(e):
        reset(); phi=R(OPT.get('ks_p0',4)+OPT.get('ks_rng',54)*e)      # thigh angle back from vertical about the knee on the mat
        rot('pelvis',R(OPT.get('ks_l0',4)+OPT.get('ks_lean',22)*e),'X'); move('pelvis',(0,Y0,0.47)); upd()
        if 'K' not in built:
            for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0+0.36,OPT.get('kn_az',0.085)),(0,-1,-1.2),tuple(OPT.get('kn_fd',(0,0.97,-0.25)))); aim('toe'+s,tuple(OPT.get('kn_td',(0,1,0.0))))
            built['K']=(PB['shinL'].head+PB['shinR'].head)/2; built['lt']=PB['thighL'].bone.length
        Hm=(PB['thighL'].head+PB['thighR'].head)/2; Ht=built['K']+Vector((0,math.sin(phi),math.cos(phi)))*built['lt']
        move('pelvis',PB['pelvis'].head+(Ht-Hm)); upd(); rot('neck',R(-OPT.get('ks_nk',16)*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0+0.36,OPT.get('kn_az',0.085)),(sgn*OPT.get('ks_px',0.2)*e,-1,-1.2),tuple(OPT.get('kn_fd',(0,0.97,-0.25)))); aim('toe'+s,tuple(OPT.get('kn_td',(0,1,0.0))))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized(); return Tc,c,ax
    def pose(p):
        e=smooth(p); Tc,c,ax=body(e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        if OPT.get('ksdbg'): print('KS knee',tuple(round(x,3) for x in PB['shinL'].head),'hip',tuple(round(x,3) for x in PB['thighL'].head),'heel',tuple(round(x,3) for x in PB['shinL'].tail))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ks_cam',((2.65,Y0-1.75,1.25),(0.0,Y0+0.15,0.65),38))))

@ex
def smith_machine_leg_press():
    # Smith_Machine_Leg_Press: lying on the back on a mat under a smith bar set a couple of feet off the floor, middle of the feet on the bar,
    # knees tucked toward the chest; drive through the feet to push the bar straight up, extending hips and knees without locking out,
    # lower it back under control
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','long head of biceps femoris','semitendinosus','soleus','gastrocnemius'))
    YH=Y0+0.10; PZ=OPT.get('sl_pz',0.14); floor_mat(YH+0.35,L=2.1); bb=barbell(0.20,1.05,1); built={}
    sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(8),'X'); upd()
        hm=(PB['thighL'].head+PB['thighR'].head)/2
        if 'by' not in built:
            built['by']=hm.y+OPT.get('sl_by',0.10); _smith_frame(built['by'])
        by=built['by']; bz=OPT.get('sl_z0',0.645)+OPT.get('sl_dz',0.295)*e      # the smith bar runs straight up and down only
        for sgn,s in ((1,'L'),(-1,'R')):      # mid-foot on the bar: soles up under it, toes toward the head
            leg(s,sgn,(sgn*OPT.get('sl_fx',0.13),by-0.05,bz-0.0145-0.075),(sgn*OPT.get('sl_kx',0.04),1.0,0.6),(0,0.97,0.10))      # knees track straight over the feet: the knees pushed out (pole x 0.25) needed a 30 deg thigh roll and the shins looked twisted (user)
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); arm(s,sgn,Vector((sgn*0.33,hip.y+0.18,OPT.get('sl_hz',0.075))),(sgn*1.0,0.2,0.3),(0,0,-1),grab=False,curl=FLAT); flat_hand(s,(sgn*0.15,-1,-0.05))      # palms flat on the mat by the hips, fingers toward the feet
        if OPT.get('sldbg2'): print('SLP bar',round(bz,3),'ankle',tuple(round(x,3) for x in PB['shinL'].tail),'knee',tuple(round(x,3) for x in PB['shinL'].head),'hip',tuple(round(x,3) for x in hm))
        return dict(c=Vector((0,by,bz)))
    def update(st_,p):
        c=st_['c']; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sl_cam',((1.60,Y0-2.36,1.10),(0.0,Y0+0.20,0.50),38))))

@ex
def wide_grip_decline_bb_pullover():
    # Wide-Grip_Decline_Barbell_Pullover: lying on a decline bench, legs locked under the rollers, barbell held wider than the shoulders in an
    # overhand grip with the arms straight up over the chest; keeping the arms straight, lower the bar in an arc behind the head until the
    # arms are in line with the torso, then pull it back over the chest
    OPT.setdefault('pronfix',1); OPT.setdefault('shr',[0.06,0.13])
    activate(('latissimus dorsi','sternocostal head of pectoralis major'),('long head of triceps brachii','serratus anterior','teres major','clavicular part of&deltoid'))
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a); bb=barbell(0.20,1.05,1)
    def pose(p):
        e=smooth(p); kc,ac=body(); g={}
        ph=R(OPT.get('wp_a0',2)+OPT.get('wp_rng',94)*e); Rr=OPT.get('wp_r',0.56)      # arm angle from vertical toward the head end (the bench falls 18 deg that way)
        sm=_shmid(); d=Vector((0,math.sin(ph),math.cos(ph))); H=sm+d*Rr; t=Vector((0,math.cos(ph),-math.sin(ph)))
        for sgn,s in ((1,'L'),(-1,'R')):      # wide hands: the reach is split between the outward offset and the arc (from the shared centre the wide grip was 4 cm out of reach)
            sh=PB['upper'+s].head.copy(); ox=sgn*OPT.get('wp_gx',0.40)-sh.x; L=math.sqrt(max(0.01,Rr*Rr-ox*ox))
            g[s]=arm(s,sgn,Vector((sgn*OPT.get('wp_gx',0.40),sm.y+d.y*L,sm.z+d.z*L)),(sgn*1.0,0.0,-0.3),-t,sq=0.03,bar=(1,0,0))
        return dict(g=g,kc=kc,ac=ac)
    def update(st_,p): upd_bar(bb)(st_,p); rollers(st_['kc'],st_['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wp_cam',((2.75,YH-1.35,1.45),(0.0,YH+0.40,0.70),40))))

@ex
def press_sit_up():
    # Press_Sit-Up: lying back on an ab (decline) bench with the legs locked under the rollers and a barbell resting on the chest; curl up as
    # in a sit-up and at the same time press the bar to arm's length overhead, then lower back down with the bar returning to the chest
    OPT.setdefault('pronfix',1)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','clavicular part of&deltoid','triceps brachii','acromial part of deltoid'))
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a); bb=barbell(0.15,0.80,1); built={}
    def pose(p):
        e=smooth(p)
        if 'kc' not in built: built['kc'],built['ac']=body(); built['A']={s:PB['shin'+s].tail.copy() for s in 'LR'}
        reset(); rot('pelvis',R(-90)-a+R(OPT.get('ps_hip',48))*e,'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(6+8*e),'X')
        for b,k in (('spine2',OPT.get('ps_s2',10)),('spine3',OPT.get('ps_s3',12)),('chest',OPT.get('ps_c',10))): rot(b,R(k*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,built['A'][s],(sgn*0.05,-0.6,1.0),(sgn*0.05,-0.80,-0.60))      # feet stay hooked under the fixed rollers
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized(); sm=_shmid()
        th=R(-OPT.get('ps_t0',26)+OPT.get('ps_trng',96)*e); L=OPT.get('ps_l0',0.25)+(OPT.get('ps_l1',0.565)-OPT.get('ps_l0',0.25))*e      # bar angle about the shoulders: on the lower chest -> overhead in line with the torso
        H=sm+(fw*math.cos(th)+up*math.sin(th))*L; g={}
        pd=(fw*math.sin(th)-up*math.cos(th)).normalized()      # palm turns rigidly with the arm: toward the feet with the arms square to the torso, forward overhead
        for sgn,s in ((1,'L'),(-1,'R')):
            ax=(Tc@Vector((1,0,0))).normalized(); g[s]=arm(s,sgn,H+ax*sgn*OPT.get('ps_gx',0.25),(Tc@Vector((sgn*1.0,OPT.get('ps_py',0.15),OPT.get('ps_pz',-0.6)+0.3*e))),pd,sq=0.04,bar=tuple(ax))
        return dict(g=g)
    def update(st_,p): upd_bar(bb)(st_,p); rollers(built['kc'],built['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ps_cam',((2.75,YH-1.35,1.50),(0.0,YH+0.30,0.85),40))))

@ex
def barbell_rollout_from_bench():
    # Barbell_Rollout_from_Bench: a loaded barbell on the floor just past the end of a flat bench; kneeling on the bench with a medium to narrow
    # grip on the bar; extend through the hips and roll the bar forward, the shoulders flexing so the bar travels out past the head with the
    # arms straight; roll back by pulling the hips back over the knees
    OPT.setdefault('pronfix',1)
    BT=OPT.get('rb_bt',0.44); YK=Y0+0.40; WR=0.20; KZ=BT+0.055
    flat_bench(YK+0.55,BT,L=1.20); bb=barbell(WR,0.80,1)
    activate(('rectus abdominis','external oblique'),('internal oblique','latissimus dorsi','long head of triceps brachii','serratus anterior','iliacus','psoas'))
    C_={}; lu,lf=_arm_len(); ch=_chord(lu,lf,OPT.get('rb_flex',6)); lt,ls=PB['thighL'].bone.length,PB['shinL'].bone.length
    def body(a,b):
        """a: thigh angle above the bench top, b: torso angle above the horizontal (both toward -Y)"""
        reset(); rot('pelvis',R(90)-b,'X'); move('pelvis',(0,Y0,ZH)); rot('spine3',R(OPT.get('rb_round',4)),'X'); rot('neck',R(-OPT.get('rb_neck',14)),'X')
        upd(); Hm=(PB['thighL'].head+PB['thighR'].head)/2; Ht=Vector((0,YK,KZ))+Vector((0,-math.cos(a),math.sin(a)))*lt
        P=PB['pelvis'].head.copy(); move('pelvis',P+(Ht-Hm)); upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.11,YK+ls*0.985,BT+0.068),(sgn*0.05,-1.0,-1.0),(sgn*0.03,0.96,-0.28))      # shins along the bench top, tops of the feet down
        return _shmid()
    def pose(p):
        e=smooth(p); a0=R(OPT.get('rb_a0',80)); a1=R(OPT.get('rb_a1',-10))
        if 'b0' not in C_:      # start: arms near vertical down to the bar
            C_['b0']=_bis(lambda b: body(a0,b).z,R(-85),R(60),WR+ch*math.cos(R(OPT.get('rb_g0',8))))
        a=a0+(a1-a0)*e; b=C_['b0']+(a1+R(OPT.get('rb_pike',3))-C_['b0'])*e
        sh=body(a,b); cg=max(-1.0,min(1.0,(sh.z-WR)/ch)); gm=math.acos(cg); yw=sh.y-ch*math.sin(gm)
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,(sgn*OPT.get('rb_gx',0.17),yw,WR),(sgn*0.3,0.6,0.3),Vector((0,1,0)).lerp(Vector((0,0.25,-1)),e).normalized(),sq=0.04,bar=(1,0,0),via=(tf('chest').to_3x3()@Vector((0,-1,0))),roll=OPT.get('ar_roll',35))
        if OPT.get('rbdbg'): print('RB b0',round(math.degrees(C_['b0']),1),'sh',tuple(round(x,3) for x in sh),'yw',round(yw,3),'gm',round(math.degrees(gm),1))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('rb_cam',((2.35,Y0-2.35,1.65),(0.0,Y0-0.30,0.40),36))))

@ex
def leverage_deadlift():
    # Leverage_Deadlift: standing between the two handles of a plate-loaded lever deadlift machine; hips down, chest up, eyes forward, hands on
    # the low handles (palms in); stand up driving through the heels, the handles rising on the levers' arc; lower back under control
    OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','rectus femoris','vastus','long head of biceps femoris','semitendinosus','semimembranosus'),('adductor magnus','longissimus','iliocostalis','multifidus','descending part of&trapezius','flexor carpi'),through=ERECT)
    HX=OPT.get('ld2_hx',0.27); H0=OPT.get('ld2_h0',0.32); H1=OPT.get('ld2_h1',0.745); HY0=Y0-0.03; LX=HX+0.075
    ends={sgn:(Vector((sgn*LX,HY0,H0)),Vector((sgn*LX,HY0,H1))) for sgn in (1,-1)}      # outer ends of the handles at the bottom and the top
    piv={sgn:_lever_piv(*ends[sgn],Vector((sgn*LX,HY0-OPT.get('ld2_r',1.10),0.5)),2) for sgn in (1,-1)}      # pivot in front at the chord's mid height: a rigid lever, the handle bulges ~2 cm forward mid-lift
    for sgn in (1,-1):
        P=piv[sgn]; box('lpost',(P.x,P.y,P.z/2),(0.08,0.08,P.z),STEEL); box('lbase',(P.x,P.y+0.25,0.025),(0.10,0.80,0.05),STEEL); cyl('lpin',(P.x-0.06,P.y,P.z),(P.x+0.06,P.y,P.z),0.03,BOLT)
    box('lcross',(0,piv[1].y,0.025),(2*LX+0.10,0.10,0.05),STEEL)
    lv={sgn:beam('llev',(0,0,0),(0,0,1),0.06,STEEL) for sgn in (1,-1)}; hd={sgn:cyl('lhnd',(0,0,0),(0,0,1),RB,KNURL) for sgn in (1,-1)}
    arms_={sgn:beam('larm',(0,0,0),(0,0,1),0.04,STEEL) for sgn in (1,-1)}; horn={sgn:cyl('lhorn',(0,0,0),(0,0,1),0.025,STEEL) for sgn in (1,-1)}
    pl={sgn:cyl('lplate',(0,0,0),(0,0,1),0.20,IRON) for sgn in (1,-1)}; hub={sgn:cyl('lhub',(0,0,0),(0,0,1),0.045,BOLT) for sgn in (1,-1)}
    def pose(p):
        e=smooth(p); o=_lever_at(piv[1],*ends[1],e); hz=o.z; HY=o.y
        g=_side_dead(e,hz,HX,HY); return dict(g=g,e=e)
    def update(st_,p):
        e=st_['e']
        for sgn in (1,-1):
            o=_lever_at(piv[sgn],*ends[sgn],e); ax=(ends[sgn][0]-piv[sgn]).cross(ends[sgn][1]-piv[sgn]).normalized()
            setbeam(lv[sgn],piv[sgn],o+Vector((0,0.10,0)),ax)      # lever from the pivot back past the handle
            setcyl(hd[sgn],Vector((sgn*HX,o.y-0.075,o.z)),Vector((sgn*HX,o.y+0.075,o.z))); setbeam(arms_[sgn],Vector((sgn*HX,o.y+0.075,o.z)),o+Vector((0,0.10,0)),ax)
            hb=piv[sgn]+(o-piv[sgn])*0.55; setcyl(horn[sgn],hb,hb+Vector((sgn*0.30,0,0))); setcyl(pl[sgn],hb+Vector((sgn*0.10,0,0)),hb+Vector((sgn*0.14,0,0))); setcyl(hub[sgn],hb+Vector((sgn*0.095,0,0)),hb+Vector((sgn*0.145,0,0)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ld2_cam',((2.55,Y0-2.25,1.30),(0.0,Y0-0.25,0.65),38))))
