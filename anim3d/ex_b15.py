# ex_b15.py — batch 15 (exec'd by ex_an.py after ex_b14.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def smith_bent_row():
    # Smith_Machine_Bent_Over_Row: torso near parallel, soft knees, overhand grip a little wider than the shoulders; the bar runs
    # straight up the rails from below the knees to the lower chest
    OPT.setdefault('pronfix',1)
    YH=Y0+0.17; PZ=0.76
    activate(('latissimus dorsi','teres major','rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','longissimus','iliocostalis'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('sr_hip',66)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-30),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.15,-1,0.1),(sgn*0.12,-0.93,-0.36))
        shL,shR=shoulders(); sm=(shL+shR)/2
        if 'y' not in st0: st0['y']=sm.y-0.01; _smith_frame(st0['y'])
        c=Vector((0,st0['y'],(sm.z-0.585)+(OPT.get('sr_top',0.38))*e)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.25,0,0)),(sgn*0.45,1.0,0.3),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,Y0-1.75,1.45),(0.0,Y0+0.05,0.75),40))

@ex
def db_squat_bench():
    # Dumbbell_Squat_To_A_Bench: back to a flat bench, dumbbells at the sides; squat until the glutes touch the bench, then stand
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','soleus','longissimus','iliocostalis','descending part of&trapezius'),through=ERECT)
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}; BT=OPT.get('qb_bt',0.40); bench_x(0,Y0+OPT.get('qb_by',0.30),BT)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('qb_dz',0.30)*e; py=Y0+0.02+0.15*e
        rot('pelvis',R(3+28*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-10*e),'X'); rot('neck',R(-16*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.19,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,22),(sgn*0.35,-0.87,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*(0.28+OPT.get('qb_dx',0.08)*e),sh.y+0.01,sh.z-0.585+OPT.get('qb_hz',0.025)*e),(sgn*0.6,1.0,0.0),(-sgn,0,0),sq=0.05)      # bottom: dumbbells 8 cm wider (clears the thighs mid-squat) and 2.5 cm higher, otherwise out of reach (grip error 16 mm)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.30,Y0-2.20,1.35),(0.0,Y0+0.10,0.80),38))

@ex
def seated_rear_delt_raise():
    # Seated_Bent-Over_Rear_Delt_Raise: sitting on the end of a bench, feet together, torso bent forward over the thighs; dumbbells
    # hang beside the calves, palms in; raise the arms out to the sides until they are parallel to the floor
    OPT.setdefault('pronfix',1)
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT)
    activate(('scapular spinal part of deltoid','transverse part of&trapezius','rhomboid'),('infraspinatus','teres minor','acromial part of deltoid'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('rr_hip',62)),'X'); move('pelvis',(0,YH,BT+0.12)); spine(OPT.get('rr_sp',20)); rot('neck',R(-24),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.10,YH-0.42,0.068),(sgn*0.1,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); a=R(OPT.get('rr_a0',14)+74*e); L=0.57
            w=sh+Vector((sgn*math.sin(a)*L,-0.03,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.3,0.6,0.3+0.4*e),Vector((-sgn,0,0)).lerp(Vector((0,0,-1)),e),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((1.95,Y0-2.75,1.45),(0.0,Y0+0.05,0.70),38))

@ex
def one_arm_lateral():
    # One-Arm_Side_Laterals: the free hand holds a fixed upright, the body leans a little toward the working side; raise the dumbbell
    # out to the side to shoulder height and lower it
    OPT.setdefault('pronfix',1)
    activate(('acromial part of deltoid',),('clavicular part of deltoid','scapular spinal part of deltoid','supraspinatus','descending part of&trapezius'))
    db=dumbbell(0.045,0.06,0.06); PX=OPT.get('ol_px',-0.59); QX=PX-0.065; box('upright',(QX,Y0-0.02,0.80),(0.05,0.05,1.60),STEEL); box('ubase2',(QX,Y0-0.02,0.025),(0.30,0.30,0.05),STEEL); cyl('uhandle',(PX,Y0-0.02,0.98),(PX,Y0-0.02,1.42),0.016,STEEL); box('ustub1',((PX+QX)/2,Y0-0.02,0.98),(0.065,0.03,0.03),STEEL); box('ustub2',((PX+QX)/2,Y0-0.02,1.42),(0.065,0.03,0.03),STEEL)      # round vertical handle on the post: a fist cannot close around a 5 cm square post
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('ol_lean',7)),'Y'); move('pelvis',(0.02,Y0,ZH-0.01)); stand_legs()
        g={}; sh=PB['upperL'].head.copy(); a=R(12+78*e); L=0.57
        w=sh+Vector((math.sin(a)*L,-0.06,-math.cos(a)*L))
        g['L']=arm('L',1,w,(0.3,0.6,-0.4+0.5*e),Vector((-1,0,0)).lerp(Vector((0,0,-1)),e),sq=0.04)
        shR=PB['upperR'].head.copy(); arm('R',-1,Vector((PX,Y0-0.02,shR.z-0.16)),(-0.3,1.0,-0.2),(1,0,0),sq=0.03,bar=(0,0,1))      # free hand grips the upright, arm nearly straight
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((0.55,Y0-3.05,1.30),(-0.15,Y0,0.98),36))

