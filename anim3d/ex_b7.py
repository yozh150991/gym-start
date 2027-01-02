# ======================= batch 7 (2026-12-12): exec'd by ex_an.py (all ex_b*.py, sorted)
# arnold_press, db_upright_row, cable_crunch, glute_kickback, incline_db_curl,
# calf_press_lp, rope_overhead_ext, db_kickback, db_pullover, hack_squat

@ex
def arnold_press():
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST,80)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-10),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-4),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.24,YH-0.46,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        g={}; k1=min(1.0,e/0.55); k2=max(0.0,(e-0.35)/0.65)      # first the elbows swing out and the palms turn forward, then the press
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy()
            lo=Vector((sgn*0.12,sh.y-OPT.get('ap_ly',0.26),sh.z+0.04)); mid=Vector((sgn*0.30,sh.y-0.12,sh.z+0.12)); hi=Vector((sgn*0.20,sh.y-0.04,sh.z+0.57))
            w=lo.lerp(mid,smooth(k1)).lerp(hi,smooth(k2))
            pole=Vector((sgn*0.15,-1,-0.7)).lerp(Vector((sgn*1.0,0.15,-0.6)),smooth(k1))
            ph_=math.pi*smooth(k1); pd=Vector((-sgn*math.sin(ph_),math.cos(ph_),0.12))      # palms: toward the face -> toward each other -> forward (an arc, not a straight lerp through zero)
            g[s]=arm(s,sgn,w,pole,pd,tw=R(OPT.get('ap_tw0',20)+OPT.get('ap_tw1',50)*e))      # explicit, monotonic forearm pronation: the palm-direction solve twitched (32 -> 115 -> 71) while the elbows swung out
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,YH-2.55,1.55),(0.0,YH+0.10,1.05),40))

@ex
def db_upright_row():
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','descending part of&trapezius'),('clavicular part of&deltoid','biceps brachii','brachialis','supraspinatus'))
    dbs={s:dumbbell(0.04,0.065,0.05) for s in 'LR'}      # light dumbbells: smaller heads clear the chest at the top
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(3); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*OPT.get('ur_x',0.16),sh.y-OPT.get('ur_ly',0.19),sh.z-0.55)); hi=Vector((sgn*OPT.get('ur_hx',0.19),sh.y-OPT.get('ur_hy',0.215),sh.z-OPT.get('ur_hz',0.09)))      # top: dumbbells close to the upper chest, elbows about shoulder height (not above)      # dumbbells clear of the thighs and belly, inner heads apart
            g[s]=arm(s,sgn,lo.lerp(hi,e)+Vector((0,-OPT.get('ur_bow',0.04)*math.sin(math.pi*e),0)),(sgn*1.0,0.20,0.15+OPT.get('ur_pz',0.0)*e),Vector((0,1,0)).lerp(Vector((0,0.55,-0.85)),e))      # elbows lead, out and up
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

def _rope(): return {k:cyl('rope'+k,(0,0,0),(0,0,0.1),0.012,mat('rope',(0.05,0.05,0.06),0.8)) for k in ('L','R')}

