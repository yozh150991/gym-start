# batch 51: side jackknife, ab crunch machine, weighted ball side bend, lying machine squat, Jefferson squat, one-arm incline lateral raise,
# cable Russian twist on a ball, iron cross, chain handle extension, bodyweight flyes on rolling EZ bars

def _hand_head(s,sgn,side=0.055,tw=172,pole=(1.0,-0.35,0.1),hy=0.075,hz=1.55):
    """fingertips behind the head, elbow out (the sit-up hand)"""
    Th=tf('head'); R3=Th.to_3x3(); arm(s,sgn,Th@Vector((sgn*side,hy,hz)),R3@Vector((sgn*pole[0],pole[1],pole[2])),R3@Vector((-sgn*0.3,-1.0,0.0)),grab=False,tw=R(tw))

def _on_side(YH,PZ):
    """lying on the right side, head toward +Y, chest facing -X, the left side up"""
    reset(); rot('pelvis',R(-90),'X'); rot('pelvis',R(-90),'Y'); move('pelvis',(0,YH,PZ))

@ex
def side_jackknife():
    # Side_Jackknife: lying on the right side with straight stacked legs, right arm on the floor in front, left hand behind the head; lift the
    # legs and the torso together so the elbow and the feet approach each other over the left hip, lower slowly
    OPT.setdefault('pronfix',1)
    activate(('external oblique&left','internal oblique&left'),('rectus abdominis','quadratus lumborum left','gluteus medius left','tensor fasciae latae left'))
    YH=Y0+0.05; box('mat',(-0.10,YH+0.02,0.006),(0.80,2.0,0.012),MATM,None,0.003); C_={}
    def pose(p):
        e=smooth(p); _on_side(YH,OPT.get('sj_pz',0.195)); u=R(OPT.get('sj_u0',11)+OPT.get('sj_up',38)*e)
        rot('pelvis',R(OPT.get('sj_p0',0)+OPT.get('sj_pr',-6)*e),'X')
        for b,k in (('spine1',0.22),('spine2',0.26),('spine3',0.26),('chest',0.26)): rot(b,u*k,'X')      # side bend: the head end comes up
        rot('neck',R(OPT.get('sj_n0',14)-4*e),'X')
        a=R(OPT.get('sj_leg',32))*e
        for sgn,s,dz in ((1,'L',0.0),(-1,'R',0.0)):
            hip=PB['thigh'+s].head.copy(); a_=a-R(9.5 if s=='L' else 3.0); d=Vector((OPT.get('sj_lx',-0.05),-math.cos(a_),math.sin(a_))).normalized()      # straight legs, stacked, swinging up together
            aim('thigh'+s,d); aim('shin'+s,d); aim('foot'+s,Vector((-0.55,-0.83*math.cos(a_),0.83*math.sin(a_)))); aim('toe'+s,Vector((-0.75,-0.65*math.cos(a_),0.65*math.sin(a_))))
        _hand_head('L',1)
        sh=PB['upperR'].head.copy()
        if 'H' not in C_: C_['H']=Vector((sh.x-OPT.get('sj_hx',0.40),sh.y-OPT.get('sj_hy',0.10),0.045))
        _flat_palm('R',-1,C_['H'],Vector((-1,0.15,0)).normalized(),Vector((0,0,-1)),lambda q:q.z-0.012-0.022,(0.0,-0.6,0.8),(0,0,-1),bar=(0,1,0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sj_cam',((-2.6,YH-0.85,1.15),(-0.05,YH+0.02,0.36),38))))

@ex
def ab_crunch_machine():
    # Ab_Crunch_Machine: seated, feet behind the ankle pads, hands on the handles above the shoulders, upper arms on the pads; curl the upper
    # torso down and lift the legs at the same time, return slowly. The upper lever turns about the waist, the leg lever about the hips
    OPT.setdefault('pronfix',1)
    activate(('rectus abdominis',),('external oblique','iliacus','psoas','rectus femoris'))
    PZ=OPT.get('ac_pz',0.62); YH=Y0+0.05; box('seat',(0,YH-0.10,PZ-0.155),(0.40,0.46,0.08),PAD); box('spost',(0,YH-0.06,(PZ-0.19)/2),(0.08,0.08,PZ-0.19),STEEL)
    box('back',(0,YH+0.175,PZ+0.20),(0.32,0.07,0.36),PAD,(R(-6),0,0)); box('bpost',(0,YH+0.27,(PZ+0.32)/2),(0.06,0.06,PZ+0.32),STEEL); box('bjoin',(0,YH+0.235,PZ+0.18),(0.05,0.08,0.05),STEEL); box('base',(0,YH-0.05,0.03),(0.70,1.10,0.06),STEEL)
    C_={}; hd={s:cyl('ach'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; pd={s:cyl('acp'+s,(0,0,0),(0,0,0.12),0.045,PAD) for s in 'LR'}
    B={k:beam('acb'+k,(0,0,0),(0,0,1),0.035,STEEL) for k in ('aL','aR','bL','bR','cL','cR','lL','lR')}; rl=cyl('acr',(0,0,0),(0.1,0,0),0.045,PAD)
    def body(e):
        reset(); move('pelvis',(0,YH,PZ)); rot('pelvis',R(-8),'X')
        for b,k0,k1 in (('spine1',0,11),('spine2',0,13),('spine3',2,14),('chest',2,OPT.get('ac_c',12))): rot(b,R(k0+(k1-k0)*e),'X')
        rot('neck',R(4+10*e),'X')
    def rx(v,c,a): v=v-c; return c+Vector((v.x,v.y*math.cos(a)-v.z*math.sin(a),v.y*math.sin(a)+v.z*math.cos(a)))
    def ang(): z=tf('chest').to_3x3()@Vector((0,0,1)); return math.atan2(-z.y,z.z)
    def pose(p):
        e=smooth(p)
        if 'c' not in C_:      # centre of rotation of the chest between the two ends: the lever turns there
            body(0); upd(); a0=ang(); P0=PB['chest'].head.copy(); T0=tf('chest'); body(1); upd(); a1=ang(); P1=PB['chest'].head.copy(); th=a1-a0; m=(P0+P1)/2; d=P1-P0; h=1/(2*math.tan(th/2)); n=Vector((0,-d.z,d.y))
            c1,c2=m+n*h,m-n*h; C_['c']=min((c1,c2),key=lambda c:(rx(P0,c,th)-P1).length); C_['a0']=a0
            hx=OPT.get('ac_hx',0.21); C_['h']={s:T0@Vector((sgn*hx,-OPT.get('ac_hf',0.17),OPT.get('ac_hz',1.66))) for sgn,s in ((1,'L'),(-1,'R'))}; C_['ax']=(T0.to_3x3()@Vector((0,1,0.25))).normalized()
        body(e); upd(); th=ang()-C_['a0']; c=C_['c']; g={}; Rc=tf('chest').to_3x3(); ax=rx(C_['ax'],Vector((0,0,0)),th)
        q=R(OPT.get('ac_leg',24))*e; H=(PB['thighL'].head+PB['thighR'].head)/2; t0=Vector((0,-0.985,0.17)); s0=Vector((0,OPT.get('ac_sy',-0.12),-1.0)).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,rx(t0+Vector((sgn*0.06,0,0)),Vector((0,0,0)),-q)); aim('shin'+s,rx(s0,Vector((0,0,0)),-q)); aim('foot'+s,rx(Vector((0,-0.96,-0.28)),Vector((0,0,0)),-q))
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,rx(C_['h'][s],c,th),Rc@Vector((sgn*OPT.get('ac_px',0.12),-1.0,-0.05)),Rc@Vector((-sgn,0,0)),bar=tuple(ax),sq=0.03)
        upd(); an=(PB['shinL'].tail+PB['shinR'].tail)/2; kn=(PB['shinL'].head+PB['shinR'].head)/2; sd=(an-kn).normalized(); fr=rx(Vector((0,-1,0)),Vector((0,0,0)),-q)
        el={s:PB['fore1'+s].head.copy() for s in 'LR'}; up={s:PB['upper'+s].head.lerp(PB['fore1'+s].head,OPT.get('ac_pu',0.72)) for s in 'LR'}
        return dict(g=g,ax=ax,th=th,H=H,rol=an-sd*0.07+fr*0.092,up=up,Rc=Rc)
    def update(st_,p):
        g=st_['g']; ax=st_['ax']; th=st_['th']; c=C_['c']; Rc=st_['Rc']
        for sgn,s in ((1,'L'),(-1,'R')):
            if 'u'+s not in C_: C_['u'+s]=st_['up'][s]+Rc@Vector((0,-0.01,-OPT.get('ac_pr',0.105)))      # pad under the upper arm, fixed to the lever
            u=rx(C_['u'+s],c,th); X=Vector((sgn*0.36,0,0)); setcyl(hd[s],g[s]-ax*0.06,g[s]+ax*0.06); setcyl(pd[s],u-Vector((0.06,0,0)),u+Vector((0.06,0,0)))
            b=g[s]+ax*0.07; bo=Vector((X.x,b.y,b.z)); uo=Vector((X.x,u.y,u.z)); co=Vector((X.x,c.y,c.z))
            setbeam(B['a'+s],b,bo,(0,1,0)); setbeam(B['b'+s],uo,bo,(1,0,0)); setbeam(B['c'+s],co,uo,(1,0,0))
            H=st_['H']; r=st_['rol']; setbeam(B['l'+s],Vector((sgn*0.27,H.y,H.z)),Vector((sgn*0.27,r.y,r.z)),(1,0,0))
            if 'q'+s not in C_: C_['q'+s]=1; beam('acpv',(X.x,c.y,0.05),(X.x,c.y,c.z+0.03),0.05,STEEL); bolt((X.x+sgn*0.03,c.y,c.z)); beam('acpl',(sgn*0.27,H.y,PZ-0.16),(sgn*0.27,H.y,H.z+0.02),0.04,STEEL); beam('acpj',(sgn*0.19,H.y,PZ-0.16),(sgn*0.29,H.y,PZ-0.16),0.035,STEEL); beam('acbs',(0,c.y,0.03),(X.x,c.y,0.03),0.05,STEEL)
        setcyl(rl,Vector((-0.27,st_['rol'].y,st_['rol'].z)),Vector((0.27,st_['rol'].y,st_['rol'].z)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ac_cam',((2.75,YH-1.75,1.35),(0.0,YH-0.10,0.80),40))))

@ex
def weighted_ball_side_bend():
    # Weighted_Ball_Side_Bend: lying on the right side over an exercise ball, legs long and staggered with the feet on the floor, a plate held by the
    # left hand against the side of the head, right hand on the waist; bend the torso sideways up, lower back over the ball
    OPT.setdefault('pronfix',1)
    activate(('external oblique&left','internal oblique&left'),('rectus abdominis','quadratus lumborum left','longissimus left','iliocostalis left'))
    RB_=0.275; bl=_fitball(RB_); YH=Y0+0.10; C_={}; PR=OPT.get('ws_r',0.115); pl=cyl('wspl',(0,0,0),(0,0,0.025),PR,IRON); hb=cyl('wshb',(0,0,0),(0,0,0.028),0.026,BOLT)
    def pose(p):
        e=smooth(p); _on_side(YH,OPT.get('ws_pz',0.71)); rot('pelvis',R(OPT.get('ws_p',22)),'X'); lo,hi=OPT.get('ws_lo',-42),OPT.get('ws_hi',26); u=R(lo+(hi-lo)*e)
        for b,k in (('spine1',0.22),('spine2',0.27),('spine3',0.26),('chest',0.25)): rot(b,u*k,'X')
        rot('neck',R(OPT.get('ws_n',6)),'X')
        for sgn,s,dx,dy in ((1,'L',-0.26,-0.62),(-1,'R',0.12,-0.70)):
            hip=PB['thigh'+s].head.copy()
            if s not in C_: h_=hip.z-0.072; C_[s]=Vector((hip.x+dx,hip.y-math.sqrt(OPT.get('ws_L',0.765)**2-dx*dx-h_*h_),0.072))
            leg(s,sgn,C_[s],(-1,0,0.15),(-0.80,-0.48,-0.36)); _foot_level(s)      # feet flat, toes to the front of the body, one ahead of the other
        Th=tf('head'); R3=Th.to_3x3(); M=(_rest('head')+_rest('head','tail'))/2; n=(R3@Vector((1,0.0,0.05))).normalized(); zc=(R3@Vector((0,0,1))).normalized(); zc=(zc-zc.dot(n)*n).normalized(); yc=zc.cross(n)
        c=Th@(M+Vector((OPT.get('ws_px',0.108),0.01,0.015))); hd=(zc*1.0).normalized()
        rim=c+hd*(PR-0.030)      # the finger roots at the upper rim: the fingers hook over it, the palm presses the plate to the head
        _flat_palm('L',1,rim-hd*0.095+n*0.035,hd,-n,lambda q:(q-c).dot(n)-0.0125-0.018,tuple(R3@Vector((0.9,OPT.get('ws_ey',-0.5),-0.5))),tuple(-n),bar=tuple(hd.cross(n))); _hook('L',OPT.get('ws_ck',(0.75,0.75,0.35)))
        _belly_hand('R',-1,x=OPT.get('ws_bx',0.05),z=OPT.get('ws_bz',1.10))
        if 'B' not in C_: C_['B']=Vector((0.0,YH+OPT.get('ws_by',0.20),RB_))
        return dict(c=c,n=n)
    def update(st_,p):
        bl.location=C_['B']; c,n=st_['c'],st_['n']; setcyl(pl,c-n*0.0125,c+n*0.0125); setcyl(hb,c-n*0.014,c+n*0.014)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ws_cam',((-2.65,YH-1.05,1.45),(-0.02,YH+0.02,0.60),39))))

@ex
def lying_machine_squat():
    # Lying_Machine_Squat: lying face up on the machine's carriage, shoulders under the pads, feet on the upright platform at shoulder width; start with
    # the thighs just past 90 deg, press through the feet to straighten the legs, the carriage rolling away from the platform, return under control
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus'),('gluteus maximus','adductor magnus','soleus','gastrocnemius'),through=ERECT)
    BT=OPT.get('lm_bt',0.50); PZ=BT+0.122; YF=Y0-0.78      # platform plane
    y0,y1=YF+OPT.get('lm_a',0.36),YF+OPT.get('lm_b',0.838)
    box('lmpl',(0,YF-0.02,PZ+0.10),(0.66,0.04,0.62),GREY); [beam('lmps',(sx*0.24,YF-0.06,0.03),(sx*0.24,YF-0.06,PZ+0.38),0.05,STEEL) for sx in (1,-1)]; box('lmpb',(0,YF-0.06,0.03),(0.70,0.10,0.06),STEEL)
    for sx in (1,-1): beam('lmr',(sx*0.13,YF-0.05,BT-0.16),(sx*0.13,YF+1.75,BT-0.16),0.045,STEEL)
    box('lmre',(0,YF+1.72,(BT-0.16)/2),(0.34,0.05,BT-0.16),STEEL); box('lmrf',(0,YF+1.72,0.03),(0.60,0.10,0.06),STEEL); box('lmrs',(0,YF+0.20,(BT-0.18)/2),(0.05,0.05,BT-0.18),STEEL)
    pad=box('lmpad',(0,0,0),(0.32,0.98,0.07),PAD); car=box('lmcar',(0,0,0),(0.30,0.80,0.04),STEEL); wh=[cyl('lmw',(-0.17,0,0),(0.17,0,0),0.03,RUB) for _ in (0,1)]
    sp={s:cyl('lms'+s,(0,0,0),(0,0,0.13),0.045,PAD) for s in 'LR'}; sb={s:box('lmsb'+s,(0,0,0),(0.03,0.03,0.16),STEEL) for s in 'LR'}; hg={s:cyl('lmh'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; hb_={s:cyl('lmk'+s,(0,0,0),(0,0,0.12),0.011,STEEL) for s in 'LR'}
    def pose(p):
        e=smooth(p); y=y0+(y1-y0)*e; supine(PZ,y); rot('neck',R(5),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YF+0.072,PZ+OPT.get('lm_fz',0.09)),(sgn*0.45,-0.2,1.0),(sgn*0.22,-0.36,0.91)); _foot_level(s,(0,1,0))      # soles flat on the upright platform
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,sh+Vector((sgn*OPT.get('lm_hx',0.12),OPT.get('lm_hy',-0.16),OPT.get('lm_hz',0.27))),(sgn*0.9,-0.6,-0.4),(-sgn,0,0),bar=(0,1,0.25),sq=0.03)
        return dict(g=g,y=y,sh={s:PB['upper'+s].head.copy() for s in 'LR'})
    def update(st_,p):
        y=st_['y']; pad.location=(0,y+0.36,BT-0.035); car.location=(0,y+0.36,BT-0.09)
        for k,o in enumerate(wh): setcyl(o,Vector((-0.165,y+0.06+0.58*k,BT-0.125)),Vector((0.165,y+0.06+0.58*k,BT-0.125)))
        for sgn,s in ((1,'L'),(-1,'R')):
            c=st_['sh'][s]; c=Vector((sgn*0.135,c.y+OPT.get('lm_sy',0.115),BT)); setcyl(sp[s],c+Vector((0,0,0.03)),c+Vector((0,0,0.21))); sb[s].location=c+Vector((0,0,-0.02))
            ax=Vector((0,1,0.25)).normalized(); g=st_['g'][s]; setcyl(hg[s],g-ax*0.06,g+ax*0.06); setcyl(hb_[s],g+ax*0.055,c+Vector((0,0,0.20)))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lm_cam',((2.75,Y0-1.35,1.65),(0.0,Y0+0.10,0.55),38))))

@ex
def jefferson_squats():
    # Jefferson_Squats: straddling the bar, which runs front to back between the legs; right hand in front of the body, left hand behind it, palms facing
    # each other, back straight; squat until the thighs are parallel, stand back up driving through the heels
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','soleus','long head of biceps femoris','descending part of&trapezius'),through=ERECT)
    bb=barbell(0.20,1.0,1); _tuck_shorts(OPT.get('js_sz',0.80),OPT.get('js_sk',0.40))
    def pose(p):
        e=smooth(p); reset(); pz=0.80-OPT.get('js_dz',0.33)*e; py=Y0+0.02+OPT.get('js_dy',0.0)*e; rot('pelvis',R(2+OPT.get('js_hip',0)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-5*e),'X'); rot('neck',R(-8*e),'X')
        tw=R(OPT.get('js_tw',34)); rot('pelvis',R(OPT.get('js_ln',9)),'X')      # small turn of the shoulders: the right one toward the front hand
        for b in ('spine2','spine3','chest'): rot(b,tw/3,(PB[b].tail-PB[b].head).normalized())
        rot('neck',-tw*0.9,(PB['neck'].tail-PB['neck'].head).normalized())
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('js_fx',0.27),Y0-0.02,0.068),(sgn*0.75,-1,0.1),(sgn*0.50,-0.79,-0.36)); _foot_level(s)
        _clav('L',1,0,OPT.get('js_cl',-17)); _clav('R',-1,0,OPT.get('js_cl',-17)); upd(); g={}; Rr=OPT.get('js_r',0.596); yF,yB=Y0-OPT.get('js_yf',0.25),Y0+OPT.get('js_yb',0.15); z=[]
        for s,y in (('R',yF),('L',yB)): sh=PB['upper'+s].head; z.append(sh.z-math.sqrt(max(0.01,Rr*Rr-(sh.x-0)**2-(y-sh.y)**2)))
        zb=max(z)-OPT.get('js_dn',0.0)      # level bar: the higher of the two reaches, the other arm keeps a slight bend
        g['R']=arm('R',-1,Vector((0,yF,zb)),(-0.8,-0.3,0.3),(1,0,0),bar=(0,1,0),sq=0.04); g['L']=arm('L',1,Vector((0,yB,zb)),(0.8,0.4,0.3),(-1,0,0),bar=(0,1,0),sq=0.04)
        if OPT.get('jsdbg'): print('JS %.2f'%p,[round(v,3) for v in z])
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,Vector((0,Y0+0.01,(st_['g']['L'].z+st_['g']['R'].z)/2)),(0,1,0)),cam=tuple(OPT.get('js_cam',((-2.75,Y0-2.05,1.45),(0.0,Y0-0.02,0.80),40))))