def _incline_pu_var(HX,pole,hd,f1=95):
    OPT.setdefault('pronfix',1)
    BT=0.45; HB=Y0-0.20; bench_x(0,HB-0.15,BT); C_={}
    lu,lf=_arm_len()
    def body(beta,TY):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('toe_z',0.046)-toe.z)))      # toe-tip bone 4.6 cm up: at 1.2 cm the toes sank 3.4 cm into the floor (FLOOR check)
        return PB['upperL'].head.copy()
    W0=lambda: Vector((HX,HB-0.075,C_.get('wz',BT+0.03)))
    def solve(e_,TY):
        c=_chord(lu,lf,OPT.get('ipv_f0',10)+(OPT.get('ipv_f1',f1)-OPT.get('ipv_f0',10))*e_)
        _bisect(lambda b: (body(b,TY)-W0()).length,R(10),R(80),c)
    def hands():
        W=None
        for sgn,s in ((1,'L'),(-1,'R')):
            W=_flat_palm(s,sgn,Vector((sgn*HX,HB-0.075,BT+0.03)),Vector((sgn*hd,-1,0)).normalized(),Vector((0,0,-1)),lambda q: q.z-BT,(sgn*pole[0],pole[1],pole[2]),(0,1,0),bar=(1,0,0))
        return W.z
    def pose(p):
        e=smooth(p)
        if 'TY' not in C_:
            C_['TY']=Y0+0.95; solve(0.5,C_['TY']); C_['wz']=hands()
            def perp(TY):
                solve(0.0,TY); sh=PB['upperL'].head; toe=(PB['toeL'].tail+PB['toeR'].tail)/2; return (sh-W0()).normalized().dot((sh-toe).normalized())
            C_['TY']=_bis(perp,Y0+0.4,Y0+1.6,0.0,n=16)
        solve(e,C_['TY']); hands()
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.60,Y0-1.20,1.25),(0.0,Y0+0.45,0.45),40))

@ex
def incline_pushup_close():
    # Incline_Push-Up_Close-Grip: hands close together on the bench edge, elbows back along the body; lower the chest to the bench
    activate(('triceps brachii',),('pectoralis major','anconeus','clavicular part of&deltoid','rectus abdominis'))
    return _incline_pu_var(OPT.get('ipc_x',0.12),(0.25,1.0,0.30),-0.05,f1=78)      # elbows to ~80 deg: deeper, the forearm twist wrapped from 172 to 15 (full pronation exceeded)

@ex
def incline_pushup_wide():
    # Incline_Push-Up_Wide: hands well outside the shoulders on the bench edge, elbows out; lower the chest to the bench
    activate(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','serratus anterior','rectus abdominis'))
    return _incline_pu_var(OPT.get('ipw_x',0.40),(1.0,0.45,0.35),0.12)

@ex
def narrow_squat():
    # Narrow_Stance_Squats: bar on the upper back, feet close together and pointing forward; squat with the knees travelling forward,
    # chest up, then drive back up
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus'),('gluteus maximus','adductor magnus','longissimus','iliocostalis','soleus'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    for sx in (1,-1):
        box('upr',(sx*0.62,Y0+0.52,0.90),(0.07,0.07,1.80),STEEL); box('hook',(sx*0.62,Y0+0.46,1.38),(0.07,0.07,0.05),STEEL); box('ubase',(sx*0.62,Y0+0.52,0.03),(0.12,0.80,0.06),STEEL)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('ns_dz',0.30)*e; py=Y0+0.02+0.16*e
        rot('pelvis',R(4+30*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-12*e),'X'); rot('head',R(-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.11,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,10),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,Y0-1.85,1.40),(0.0,Y0+0.08,0.85),40))