@ex
def cable_crunch():
    ty=Y0-0.95; H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty+0.13,H-0.11)); beam('arm',(0,ty,H),(0,ty+0.18,H),0.07,STEEL); pulley(tuple(PP))
    floor_mat(Y0+0.05)
    activate(('rectus abdominis',),('external oblique','internal oblique'))
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0+0.36,OPT.get('kn_az',0.085)),(0,-1,-1.2),tuple(OPT.get('kn_fd',(0,0.97,-0.25)))); aim('toe'+s,tuple(OPT.get('kn_td',(0,1,0.0))))      # feet flatter behind: pointing down, the toes went 3.7-4.9 cm into the floor (FLOOR check)
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.0,OPT.get('ck_z',0.47))); rot('pelvis',R(OPT.get('ck_hip',14)),'X')
        spine(OPT.get('ck_t0',6)+OPT.get('ck_rng',58)*e,(0.0,0.34,0.34,0.32)); rot('neck',R(10+14*e),'X'); legs(); g={}
        Th=tf('head').to_3x3(); hup=(Th@Vector((0,0,1))).normalized(); hfw=(Th@Vector((0,-1,0))).normalized(); hcen=PB['head'].head+hup*0.09
        Tc=tf('chest').to_3x3(); fw=(Tc@Vector((0,-1,0))).normalized(); up=(Tc@Vector((0,0,1))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):      # rope ends held at the temples, beside the head
            w=hcen+Vector((sgn*OPT.get('ck_x',0.145),0,0))+hfw*OPT.get('ck_f',0.03)+hup*OPT.get('ck_up',0.0)
            g[s]=arm(s,sgn,w,Tc@Vector((sgn*0.6,0.2,-1.0)),Vector((-sgn,0,0)),sq=0.04)
        return dict(g=g,up=up,fw=fw)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(PP-m).normalized()*OPT.get('ck_knot',0.40)      # rope tails rise past the sides of the head to the knot, then the cable to the pulley
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(rp[s],g[s]+(g[s]-kn).normalized()*0.04,kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,Y0-1.35,1.30),(0.0,Y0-0.30,0.75),40))

@ex
def glute_kickback():
    OPT.setdefault('pronfix',1); YH=Y0+0.30; PZ=0.485; floor_mat(YH-0.15)
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius')+ERECT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(76),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-14),'X'); rot('head',R(-4),'X')
        X=Vector((1,0,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); kneel=Vector((sgn*0.105,hip.y-0.01,0.05))
            leg(s,sgn,Vector((sgn*0.11,hip.y+0.39,0.085)),(0,-1,-1),(0,1,-0.05))      # kneeling: knee under the hip, shin along the mat
            if s=='R':      # hip extends with the knee held at ~90 deg: thigh comes up in line with the back, sole to the ceiling
                rot('thighR',R(OPT.get('gk_hip',80))*e,X); rot('shinR',-R(OPT.get('gk_knee',10))*e,X); rot('footR',-R(15)*e,X)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); sup=Vector((sgn*0.17,sh.y-0.02,0.045))
            arm(s,sgn,sup,(sgn*0.2,1,-1),(0,1,0),curl=FLAT,grab=False); flat_hand(s,(0,-1,-0.06))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.55,1.25),(0.0,YH-0.10,0.45),42),glowf=lambda q:0.35+0.65*q)

@ex
def incline_db_curl():
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); t,n=incline_bench(PH,ST,OPT.get('ic_ang',55))
    activate(('long head of biceps brachii','short head of biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90+OPT.get('ic_ang',55)),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(12),'X'); rot('head',R(8),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.22,YH-0.48,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        g={}; D=Vector((0,0.06,-1)).normalized(); F_=Vector((0,-1,0.06)).normalized(); th=R(OPT.get('ic_t0',8)+OPT.get('ic_rng',106)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+(D+Vector((sgn*OPT.get('ic_ex',0.16),0,0))).normalized()*PB['upper'+s].bone.length      # upper arm hangs down behind the torso line, slightly out so the dumbbells pass outside the hips
            Lx=Vector((sgn,0,0)); op=OPT.get('ic_open',0.35)*math.sin(th)*(1-0.6*smooth(min(1.0,max(0.0,(th-R(70))/R(55))))); f=(D*math.cos(th)+F_*math.sin(th)+Lx*op).normalized(); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; mid_=(sh+E_+f*lf_)/2      # forearm opens out mid-curl so the dumbbells pass beside the hips
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,F_*math.cos(th)-D*math.sin(th),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,YH-1.75,1.35),(0.0,YH+0.10,0.80),40))