@ex
def one_arm_incline_lateral_raise():
    # One-Arm_Incline_Lateral_Raise: lying on the right side on an incline bench, dumbbell in the left hand held out in front of the body; raise the
    # straight arm sideways until it points at the ceiling, lower it across the body again
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid left','scapular spinal part of deltoid&left'),('clavicular part of&deltoid left','supraspinatus left','descending part of&trapezius left','infraspinatus&left'))
    A=OPT.get('oi_a',32); a=R(A); ST=OPT.get('oi_st',0.42); PH=Vector((0,Y0-0.08,ST+0.122+OPT.get('oi_ph',0.06))); t,n=incline_bench(PH,ST,A); db=dumbbell(0.045,0.06,0.06)
    def pose(p):
        e=smooth(p); _on_side(PH.y,PH.z); rot('pelvis',a,'X'); P=PB['pelvis'].head.copy(); move('pelvis',P-n*OPT.get('oi_off',0.045))
        rot('neck',R(OPT.get('oi_n',-16)),'X')
        for sgn,s,dx,dy,lz in ((1,'L',-0.42,-0.20,0.072),(-1,'R',-0.40,-0.06,0.072)):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(hip.x+dx,hip.y+dy,lz),(-1,-0.2,0.8),(-0.90,-0.24,-0.36))      # knees bent in front, feet on the floor
        sh=PB['upperL'].head.copy(); Tc=tf('chest').to_3x3(); cr=(Tc@Vector((0,0,1))).normalized(); lat=(Tc@Vector((1,0,0))).normalized(); fr=(Tc@Vector((0,-1,0))).normalized()
        q=R(OPT.get('oi_q0',-6)+(OPT.get('oi_q1',80)-OPT.get('oi_q0',-6))*e); f=(fr*math.cos(q)+lat*math.sin(q)-cr*OPT.get('oi_dn',0.42)*(1-0.7*e)).normalized(); pd=(fr*math.sin(q)-lat*math.cos(q))      # in front of the body -> up; palm toward the floor, then forward
        g={'L':arm('L',1,sh+f*OPT.get('oi_r',0.55),tuple(-pd*0.6-cr*0.6),tuple(pd),bar=tuple(cr),sq=0.03)}
        _belly_hand('R',-1,x=OPT.get('oi_bx',0.04),z=OPT.get('oi_bz',1.10))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=tuple(OPT.get('oi_cam',((-2.75,Y0-1.75,1.70),(-0.08,Y0-0.02,0.76),35))))

