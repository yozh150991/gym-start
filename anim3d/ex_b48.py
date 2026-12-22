# batch 49: weighted jump squat, decline close-grip bench to skull crusher, band pull-through good morning, Smith pistol squat, Otis-up,
# cable seated lateral raise, decline reverse crunch, weighted sit-ups with bands, landmine 180s, battling ropes

def _ik_elbow(sh,H,lu,lf,pole):
    """two-bone elbow position for shoulder sh and hand H, bent toward pole"""
    d=H-sh; L=min(d.length,lu+lf-1e-4); dn=d.normalized()
    a=(lu*lu-lf*lf+L*L)/(2*L); h=math.sqrt(max(0.0,lu*lu-a*a))
    pv=Vector(pole); pv=(pv-pv.dot(dn)*dn).normalized()
    return sh+dn*a+pv*h

@ex
def weighted_jump_squat():
    # Weighted_Jump_Squat: a light barbell across the upper back, feet a little wider than the shoulders; dip into a partial squat and jump
    # explosively, land softly into a shallow squat and stand (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50)
    activate(('rectus femoris','vastus','gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'),('soleus','adductor magnus','longissimus'),through=ERECT)
    bb=barbell(0.16,1.0,1)
    SQ=[(0.0,0.0),(0.32,OPT.get('wj_sq',0.72)),(0.46,0.0),(0.62,0.0),(0.74,0.42),(0.90,0.05),(1.0,0.0)]      # partial squat depth
    AIR=[(0.0,0.0),(0.44,0.0),(0.47,0.02),(0.54,0.11),(0.61,0.02),(0.64,0.0),(1.0,0.0)]      # lift of the whole body (m)
    TOE=[(0.0,0.0),(0.40,0.0),(0.46,1.0),(0.60,1.0),(0.66,0.0),(1.0,0.0)]      # on the toes at take-off and in the air
    def pose(p):
        t=p%1.0; q=max(0.0,min(1.0,_cr(SQ,t))); h=max(0.0,_cr(AIR,t)); tp=max(0.0,min(1.0,_cr(TOE,t)))
        reset(); pz=0.82-0.34*q+h+0.09*tp; py=Y0+0.02+0.17*q
        rot('pelvis',R(4+32*q),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*q),'X'); rot('neck',R(-12*q),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=Vector((sgn*0.19,Y0-0.04+0.05*tp,0.073+h+OPT.get('js_tz',0.10)*tp)); fz=-0.36-0.55*tp
            leg(s,sgn,an_,knee_over_toes(s,sgn,tuple(an_),18) if h<0.01 else (sgn*0.3,-1,0.1),(sgn*0.24,-0.88+0.4*tp,fz))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wj_cam',((2.30,Y0-2.25,1.45),(0.0,Y0+0.05,0.98),40))))

@ex
def decline_cg_bench_skull():
    # Decline_Close-Grip_Bench_To_Skull_Crusher: legs hooked on a decline bench, close grip, bar over the chest on near-straight arms; lower
    # the bar to the lower chest with the elbows tucked and press it back up (first half), then with the upper arms still lower it in a half
    # circle toward the forehead and extend back up (second half) (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('sternocostal head of pectoralis major','clavicular part of&deltoid','anconeus'))
    bb=barbell(0.16,0.90,1)
    def pose(p):
        t=p%1.0; kc,ac=body(); g={}; lu,lf=_arm_len(); Tc=tf('chest')
        if t<0.5: kp=(1-math.cos(2*math.pi*t/0.5))/2; ks=0.0
        else: kp=0.0; ks=(1-math.cos(2*math.pi*(t-0.5)/0.5))/2
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((-sgn*0.10,OPT.get('dk_uy',0.12),1)).normalized(); E0=sh+u*lu; p0=math.atan2(u.y,u.z)
            ph=p0+R(OPT.get('dk_t0',18)+OPT.get('dk_rng',96)*ks); f=Vector((-sgn*0.05,math.sin(ph),math.cos(ph))).normalized(); E_=E0
            if kp>0.0:
                f0=Vector((-sgn*0.05,math.sin(p0+R(OPT.get('dk_t0',18))),math.cos(p0+R(OPT.get('dk_t0',18))))).normalized(); H0=E0+f0*lf
                Hb=Tc@Vector((sgn*OPT.get('dk_gx',0.14),-OPT.get('dk_by',0.268),OPT.get('dk_bz',1.17)))      # bar on the lower chest
                H=H0.lerp(Hb,kp); dn=(H0-sh).normalized(); p0v=(E0-sh)-(E0-sh).dot(dn)*dn
                pole=p0v.normalized().lerp(Vector((sgn*0.35,-0.55,-0.75)).normalized(),kp)      # the top bend plane blends into tucked elbows
                E_=_ik_elbow(sh,H,lu,lf,pole); f=(H-E_).normalized()
            pd=-f.cross(Vector((1,0,0))).normalized()
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.0,bar=(1,0,0),curl=CURL_RING,bend=(0,1,0))
        return dict(g=g,kc=kc,ac=ac)
    def update(st_,p): upd_bar(bb)(st_,p); rollers(st_['kc'],st_['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('dk_cam',((2.55,YH-0.95,1.55),(0.0,YH+0.12,0.75),44))))

@ex
def band_good_morning_pull_through():
    # Band_Good_Morning_Pull_Through: a band looped round a low post in front, the athlete steps back and puts the other end behind the neck,
    # hands holding it in front of the chest; hinge at the hips pushing the butt back with a flat back to about 90 deg, soft knees, then
    # drive the hips forward to stand
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    PY=Y0-OPT.get('gp_py',0.95); _bpost(0,PY,OPT.get('gp_h',0.62)); AZ=OPT.get('gp_h',0.62)-0.10
    tb=_tube('gpt',OPT.get('nb_r',0.009),BANDM); NP=_neck_path()
    def pose(p):
        e=smooth(p); reset(); pz=0.83-0.05*e; py=Y0+0.02+0.17*e
        rot('pelvis',R(4+OPT.get('gp_hip',80)*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-8-8*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,Y0-0.03,0.074),(sgn*0.2,-1,0.05),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); R3=Tc.to_3x3(); g={}; fw=(R3@Vector((0,-1,0))).normalized()
        nk={sgn:Tc@Vector((sgn*0.075,0.065,1.47)) for sgn in (1,-1)}      # band across the back of the neck / upper traps
        sp={sgn:Tc@Vector((sgn*0.13,-0.03,1.515)) for sgn in (1,-1)}      # over the top of each shoulder
        an={sgn:Vector((sgn*0.03,PY+0.045,AZ)) for sgn in (1,-1)}      # loop round the post
        fi={}
        for sgn,s in ((1,'L'),(-1,'R')):
            fi[sgn],g[s]=_collar_grip(sgn,s,Tc,R3,sp[sgn])      # fists hold the band at the collarbones like rucksack straps
        return dict(g=g,an=an,fi=fi,Tc=Tc.copy())
    def update(st_,p):
        en,fi,Tc=st_['an'],st_['fi'],st_['Tc']; nk=[Tc@q for q in NP]      # one continuous band: anchor -> left fist -> over the shoulder, round the back of the neck -> right fist -> anchor
        _set_tube(tb,[en[1],fi[1]]+nk+[fi[-1],en[-1]],closed=True)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('gp_cam',((2.75,Y0-2.05,1.45),(0.0,Y0-0.30,0.85),40))))