@ex
def calf_press_lp():
    F=ZH-0.40; c,sn=math.cos(R(20)),math.sin(R(20)); A=Vector((0,-c,sn)); U=Vector((0,sn,c))
    activate(('medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('fibularis longus','tibialis posterior'))
    rt=Vector((0,Y0,ZH)); T=Vector((0,0.5,0.866)); N=Vector((0,0.866,-0.5))
    box('back',rt+T*0.36+N*0.17,(0.34,0.07,0.74),PAD,(R(-30),0,0)); box('seat',rt+Vector((0,-0.13,-0.135)),(0.36,0.42,0.07),PAD,(R(8),0,0))
    box('frame',(0,Y0-0.45,F+0.05),(0.60,1.9,0.08),STEEL); box('sp',rt+Vector((0,0.05,-0.26)),(0.08,0.30,0.18),STEEL)
    for sx in (1,-1):
        beam('rl',Vector((sx*0.30,Y0-0.30,F+0.10)),Vector((sx*0.30,Y0-0.30,F+0.10))+A*1.25,0.05,STEEL); cyl('hh',(sx*0.29,Y0-0.17,ZH-0.06),(sx*0.29,Y0+0.07,ZH-0.06),RB,PAD); box('hhp',(sx*0.29,Y0+0.075,(F+0.09+ZH-0.06)/2),(0.03,0.03,ZH-0.06-F-0.09),STEEL)
    st=Stack(Y0-1.75,F,1.6); plate=box('plate',(0,0,0),(0.52,0.03,0.42),GREY,(R(-20),0,0)); car=box('car',(0,0,0),(0.66,0.10,0.10),STEEL,(R(-20),0,0))
    X=Vector((1,0,0))
    def pose(p):
        e=smooth(p); reset(); spine(-30,(0.7,0.1,0.1,0.1)); rot('neck',R(12),'X'); rot('head',R(10),'X'); d=OPT.get('cp_d',0.70)
        for sgn,s in ((1,'L'),(-1,'R')):
            hp=PB['thigh'+s].head.copy(); fa=Matrix.Rotation(R(OPT.get('cp_a0',-18)+OPT.get('cp_rng',48)*e),3,X)@U      # ankle: from dorsiflexed (heel past the plate edge) to pointed
            leg(s,sgn,hp+A*d+Vector((sgn*0.03,0,-0.02)),(sgn*0.25,0,1),tuple(fa))
            arm(s,sgn,(sgn*0.29,Y0-0.06,ZH-0.06),(0,1,0.3),(-sgn,0,0),bar=(0,1,0))
        b=(PB['footL'].tail+PB['footR'].tail)/2
        return dict(b=b)
    s0=[None]
    def update(st_,p):
        b=st_['b']; sA=b.dot(A)
        if s0[0] is None: s0[0]=sA
        base=b+A*0.03; plate.location=base+U*0.19; car.location=plate.location+A*0.07      # balls of the feet on the lower edge of the plate, heels hang below
        st.set(max(0.0,sA-s0[0])*0.9)
    return dict(F=F,pose=pose,update=update,cam=((3.5,Y0-1.05,F+1.35),(0.0,Y0-0.42,F+0.52),66))

@ex
def rope_overhead_ext():
    # high-pulley version: back to the stack, staggered stance, torso leaning forward, rope behind the head; the cable runs straight
    # from the rope knot up to the pulley above and behind. The low-pulley version needed the cable to bend in mid-air behind the
    # neck (it would otherwise pass through the back), and the rope at the hands looked unconnected to the cable.
    ty=Y0+0.95; H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty-0.20,OPT.get('ro_pz',1.98))); pulley(tuple(PP)); beam('hiarm',(0,ty,PP.z+0.075),(0,ty-0.20,PP.z+0.075),0.05,STEEL)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('ro_hip',16)),'X'); move('pelvis',(0,Y0,ZH-0.07)); spine(OPT.get('ro_lean',14)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        leg('L',1,(0.12,Y0-0.30,0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36)); leg('R',-1,(-0.12,Y0+0.24,0.068),(0,-1,0.15),(-0.06,-0.93,-0.36))
        Tc=tf('chest').to_3x3(); up=(Tc@Vector((0,0,1))).normalized(); fw=(Tc@Vector((0,-1,0))).normalized()
        u=(up+fw*OPT.get('ro_uf',0.30)).normalized(); bk=(up.cross(Vector((1,0,0)))).normalized()
        if bk.dot(fw)>0: bk=-bk      # behind the head, square to the upper arm
        bk=(bk-bk.dot(u)*u).normalized(); th=R(OPT.get('ro_t0',140)-OPT.get('ro_rng',128)*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+(u+Vector((-sgn*0.10,0,0))).normalized()*PB['upper'+s].bone.length      # elbows close to the head
            f=u*math.cos(th)+bk*math.sin(th); lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; mid_=(sh+E_+f*lf_)/2
            g[s]=arm(s,sgn,E_+f*(lf_+0.075)+Vector((-sgn*0.025,0,0)),E_-mid_,Vector((-sgn,0,0)),sq=0.04,via=(tf('chest').to_3x3()@Vector((0,-1,0))))
        Th=tf('head').to_3x3(); hc=PB['head'].head+(Th@Vector((0,0,1))).normalized()*0.09
        return dict(g=g,f=f,hc=hc)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; d=(PP-m).normalized(); kn=m+d*OPT.get('ro_kn',0.16)      # rope ends hang from the knot, which points at the pulley
        for s in 'LR': setcyl(rp[s],g[s],kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if OPT.get('rodbg'):
            hc=st_['hc']; v=PP-kn; t_=max(0,min(1,(hc-kn).dot(v)/v.dot(v))); print('RO p %.2f cable-head %.3f knot z %.2f'%(p,(kn+v*t_-hc).length,kn.z))
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))      # extending the arms pulls cable out of the pulley: the stack rises
    return dict(F=0.0,pose=pose,update=update,cam=((2.85,Y0-1.05,1.50),(0.0,Y0+0.30,1.20),36))

@ex
def db_kickback():
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus','spinal part of&deltoid'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.10,ZH-0.08)); rot('pelvis',R(OPT.get('kb_hip',62)),'X'); spine(10); rot('neck',R(-22),'X'); rot('head',R(-10),'X')
        stand_legs(Y0-0.04,OPT.get('kb_wx',0.10),-1.0,0.06); g={}
        Tc=tf('chest').to_3x3(); bk=(Tc@Vector((0,0,-1))).normalized(); dn=(Tc@Vector((0,-1,0))).normalized()      # along the torso toward the hips; toward the floor
        th=R(OPT.get('kb_t0',6)+OPT.get('kb_rng',80)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+bk*PB['upper'+s].bone.length*0.97+Vector((sgn*OPT.get('kb_ex',0.08),0,0))      # upper arm pinned along the torso, a little out so the dumbbells hang beside the thighs
            D=Vector((0,0,-1)); B=(bk-bk.dot(D)*D).normalized(); f=D*math.cos(th)+B*math.sin(th)
            lf_=(PB['fore3'+s].bone.tail_local-PB['fore1'+s].bone.head_local).length; mid_=(sh+E_+f*lf_)/2
            g[s]=arm(s,sgn,E_+f*(lf_+0.075),E_-mid_,Vector((-sgn,0,0)),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.55,Y0-1.35,1.40),(0.0,Y0+0.05,0.85),40))