@ex
def cable_russian_twists():
    # Cable_Russian_Twists: upper back on an exercise ball, hips level, feet flat, side to a cable tower; handle in both hands straight above the chest;
    # turn the torso and arms a quarter circle away from the tower keeping the hips up, return slowly
    OPT.setdefault('pronfix',1)
    activate(('external oblique','internal oblique'),('rectus abdominis','transversus abdominis','gluteus maximus'))
    RB_=0.275; bl=_fitball(RB_); YH=Y0+0.25; S0=Vector((0,YH+0.30,2*RB_+0.13)); TX=OPT.get('cr_tx',-1.15); ty=S0.y+0.12; st=Stack(ty,0.0,2.0,x0=TX); PP=Vector((TX+0.14,ty-0.12,OPT.get('cr_pz',1.12))); pulley(tuple(PP)); beam('crb',(TX+0.04,ty-0.12,PP.z),PP+Vector((-0.06,0,0)),0.03,STEEL)
    hd=cyl('crh',(0,0,0),(0,0,0.13),RB,PAD); fr=[cyl('crf%d'%i,(0,0,0),(0,0,0.1),0.006,STEEL) for i in (0,1)]; c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); supine(0.5,YH,2); tw=R(OPT.get('cr_tw',62))*e
        for b,k in (('spine1',0.2),('spine2',0.27),('spine3',0.27),('chest',0.26)): rot(b,tw*k,(PB[b].tail-PB[b].head).normalized())
        upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+(S0+Vector((0,0,OPT.get('cr_up',0.072)*e))-_shmid())); upd(); rot('neck',R(4),'X'); rot('neck',-tw*0.35,(PB['neck'].tail-PB['neck'].head).normalized())
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.19,S0.y-0.89,0.072),(sgn*0.25,-0.3,1.0),(sgn*0.08,-0.93,-0.36))
        T3=tf('chest').to_3x3(); f=(T3@Vector((0,-1,OPT.get('cr_f',0.05)))).normalized(); lat=(T3@Vector((1,0,0))).normalized(); hy=(T3@Vector((0,0,1))).normalized(); m=_shmid()+f*OPT.get('cr_r',0.525); g={}      # the arms move with the chest as one piece: elbows and grip stay the same all the way
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,m-hy*sgn*0.043,tuple(lat*sgn*1.0-hy*0.35),tuple(-lat*sgn),bar=tuple(hy),sq=0.03)
        return dict(g=g,m=m,f=f,lat=lat,hy=hy)
    def update(st_,p):
        bl.location=(0,S0.y+0.03,RB_); g=st_['g']; m=(g['L']+g['R'])/2; y=st_['hy']; d=(PP-m).normalized(); k=m+d*0.13
        setcyl(hd,m-y*0.09,m+y*0.09); setcyl(fr[0],m-y*0.085,k); setcyl(fr[1],m+y*0.085,k); setcyl(c1,k,PP); L=(PP-k).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,0.10+L-L0[0]))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cr_cam',((1.6,Y0-2.55,1.75),(-0.20,Y0+0.18,0.66),32))))