@ex
def smith_machine_pistol_squat():
    # Smith_Machine_Pistol_Squat: Smith bar on the upper back, the standing foot about 30 cm ahead of the bar line, the other leg held straight
    # in front off the floor; sit down on the one leg as low as flexibility allows, pause, drive back up through the heel; the bar runs
    # straight down the rails
    OPT.setdefault('devmax',50)
    activate(('rectus femoris&left','vastus&left','gluteus maximus&left'),('adductor magnus&left','soleus&left','iliacus&right','psoas&right','rectus femoris right'),through=ERECT)
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    FY=OPT.get('sp_fy',0.26); YB=Y0+OPT.get('sp_yb',0.05)
    def body(py,e):
        reset(); pz=0.80-OPT.get('sp_dz',0.36)*e
        rot('pelvis',R(OPT.get('sp_l0',0)+OPT.get('sp_lean',24)*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*e),'X'); rot('neck',R(-4-8*e),'X')
        an_=(0.08,Y0-FY,0.073); leg('L',1,an_,knee_over_toes('L',1,an_,12),(0.20,-0.93,-0.36))
        hip=PB['thighR'].head.copy(); a=R(OPT.get('sp_a0',34)+OPT.get('sp_a1',56)*e)      # free leg straight in front, higher as the hips drop
        d=Vector((-0.04,-math.sin(a),-math.cos(a))); leg('R',-1,hip+d*0.80,(-0.1,-0.3,1.0),(-0.05,-math.cos(a)*0.5-math.sin(a)*0.9,math.sin(a)*0.5-math.cos(a)*0.9))
        Tc=tf('chest'); return Tc,Tc@Vector((0,0.045,1.395))
    def pose(p):
        e=smooth(p)
        _bis(lambda py:body(py,e)[1].y,Y0-0.30,Y0+0.45,YB)      # the pelvis slides so the bar stays on the rail line
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if 'rails' not in st0: st0['rails']=1; _smith_frame(YB)
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    def update(st_,p):
        place(bb,st_['c'],st_['ax'])
        for sx in (1,-1): sl[sx].location=(sx*0.66,st_['c'].y,st_['c'].z)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sp_cam',((2.85,Y0-1.35,1.30),(0.0,Y0+0.05,0.80),36))))