@ex
def db_pullover():
    OPT.setdefault('pronfix',1); OPT.setdefault('shr',[0.06,0.13])      # narrow linear zone at the shoulder: with the default 9-20 cm blend the lat twisted into a ribbon at the armpit and 'slid' as the arm swept overhead
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('sternocostal head of pectoralis major','latissimus dorsi'),('long head of triceps brachii','serratus anterior','teres major'))
    db=dumbbell(0.06,0.115,0.07)
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}
        a=R(OPT.get('po_a0',85)-OPT.get('po_rng',80)*e); Rr=OPT.get('po_r',0.56)      # from behind the head, arms about in line with the torso (85), to over the chest (5); 105 was ~195 deg of shoulder flexion, past the anatomical range
        sm=(PB['upperL'].head+PB['upperR'].head)/2; d=Vector((0,math.sin(a),math.cos(a))); H=sm+d*Rr
        via=tf('chest').to_3x3()@Vector((0,-1,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,H+Vector((sgn*0.045,0,0)),(sgn*1.0,0.0,-0.3),Vector((0,math.cos(a),-math.sin(a))),sq=0.03,bar=(1,0,0),via=via)
        return dict(g=g)
    def update(st_,p): place(db,(st_['g']['L']+st_['g']['R'])/2,Vector((1,0,0)))
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.05,1.60),(0.0,YH+0.40,0.75),44))