@ex
def iron_cross():
    # Iron_Cross: standing with a dumbbell in each hand, arms straight out to the sides at shoulder height; squat down while bringing the arms
    # together in front, stand up opening them back to the sides
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','clavicular part of&deltoid'),('pectoralis major','gluteus maximus','rectus femoris','vastus','long head of biceps femoris','descending part of&trapezius'),through=ERECT)
    dbs={s:dumbbell(0.045,0.06,0.055) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); pz=0.81-OPT.get('ic_dz',0.33)*e; rot('pelvis',R(2+OPT.get('ic_hip',26)*e),'X'); move('pelvis',(0,Y0+0.02+OPT.get('ic_dy',0.16)*e,pz)); rot('spine3',R(-7*e),'X'); rot('chest',R(-5*e),'X'); rot('neck',R(-9*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,Y0-0.03,0.068),(sgn*0.40,-1,0.1),(sgn*0.25,-0.90,-0.36))
        g={}; q=R(OPT.get('ic_q0',4)+OPT.get('ic_q1',98)*e)      # 0 = straight out to the side, 90 = straight ahead
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); f=Vector((sgn*math.cos(q),-math.sin(q),0)); tn=Vector((-sgn*math.sin(q),-math.cos(q),0))      # tn: where the hand moves
            g[s]=arm(s,sgn,sh+f*OPT.get('ic_r',0.56),tuple(-tn*0.7+Vector((0,0,-0.5))),tuple(tn),bar=(0,0,1),sq=0.03)      # thumbs up, palms meet in front
        return dict(g=g)
    def update(st_,p):
        for s in 'LR': place(dbs[s],st_['g'][s],KA[s])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ic_cam',((-1.75,Y0-3.15,1.45),(0.0,Y0-0.08,0.88),36))))