@ex
def otis_up():
    # Otis-Up: lying on a mat, knees bent and feet anchored, a plate held on the chest with both hands; curl up into a sit-up and press the
    # plate up as you rise so it is overhead at the top, return the plate to the chest on the way down without lying all the way back
    OPT.setdefault('pronfix',1); OPT.setdefault('supmax',12)
    YH=Y0; PZ=0.142; floor_mat(YH+0.15)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','internal oblique','clavicular part of&deltoid','triceps brachii'))
    PR=OPT.get('ou_pr',0.17); pl=_plate(PR,0.03); C_={}
    def pose(p):
        e0=OPT.get('ou_e0',0.12); e=e0+(1-e0)*smooth(p); c=min(1.0,e/0.45); h=max(0.0,(e-0.25)/0.75)      # never back flat on the floor
        supine(PZ,YH); upd(); H0=(PB['thighL'].head+PB['thighR'].head)/2
        if 'A' not in C_: C_['A']=H0.y-OPT.get('su_feet',0.40)
        supine(PZ,YH,OPT.get('ou_hip',54)*h); upd(); H1=(PB['thighL'].head+PB['thighR'].head)/2
        P=PB['pelvis'].head.copy(); move('pelvis',P+(H0-H1)+Vector((0,0,0.015*h))); upd()
        for b,k in (('spine2',9),('spine3',12),('chest',10)): rot(b,R(k*c),'X')
        rot('neck',R(OPT.get('ou_n0',24)-10*c),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,C_['A'],0.079),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized(); ax=(Tc@Vector((1,0,0))).normalized(); sm=_shmid()
        k=max(0.0,min(1.0,(e-e0)/(1-e0))); kk=smooth(k)
        th=R(-OPT.get('ou_t0',28)+OPT.get('ou_trng',100)*kk); L=OPT.get('ou_l0',0.27)+(OPT.get('ou_l1',0.56)-OPT.get('ou_l0',0.27))*kk
        dr=(fw*math.cos(th)+up*math.sin(th)); H=sm+dr*L; n=dr.normalized(); g={}
        tg=n.cross(ax).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,H+ax*sgn*(PR-0.005),Tc@Vector((sgn*1.0,0.15,-0.6+0.3*kk)),-ax*sgn,sq=0.03,bar=tuple(tg))      # fingers round the rim, palms in
        return dict(g=g,H=H,n=n)
    def update(st_,p): _set_plate(pl,st_['H'],st_['n'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ou_cam',((2.45,YH-1.35,1.30),(0.0,YH+0.12,0.45),40))))

@ex
def cable_seated_lateral_raise():
    # Cable_Seated_Lateral_Raise: sitting on the end of a flat bench set between two low pulleys, feet ahead of the knees, torso bent forward
    # onto the thighs; the left hand holds the right cable and the right hand the left, the cables crossing under the knees, soft elbows; raise
    # the arms out to the sides until they are level with the floor, lower them
    OPT.setdefault('pronfix',1)
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT)
    activate(('scapular spinal part of deltoid','acromial part of deltoid'),('transverse part of&trapezius','rhomboid','infraspinatus','teres minor'))
    TY=YH-OPT.get('cs_ty',0.30); st={}; pp={}
    for sx in (1,-1): st[sx],pp[sx]=_side_tower(sx,TY+0.10,OPT.get('cs_pz',0.12))
    hd={s:cyl('csh'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}; cb2={s:cable((0,0,0),(0,0,1)) for s in 'LR'}; L0={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('cs_hip',62)),'X'); move('pelvis',(0,YH,BT+OPT.get('cs_pz0',0.145))); spine(OPT.get('cs_sp',20)); rot('neck',R(-24),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,YH-OPT.get('cs_fy',0.52),0.080),(sgn*0.1,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); a=R(OPT.get('cs_a0',12)+OPT.get('cs_rng',76)*e); L=OPT.get('cs_L',0.56)
            w=sh+Vector((sgn*math.sin(a)*L,OPT.get('cs_wy',0.14),-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.3,0.6,0.3+0.4*e),Vector((-sgn,0,0)).lerp(Vector((0,0,-1)),e),sq=0.04)
        G={}
        for sgn,s in ((1,'L'),(-1,'R')): kn=PB['shin'+s].head; G[s]=Vector((sgn*0.13,kn.y+OPT.get('cs_gy',0.08)+(0.0 if s=='L' else 0.015),kn.z-OPT.get('cs_gz',0.10)))      # the cable bends under the knee on its own side
        return dict(g=g,G=G)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); P_=pp[-sgn]; G_=st_['G'][s]; setcyl(cb[s],gp,G_); setcyl(cb2[s],G_,P_); L=(G_-gp).length+(P_-G_).length      # crossed: each hand to the far pulley
            if s not in L0: L0[s]=L
            st[-sgn].set(max(0.0,(L-L0[s])*0.6))
    return dict(F=-0.005,pose=pose,update=update,cam=tuple(OPT.get('cs_cam',((1.95,Y0-2.85,1.55),(0.0,Y0+0.0,0.70),40))))