@ex
def single_leg_ext():
    # Single-Leg_Leg_Extension: leg extension machine, the pad on the lower shin of one leg; the other leg rests tucked back under
    # the seat; extend the working knee until the leg is straight and lower it
    PZ=0.56; YH=Y0
    activate(('rectus femoris','vastus'),('sartorius','tensor fasciae'))
    box('seat',(0,YH-0.13,PZ-0.155),(0.38,0.40,0.08),PAD)      # seat edge 6 cm further back: at the bottom the calf went 44 mm into the front edge; box('back',(0,YH+0.19,PZ+0.30),(0.36,0.08,0.62),PAD,(R(-8),0,0))
    box('spost',(0,YH-0.10,(PZ-0.20)/2),(0.08,0.08,PZ-0.20),STEEL); box('bpost',(0,YH+0.27,(PZ+0.55)/2),(0.06,0.06,PZ+0.55),STEEL); box('base',(0,YH-0.10,0.03),(0.60,1.0,0.06),STEEL)
    HZ=PZ+OPT.get('sl_hz',-0.04)      # handles 6 cm higher: at PZ-0.10 they were out of reach (grip error 15 mm)
    for sx in (1,-1): cyl('hdl',(sx*0.25,YH-0.07,HZ),(sx*0.25,YH+0.16,HZ),RB,PAD); box('hpost',(sx*0.25,YH+0.135,HZ-0.07),(0.03,0.03,0.12),STEEL)
    roll=cyl('roll',(-0.22,0,0),(0.22,0,0),0.05,PAD); lv={sx:beam('lv',(0,0,0),(0,0,1),0.04,STEEL) for sx in (1,-1)}; st=Stack(YH+0.62,0.0,1.4,x0=0.55)
    kn={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-4),'X'); move('pelvis',(0,YH,PZ)); spine(0)
        for sgn,s in ((1,'L'),(-1,'R')):
            ph=R(5+80*e) if s=='L' else R(OPT.get('sl_rest',-22))      # the resting leg tucked back under the seat, out of the pad's path
            aim('thigh'+s,(sgn*0.03,-1,-0.03)); sd=Vector((0,-math.sin(ph),-math.cos(ph))); aim('shin'+s,sd); aim('foot'+s,sd.cross(Vector((1,0,0)))+sd*OPT.get('lepf',0.35))
            kn[s]=PB['shin'+s].head.copy()
            arm(s,sgn,(sgn*0.25,YH+0.035,HZ),(sgn*1,0.3,-0.2),(-sgn,0,0),bar=(0,1,0))
        ph=R(5+80*e); a=PB['shinL'].tail.copy(); a.x=0.0; n=Vector((0,-math.cos(ph),math.sin(ph)))
        return dict(a=a,n=n,sd=Vector((0,-math.sin(ph),-math.cos(ph))))
    def update(st_,p):
        c=st_['a']+st_['n']*0.075-st_['sd']*OPT.get('lepu',0.09)
        setcyl(roll,c+Vector((-0.22,0,0)),c+Vector((0.22,0,0))); kc=(kn['L']+kn['R'])/2
        for sx in (1,-1): setbeam(lv[sx],Vector((sx*0.24,kc.y,kc.z)),c+Vector((sx*0.24,0,0)))
        st.set(0.20*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((2.35,YH-1.85,1.35),(0.0,YH-0.25,0.55),44))

@ex
def seated_leg_tuck():
    # Seated_Leg_Tucks: sitting on a bench, hands holding its sides, torso leaning back about 45 deg, legs straight forward a little
    # below level; pull the knees in while bringing the torso toward them, then extend back out
    OPT.setdefault('pronfix',1)
    BT=0.44; YH=Y0+0.05; flat_bench(YH+0.35,BT)
    activate(('rectus abdominis','iliacus','psoas'),('rectus femoris','external oblique'))
    lt=PB['thighL'].bone.length; ls=PB['shinL'].bone.length
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',-R(OPT.get('lt_b0',38)-OPT.get('lt_db',16)*e),'X'); move('pelvis',(0,YH,BT+0.11)); spine(OPT.get('lt_sp',6)*e); rot('neck',R(12),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy()
            at=R(OPT.get('lt_a0',-8)+(OPT.get('lt_a1',58)-OPT.get('lt_a0',-8))*e); as_=R(OPT.get('lt_a0',-8)*(1-e)+OPT.get('lt_s1',-40)*e)      # thigh / shin angles above level
            dt=Vector((0,-math.cos(at),math.sin(at))); ds=Vector((0,-math.cos(as_),math.sin(as_)))
            leg(s,sgn,hip+Vector((sgn*0.02,0,0))+dt*lt+ds*ls*0.99,(sgn*0.15,-0.3,1.0),(ds+Vector((0,-0.1,0.25))).normalized())
        for sgn,s in ((1,'L'),(-1,'R')):      # hands hold the bench sides behind the hips
            arm(s,sgn,(sgn*0.16,YH+OPT.get('lt_hy',0.18),BT-0.01),(sgn*0.8,0.6,0.2),(-sgn,0,0),sq=0.03,bar=(0,1,0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.45,1.20),(0.0,YH+0.05,0.55),40))

@ex
def db_bent_row_neutral():
    # Bent_Over_Two-Dumbbell_Row_With_Palms_In: torso almost parallel, soft knees, palms facing each other; row to the waist
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',40)
    YH=Y0+0.15; PZ=0.74
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','longissimus','iliocostalis'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('dn_hip',66)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-34),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.25,-1,0.1),(sgn*0.10,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.20,1.02)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*OPT.get('dn_lx',0.23),sh.y-0.02,sh.z-0.58)); high=Vector((sgn*OPT.get('dn_hx',0.27),belly.y+0.02,belly.z+0.07))
            g[s]=arm(s,sgn,low.lerp(high,e),(sgn*0.35,1.0,0.3),Vector((-sgn,0,0)),sq=0.04)      # palms facing each other, elbows close
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.40,Y0-1.60,1.35),(0.0,Y0+0.05,0.62),40))