@ex
def chain_handle_extension():
    # Chain_Handle_Extension: lying on a flat bench, a cable handle in each hand with a chain hanging from it to the floor, elbows pointing up; straighten the elbows
    # with the upper arms still, more links leaving the floor as the hands rise, lower until the hands are beside the head
    OPT.setdefault('pronfix',1)
    activate(('triceps brachii',),('anconeus',))
    BT=0.44; PZ=BT+0.122; YH=Y0-0.05; flat_bench(YH+0.30,BT,L=1.30); hs={s:(cyl('chg'+s,(0,0,0),(0,0,0.12),RB,PAD),[cyl('chf%s%d'%(s,i),(0,0,0),(0,0,0.1),0.005,STEEL) for i in (0,1)]) for s in 'LR'}
    NL=OPT.get('ce_n',46); PT=0.040; lk={s:[_torus('lnk',(0,0,0),(0,0,1),0.017,0.0055,STEEL) for _ in range(NL)] for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); lu,lf=_arm_len(); g={}; th=R(OPT.get('ce_t0',112)*(1-e)+OPT.get('ce_t1',17)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((sgn*OPT.get('ce_ux',0.10),OPT.get('ce_uy',0.16),1)).normalized(); E_=sh+u*lu; bk=Vector((sgn*OPT.get('ce_bx',0.18),1,0)); bk=(bk-bk.dot(u)*u).normalized()
            f=u*math.cos(th)+bk*math.sin(th); g[s]=_pin_arm(s,sgn,E_,f,lf,tuple(u*math.sin(th)*1.0-bk*math.cos(th)),bar=(1,0,0),bend=bk,sq=0.03)      # pronated grip, forearm swings back past the ear
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            c=st_['g'][s]; x=Vector((1,0,0)); h,fr=hs[s]; k=c-Vector((0,0,0.105)); setcyl(h,c-x*0.06,c+x*0.06); setcyl(fr[0],c-x*0.057,k); setcyl(fr[1],c+x*0.057,k); n=0; z=k.z-0.012; q=0.0; rr=0.028
            for i,o in enumerate(lk[s]):
                if z>0.03:      # hanging straight down from the handle
                    o.location=(k.x,k.y,z); o.rotation_euler=Matrix((Vector((1,0,0)),Vector((0,0,1)),Vector((0,-1,0)))).transposed().to_euler() if i%2 else Matrix((Vector((0,1,0)),Vector((0,0,1)),Vector((1,0,0)))).transposed().to_euler(); z-=PT; n=i
                else:      # the rest lies coiled on the floor under the hand
                    q+=PT/rr; rr+=0.030*PT/rr/(2*math.pi); o.location=(k.x+rr*math.cos(q)-0.028,k.y+rr*math.sin(q),0.012+(0.012 if i%2 else 0.0)); d=Vector((-math.sin(q),math.cos(q),0)); o.rotation_euler=Matrix((Vector((math.cos(q),math.sin(q),0)),d,Vector((0,0,1)))).transposed().to_euler()
                o.scale=(1,1.5,1)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ce_cam',((2.45,YH-1.5,1.75),(0.0,YH+0.14,0.68),36))))

@ex
def bodyweight_flyes():
    # Bodyweight_Flyes: push-up position with each hand on its own loaded EZ bar lying along the body; roll the bars apart, lowering the chest between them,
    # then roll them back together
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.45,L=1.25)
    activate(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','rectus abdominis','serratus anterior'))
    PR=0.115; bars={}
    for s in 'LR':
        e_=group('ezr'+s); pts=[(-0.40,0),(-0.19,0),(-0.10,0.022),(0.0,0),(0.10,0.022),(0.19,0),(0.40,0)]
        for (a,b),(c,d) in zip(pts,pts[1:]): attach(cyl('ezs',(a,b,0),(c,d,0),RB,KNURL),e_)
        for sx in (1,-1): attach(cyl('ezp',(sx*0.40,0,0),(sx*0.43,0,0),PR,IRON),e_); attach(cyl('ezc',(sx*0.43,0,0),(sx*0.50,0,0),0.022,STEEL),e_); attach(cyl('ezb',(sx*0.398,0,0),(sx*0.432,0,0),0.04,BOLT),e_)
        bars[s]=e_
    TY=Y0+0.62; C_={}
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,0.046-toe.z))); return _shmid().z
    def pose(p):
        e=smooth(p); X=OPT.get('bf_x0',0.15)+(OPT.get('bf_x1',0.47)-OPT.get('bf_x0',0.15))*e; Rr=OPT.get('bf_r',0.545); sx_=abs(PB['upperL'].head.x) if C_ else 0.17
        if 'y' not in C_: _bisect(body,R(45),R(89),PR+0.54); C_['y']=_shmid().y-0.005; C_['sx']=abs(PB['upperL'].head.x)
        z=PR+math.sqrt(Rr*Rr-(X-C_['sx'])**2)-OPT.get('bf_low',0.06)*e; _bisect(body,R(45),R(89),z); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*X,C_['y'],PR)),(sgn*0.9,0.55,0.35),(-sgn,0,-0.2),bar=(0,1,0),sq=0.03)
        return dict(g=g,X=X)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            b=bars[s]; q=-sgn*(st_['X']-OPT.get('bf_x0',0.15))/PR; b.location=(st_['g'][s].x,C_['y'],PR); b.rotation_euler=(Matrix.Rotation(-q,3,'Y')@Matrix.Rotation(R(90),3,'Z')).to_euler()      # rolls without slipping
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('bf_cam',((-1.75,Y0-2.10,1.30),(0.0,Y0+0.0,0.30),38))))