def _hu_bench(YH,PZ,a):
    """bench inclined head-up with a grip bar across its top end; returns the torso dir t, the down normal n and the grip bar centre"""
    t=Vector((0,math.cos(a),math.sin(a))); n=Vector((0,math.sin(a),-math.cos(a))); PH=Vector((0,YH,PZ))
    c=PH+n*0.162+t*0.40; box('pad',c,(0.29,1.10,0.08),PAD,(a,0,0)); box('spine',c+n*0.07,(0.07,1.02,0.05),STEEL,(a,0,0))
    for tt in (-0.06,0.88):
        q=PH+n*0.232+t*tt; box('post',(0,q.y,q.z/2),(0.06,0.06,q.z),STEEL); box('foot',(0,q.y,0.025),(0.50,0.06,0.05),STEEL)
        for sx in (1,-1): box('cap',(sx*0.25,q.y,0.025),(0.045,0.07,0.056),RUB)
    hb=PH+t*OPT.get('dr_ht',0.95)+n*OPT.get('dr_hn',-0.10); cyl('hbar',hb+Vector((-0.22,0,0)),hb+Vector((0.22,0,0)),0.016,STEEL)
    for sx in (1,-1): cyl('hup',hb+Vector((sx*0.21,0,0)),PH+t*0.92+n*0.20+Vector((sx*0.12,0,0)),0.014,STEEL)
    return t,n,hb