@ex
def hack_squat():
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','soleus','gastrocnemius'))
    TH=R(OPT.get('hk_th',40)); TU=Vector((0,math.sin(TH),math.cos(TH))); Dr=-TU; BN=Vector((0,math.cos(TH),-math.sin(TH)))      # torso leans back TH from vertical; the sled runs down the back pad toward the platform; BN points behind the back
    sled={k:box(k,(0,0,0),sz,PAD) for k,sz in (('hback',(0.40,0.08,0.62)),('shL',(0.13,0.22,0.09)),('shR',(0.13,0.22,0.09)))}
    hg={s:cyl('hg'+s,(0,0,0),(0,0,0.1),RB,PAD) for s in 'LR'}
    FY=Y0-OPT.get('hk_fy',0.50); box('platform',(0,FY-0.02,OPT.get('hk_pz',0.115)),(0.70,0.50,0.05),GREY,(R(-14),0,0)); box('pbase',(0,FY,0.05),(0.74,0.62,0.10),STEEL)
    built={}
    def pose(p):
        e=smooth(p); reset(); P0=Vector((0,Y0+OPT.get('hk_y0',0.10),ZH-0.06)); s0=OPT.get('hk_s0',0.07); P=P0+Dr*(s0+(OPT.get('hk_dist',0.40)-s0)*e)      # start s0 down the sled: at P0 the legs were locked straight and the feet hung 4 cm above the platform
        rot('pelvis',-TH,'X'); move('pelvis',P); rot('neck',R(18),'X'); rot('head',R(6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.18,FY,0.21),(sgn*0.45,-1,0.3),(sgn*0.25,-0.99,-0.12))      # foot flat on the platform: the floor-flat foot (21 deg down to the ball) tilted up by the platform's 14 deg; (.., +0.22) pointed the foot UP and the toes floated 6-7 cm above the platform
        g={}; Tc=tf('chest'); R3=Tc.to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); gp=sh+R3@Vector((sgn*0.10,-0.16,0.04))
            g[s]=arm(s,sgn,gp,R3@Vector((sgn*0.8,0.4,-0.6)),R3@Vector((-sgn,0,0)),sq=0.04,bar=tuple(R3@Vector((0,0.6,0.8))))
        back=(PB['spine2'].head+PB['chest'].head)/2
        return dict(g=g,back=back,sh={s:PB['upper'+s].head.copy() for s in 'LR'},R3=R3)
    def update(st_,p):
        R3=st_['R3']; up=(R3@Vector((0,0,1))).normalized()
        q=up.to_track_quat('Z','Y').to_euler()
        sled['hback'].location=st_['back']+BN*0.15-up*0.08; sled['hback'].rotation_euler=q
        for s,k in (('L','shL'),('R','shR')): sled[k].location=st_['sh'][s]+up*0.11+BN*0.02; sled[k].rotation_euler=q
        for sgn,s in ((1,'L'),(-1,'R')):
            ax=(R3@Vector((0,0.6,0.8))).normalized(); setcyl(hg[s],st_['g'][s]-ax*0.07,st_['g'][s]+ax*0.07)
        if 'rails' not in built:      # rails parallel to the back pad, behind it
            b=st_['back']+BN*0.24
            for sx in (1,-1): beam('rail',b+Vector((sx*0.26,0,0))+TU*0.70,b+Vector((sx*0.26,0,0))+Dr*1.10,0.05,STEEL)
            built['rails']=1
    return dict(F=0.0,pose=pose,update=update,cam=((2.65,Y0-1.75,1.30),(0.0,Y0-0.05,0.75),40))