@ex
def decline_reverse_crunch():
    # Decline_Reverse_Crunch: lying on the back on a bench set head-up, hands gripping the top of the bench behind the head; legs held out
    # level with the floor, knees slightly bent and together; pull the knees in to the chest rolling the pelvis back off the bench, hold,
    # return the legs to level
    OPT.setdefault('pronfix',1)
    YH=Y0+0.05; PZ=OPT.get('dr_pz',0.66); a=R(OPT.get('dr_ang',22)); t_,n_,hb=_hu_bench(YH,PZ,a)
    activate(('rectus abdominis',),('external oblique','iliacus','psoas','internal oblique'))
    def ang(d): return Vector((0,math.cos(R(d)),math.sin(R(d))))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90)+a,'X'); move('pelvis',(0,YH,PZ)); upd()
        piv=PB['spine2'].head.copy(); c=-R(OPT.get('dr_curl',38))*e
        PB['pelvis'].matrix=Matrix.Translation(piv)@Matrix.Rotation(c,4,'X')@Matrix.Translation(-piv)@PB['pelvis'].matrix; upd()
        rot('spine2',-c*0.8,'X'); rot('neck',R(OPT.get('dr_neck',12)+8*e),'X')
        ph=OPT.get('dr_f0',182)-OPT.get('dr_frng',114)*e; ps=ph+OPT.get('dr_b0',10)+OPT.get('dr_brng',138)*e      # thigh / shin angles in the side plane (deg, 0 = toward the head)
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,ang(ph)+Vector((sgn*0.02,0,0))); aim('shin'+s,ang(ps)); aim('foot'+s,ang(ps-48)); aim('toe'+s,ang(ps-40))
        upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,hb+Vector((sgn*OPT.get('dr_gx',0.15),0,0)),Vector((sgn*1.0,-0.3,0.5)),Vector(tuple(OPT.get('dr_pd',(0,0.6,-0.8)))),sq=0.04,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('dr_cam',((2.55,YH-1.25,1.35),(0.0,YH+0.10,0.75),42))))

@ex
def weighted_situps_bands():
    # Weighted_Sit-Ups_-_With_Bands: bands looped round the base of a decline (ab) bench at the head end, legs hooked under the rollers; the
    # handles held at the collarbones, palms toward the body, hands still all the way; sit up until the torso is upright, lower back down
    OPT.setdefault('pronfix',1)
    activate(('rectus abdominis','iliacus','psoas'),('external oblique','internal oblique','rectus femoris'))
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a); built={}
    t_=Vector((0,math.cos(a),-math.sin(a))); n_=Vector((0,-math.sin(a),-math.cos(a))); q=Vector((0,YH,PZ))+n_*0.232+t_*0.84
    AN={sgn:Vector((sgn*OPT.get('wb_ax',0.48),q.y,0.05)) for sgn in (1,-1)}
    box('wbbase',(0,q.y,0.045),(2*OPT.get('wb_ax',0.48)+0.06,0.05,0.05),STEEL)      # cross bar under the bench: the bands are tied to its ends
    bd={s:cyl('wbb'+s,(0,0,0),(0,0,1),0.008,BANDM) for s in 'LR'}; hd={s:cyl('wbh'+s,(0,0,0),(0,0,0.1),0.016,PAD) for s in 'LR'}
    def pose(p):
        e=smooth(p)
        if 'kc' not in built: built['kc'],built['ac']=body(); built['A']={s:PB['shin'+s].tail.copy() for s in 'LR'}
        reset(); rot('pelvis',R(-90)-a+R(OPT.get('wb_hip',70))*e,'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(6+8*e),'X')
        for b,k in (('spine2',OPT.get('wb_s2',10)),('spine3',OPT.get('wb_s3',12)),('chest',OPT.get('wb_c',10))): rot(b,R(k*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,built['A'][s],(sgn*0.05,-0.6,1.0),(sgn*0.05,-0.80,-0.60))      # feet stay hooked under the fixed rollers
        Tc=tf('chest'); R3=Tc.to_3x3(); g={}; ax=(R3@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Tc@Vector((sgn*OPT.get('wb_hx',0.27),-OPT.get('wb_hy',0.15),OPT.get('wb_hz',1.42)))      # fists just outside the shoulders: the stretched band runs straight to the bench
            g[s]=arm(s,sgn,w,R3@Vector((sgn*0.5,0.2,-1.0)),R3@Vector((-sgn,0,0)),sq=0.03,bar=tuple(R3@Vector((0,1,0))))
        fb=(R3@Vector((0,1,0))).normalized()
        return dict(g=g,fb=fb)
    def update(st_,p):
        fb=st_['fb']
        for sgn,s in ((1,'L'),(-1,'R')): gp=st_['g'][s]; setcyl(hd[s],gp-fb*0.06,gp+fb*0.06); setcyl(bd[s],gp+fb*0.055,AN[sgn])      # one straight band from the back end of the handle
        rollers(built['kc'],built['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wb_cam',((2.75,YH-1.35,1.50),(0.0,YH+0.30,0.85),40))))

@ex
def landmine_180s():
    # Landmine_180s: one end of a loaded bar in a landmine on the floor, the other end held at shoulder height on straight arms, wide stance;
    # turning the torso and hips, swing the bar end down to one side, then across to the other side, arms straight all the way (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('external oblique','internal oblique'),('rectus abdominis','clavicular part of&deltoid','gluteus medius','gluteus maximus'))
    P=Vector((0,Y0-OPT.get('lm_py',1.50),0.07)); H0=Vector((0,Y0-OPT.get('lm_hy',0.515),OPT.get('lm_hz',1.24))); LB=(H0-P).length
    ph0=math.asin((H0.z-P.z)/LB); ph1=math.asin((OPT.get('lm_sz',0.86)-P.z)/LB); r1=LB*math.cos(ph1); ps1=math.asin(OPT.get('lm_sx',0.38)/r1)
    box('lmbase',(P.x,P.y,0.02),(0.36,0.36,0.04),STEEL); cyl('lmsock',P+Vector((0,0,-0.03)),P+Vector((0,0,0.05)),0.05,STEEL)
    bar=cyl('lmbar',(0,0,0),(0,0,1),0.014,KNURL); slv=cyl('lmslv',(0,0,0),(0,0,1),0.025,STEEL); pl=_plate(OPT.get('lm_pr',0.20),0.045)
    def pose(p):
        t=p%1.0; s_=math.sin(2*math.pi*t); ps=ps1*s_; ph=ph0+(ph1-ph0)*s_*s_
        H=P+LB*Vector((math.sin(ps)*math.cos(ph),math.cos(ps)*math.cos(ph),math.sin(ph))); b=(H-P).normalized()
        reset(); k=s_*s_; pz=OPT.get('lm_z0',0.775)-OPT.get('lm_dz',0.135)*k; move('pelvis',(0,Y0+0.03+0.04*k,pz)); rot('pelvis',R(6+10*k),'X'); upd(); rot('pelvis',R(OPT.get('lm_pyaw',26))*s_,Vector((0,0,1)))
        for bn,w in (('spine2',0.3),('spine3',0.35),('chest',0.35)): upd(); rot(bn,R(OPT.get('lm_tw',40)*w)*s_,(PB[bn].tail-PB[bn].head).normalized())
        upd(); rot('neck',-R(OPT.get('lm_tw',40))*0.25*s_,(PB['neck'].tail-PB['neck'].head).normalized()); rot('neck',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.28,Y0-0.04,0.074),(sgn*0.6,-1,0.15),(sgn*0.28,-0.90,-0.36))
        R3=tf('chest').to_3x3(); g={}; pd=(Vector((0,0,-1))-b*b.z).normalized(); sd=b.cross(Vector((0,0,1))).normalized(); pm=OPT.get('lm_pm',0)
        for sgn,s,o in ((1,'L',-0.045),(-1,'R',0.045)):
            lpo=OPT.get('lm_pole',(0.6,0.2,-1.0)); pdd=pd if pm==0 else (pd*0.5+sd*sgn*(1 if pm==1 else -1)).normalized(); g[s]=arm(s,sgn,H+b*o,R3@Vector((sgn*lpo[0],lpo[1],lpo[2])),pdd,sq=0.03,bar=tuple(b),tw=R(OPT.get('lm_tw2',90)))      # one fist behind the other on the sleeve end
        return dict(g=g,b=b)
    def update(st_,p):
        g=st_['g']; H=(g['L']+g['R'])/2; b=st_['b']; setcyl(bar,P,H-b*0.36); setcyl(slv,H-b*0.36,H+b*0.10); _set_plate(pl,H-b*OPT.get('lm_pd',0.26),b,0.045)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lm_cam',((2.85,Y0-3.05,1.85),(0.0,Y0-0.80,0.75),44))))

@ex
def battling_ropes():
    # Battling_Ropes: a heavy rope anchored at its middle 5-6 m away, an end in each hand, athletic half squat; whip the arms up and down as fast
    # as possible, one up while the other goes down, sending waves along the ropes (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('acromial part of deltoid','clavicular part of deltoid'),('biceps brachii','long head of triceps brachii','rectus abdominis','gluteus maximus','vastus'))
    AY=Y0-OPT.get('br_ay',2.55); box('brpost',(0,AY-0.05,0.25),(0.10,0.10,0.50),STEEL); box('brbase',(0,AY-0.05,0.02),(0.40,0.40,0.04),STEEL)
    NS=OPT.get('br_ns',34); RR=0.019; ROPE=mat('rope',(0.08,0.08,0.09),0.85)
    seg={s:[cyl('br'+s+str(i),(0,0,0),(0,0,1),RR,ROPE) for i in range(NS)] for s in 'LR'}; tail={s:cyl('brt'+s,(0,0,0),(0,0,1),RR,ROPE) for s in 'LR'}; lp=cyl('brloop',(0,0,0),(0,0,1),RR,ROPE)
    NW=OPT.get('br_nw',3); AH=OPT.get('br_ah',0.14); ZH=OPT.get('br_zh',0.90)
    def hz(sgn,t): return ZH+AH*math.sin(2*math.pi*NW*t+(0.0 if sgn>0 else math.pi))
    def pose(p):
        t=p%1.0; reset(); bz=0.012*math.sin(4*math.pi*NW*t); move('pelvis',(0,Y0+0.10,OPT.get('br_pz',0.70)+bz)); rot('pelvis',R(OPT.get('br_hip',28)),'X'); spine(-6); rot('neck',R(-16),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.22,Y0-0.06,0.073),(sgn*0.5,-1,0.1),(sgn*0.22,-0.90,-0.36))
        R3=tf('chest').to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Vector((sgn*OPT.get('br_hx',0.21),Y0-OPT.get('br_hy',0.42),hz(sgn,t)))
            pl_=OPT.get('br_pole',(0.6,0.6,-0.7)); d_=(w-PB['upper'+s].head).normalized(); bx=(Vector((0,0,1))-d_*d_.z).normalized()      # hammer grip: the fist axis square to the reach
            g[s]=arm(s,sgn,w,R3@Vector((sgn*pl_[0],pl_[1],pl_[2])),Vector((-sgn,0,0)),sq=0.03,bar=tuple(bx),tw=R(OPT['br_tw']) if 'br_tw' in OPT else None)      # rope out of the front of the fist, palms in
        return dict(g=g,t=t)
    def update(st_,p):
        t=st_['t']; ends={}
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; A=Vector((sgn*0.05,AY+0.02,0.10)); h=gp-ka*0.07; Ln=(A-h).length; pts=[]      # hammer grip: the rope end sticks out above the thumb, the rope runs through the fist and leaves it under the little finger
            for i in range(NS+1):
                u=i/NS; sd=u*Ln; base=Vector((h.x,h.y,ZH-0.07)).lerp(A,u); drop=(ZH-0.07-A.z)*((1-(1-u)**3)-u)
                wv=AH*(1-u)**0.8*math.sin(2*math.pi*NW*t-2*math.pi*sd/OPT.get('br_wl',1.25)+(0.0 if sgn>0 else math.pi)); q=Vector((base.x,base.y,max(RR+0.004,base.z-drop+wv)))
                w_=max(0.0,1-sd/0.45)**2; tl=h-ka*sd*0.9; pts.append(q.lerp(tl,w_))      # leaves the fist along its axis, then bends into the wave
            pts[0]=h; setcyl(tail[s],gp+ka*0.10,h)
            for i in range(NS): setcyl(seg[s][i],pts[i],pts[i+1])
            ends[sgn]=pts[-1]
        setcyl(lp,ends[1],ends[-1])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('br_cam',((3.55,Y0-2.05,1.55),(0.0,Y0-1.15,0.55),44))))
