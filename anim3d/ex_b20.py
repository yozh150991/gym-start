# ex_b20.py — batch 20 (exec'd by ex_an.py after ex_b19.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _seg(t,a,b):
    """0 before a, 1 after b, smooth in between"""
    x=max(0.0,min(1.0,(t-a)/(b-a))); return x*x*(3-2*x)

@ex
def zottman_curl():
    # Zottman_Curl: standing, palms in; curl up turning the palms up, at the top turn them down, lower with the palms down, at the
    # bottom turn back to palms in (one full rep per cycle, 'cycle1')
    OPT.setdefault('pronfix',1)
    activate(('biceps brachii','brachialis','brachioradialis'),('extensor carpi radialis','flexor carpi','pronator teres'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        t=p%1.0; k=_seg(t,0.0,0.40)*(1-_seg(t,0.50,0.90))
        twd=96-116*_seg(t,0.02,0.36)+180*_seg(t,0.34,0.56)-64*_seg(t,0.86,1.0)      # palms in 96 -> up -20 -> down 160 -> in 96
        reset(); spine(3); stand_legs(); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.05,-0.02,-lu)); th=R(20+112*k)
            f=Vector((sgn*0.25*(1-k),-math.sin(th),-math.cos(th))).normalized()
            g[s]=_pin_arm(s,sgn,E_,f,lf,(-sgn,0,0),sq=0.05,bend=(0,-1,0),tw=R(twd))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def standing_db_reverse_curl():
    # Standing_Dumbbell_Reverse_Curl: standing, dumbbells at arm's length with the palms down (overhand); curl up with the upper arms
    # still, lower back
    OPT.setdefault('pronfix',1)
    activate(('brachioradialis','brachialis'),('biceps brachii','extensor carpi radialis','extensor digitorum right','extensor digitorum left'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); spine(3); stand_legs(); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.04,-0.04,-lu)); th=R(OPT.get('rv_t0',24)+108*e)
            f=Vector((0,-math.sin(th),-math.cos(th)))
            g[s]=_pin_arm(s,sgn,E_,f,lf,(0,math.cos(th),-math.sin(th)),sq=0.05,bend=(0,-1,0),tw=R(OPT.get('rv_tw',160)))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def drag_curl():
    # Drag_Curl: barbell, palms forward, elbows back; drag the bar up along the front of the body to the chest with the elbows going
    # back (the bar stays in contact with the torso), lower it the same way
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps brachii','short head of biceps brachii','brachialis'),('brachioradialis','scapular spinal part of deltoid'))
    bb=barbell(0.15,0.72,1); ZS=[0.70,0.78,0.90,1.00,1.10,1.20,1.28]; YS=[-0.187,-0.175,-0.189,-0.203,-0.217,-0.231,-0.225]
    def fy(z): return float(np.interp(z,ZS,YS))
    def pose(p):
        e=smooth(p); reset(); spine(2); stand_legs(); g={}
        z=OPT.get('dg_z0',0.78)+(OPT.get('dg_z1',1.20)-OPT.get('dg_z0',0.78))*e; c=Vector((0,fy(z)-OPT.get('dg_gap',0.03),z))      # bar centre just in front of the body surface at that height; start 0.78 (at 0.74 the arms were at full reach and the right fist missed the bar by 13 mm at p 0.1: tools/jerkscan.py)
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.21,0,0)),(sgn*0.25,1.0,-0.2),Vector((0,-1,0)).lerp(Vector((0,-0.3,1)),e),sq=0.04,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((-2.45,Y0-2.55,1.45),(0.0,Y0-0.10,0.98),42))

@ex
def upright_cable_row():
    # Upright_Cable_Row: low pulley in front, straight bar, overhand grip a little narrower than the shoulders; pull the bar up along
    # the body to the chin, elbows leading out and up, lower it back
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','descending part of&trapezius'),('clavicular part of&deltoid','biceps brachii','brachialis','supraspinatus'))
    st,pp=_low_stack(Y0-0.95,1); bar=cyl('cbar',(-0.26,0,0),(0.26,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(3); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.14,sh.y-0.17,sh.z-0.56)); hi=Vector((sgn*0.17,sh.y-0.20,sh.z-0.14))
            g[s]=arm(s,sgn,lo.lerp(hi,e)+Vector((0,-0.05*math.sin(math.pi*e),0)),(sgn*1.0,0.20,0.15),(0,1,0),bar=(1,0,0))
        return dict(g=g)
    cu=_cable_upd(st,pp,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; setcyl(bar,c+Vector((-0.26,0,0)),c+Vector((0.26,0,0))); cu(st_,p)
    return dict(F=-0.005,pose=pose,update=update,cam=((-3.0,Y0-1.75,1.50),(0.0,Y0-0.30,1.00),44))

@ex
def lying_db_tri_ext():
    # Lying_Dumbbell_Tricep_Extension: flat bench, dumbbells over the shoulders on straight arms, palms in, elbows in; upper arms still,
    # lower the bells in a half circle beside the head, extend back up
    OPT.setdefault('pronfix',1)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    dbs={s:dumbbell(0.045,0.055,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((0,OPT.get('ly_uy',0.12),1)).normalized(); E_=sh+u*lu
            ph=math.atan2(u.y,u.z)+R(OPT.get('ly_t0',12)+OPT.get('ly_rng',126)*e); f=Vector((0,math.sin(ph),math.cos(ph)))
            g[s]=_pin_arm(s,sgn,E_,f,lf,Vector((-sgn,0,0)),sq=0.04,bend=(0,1,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.65,YH+0.05,1.40),(0.0,YH+0.30,0.75),44))

@ex
def one_arm_db_upright():
    # Dumbbell_One-Arm_Upright_Row: standing, one dumbbell in front of the thigh, palm toward the body; pull it straight up along the
    # body to the chin with the elbow leading out and up; the free arm hangs at the side
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','descending part of&trapezius'),('clavicular part of&deltoid','biceps brachii','brachialis','supraspinatus'))
    db=dumbbell(0.05,0.06,0.07)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(3); sh=PB['upperL'].head.copy()
        lo=Vector((0.10,sh.y-0.17,sh.z-0.56)); hi=Vector((0.12,sh.y-0.20,sh.z-0.15))
        g={'L':arm('L',1,lo.lerp(hi,e)+Vector((0,-0.05*math.sin(math.pi*e),0)),(1.0,0.20,0.15),(0,1,0),sq=0.04)}
        shR=PB['upperR'].head.copy(); arm('R',-1,shR+Vector((-0.10,0.01,-0.56)),(-0.3,1.0,0.0),(1,0,0),grab=False)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((1.25,Y0-2.85,1.40),(0.0,Y0,1.00),38))

@ex
def pull_through():
    # Pull_Through: facing away from a low pulley, wide stance straddling the cable, rope in both hands; hinge and reach back through
    # the legs, then drive the hips forward to stand tall with the arms straight (glutes), hinge back down
    OPT.setdefault('hingemax',60)
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','adductor magnus','longissimus','iliocostalis'),through=ERECT)
    st,pp=_low_stack(Y0+1.15,-1); rp=_rope(); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); h=1-e; reset(); rot('pelvis',R(4+OPT.get('pt_hip',62)*h),'X'); move('pelvis',(0,Y0+0.20*h,0.80-0.07*h)); rot('neck',R(-28*h),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*OPT.get('pt_w',0.34),Y0-0.02,0.068),(sgn*0.5,-1,0.1),(sgn*0.30,-0.88,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # straight arms hang from the shoulders, the hands between the legs
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,Vector((sgn*0.05,sh.y+OPT.get('pt_back',0.27)*h,sh.z-0.575+0.045*h)),(sgn*0.6,1.0,0.0),(-sgn,0,0),sq=0.05)
        return dict(g=g)
    L0=[None]
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(pp-m).normalized()*0.15
        _rope_ends(rp,g,kn); setcyl(c1,kn,pp); L=(pp-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L0[0]-L))      # the rope moves away from the stack as the hips drive forward
    return dict(F=-0.005,pose=pose,update=update,cam=((2.75,Y0-1.85,1.30),(0.0,Y0+0.25,0.70),40))

@ex
def single_db_front_raise():
    # Single_Dumbbell_Raise: wide stance, one dumbbell held by its head in both hands; raise it on straight arms in front to just above
    # shoulder height and lower it
    activate(('clavicular part of&deltoid',),('acromial part of&deltoid','clavicular head of pectoralis major','serratus anterior'))
    HR=0.06; HL=0.065; HH=0.07; db=dumbbell(HR,HL,HH); ZU=Vector((0,0,1)); XS=Vector((1,0,0))
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.22); spine(-2); g={}
        shL,shR=shoulders(); sm=(shL+shR)/2; a=R(OPT.get('sf_a0',24)+OPT.get('sf_rng',80)*e); d=Vector((0,-math.sin(a),-math.cos(a)))
        HC=sm+d*OPT.get('sf_L',0.60)+Vector((0,-0.05,0))
        def dcyl(q):
            v=q-HC; a_=v.dot(ZU); r=(v-ZU*a_).length; aa=abs(a_)-HH/2; rr=r-HR
            return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
        for sgn,s in ((1,'L'),(-1,'R')):      # palms on the sides of the top head, fingers along the arm and round its rim
            hd_=(d-ZU*0.35).normalized(); P=HC+XS*sgn*(HR+0.022); W=P-hd_*0.045
            for _ in range(5):
                arm(s,sgn,W,(sgn*0.6,1.0,-0.2),XS*(-sgn),grab=False)
                aim('hand'+s,hd_); upd()
                ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
                tp=XS*(-sgn); w2=(w_-w_.dot(bd)*bd).normalized(); wp=(tp-tp.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                g_=palm_dist(s,dcyl,pt=0.022)
                if abs(g_)<0.0015: break
                W=W-XS*sgn*g_
            close_fingers(s,0.75); cup_shape(s,dcyl,ft=0.012)
        return dict(c=HC-ZU*(HH/2+HL),f=ZU)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['f']),cam=((2.35,Y0-2.55,1.40),(0.0,Y0-0.10,1.05),40))

@ex
def one_arm_db_preacher():
    # One_Arm_Dumbbell_Preacher_Curl: one upper arm on the preacher pad, palm up; lower until the arm is almost straight and curl back
    # to shoulder height; the free forearm rests on the pad
    OPT.setdefault('pronfix',1)
    PZ=0.60; YH=Y0
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    db=dumbbell(0.05,0.06,0.07); built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(14); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        g={}; els={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.12,0,0))).normalized(); E_=sh+u*lu; els[s]=E_
            if s=='L':
                th=R(OPT.get('op_t0',16)+OPT.get('op_rng',112)*e); f=U*math.cos(th)+V*math.sin(th); pd=V*math.cos(th)-U*math.sin(th)
                g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=V)
            else:
                E2=sh+(E_-sh).normalized()*PB['upper'+s].bone.length; th=R(OPT.get('op_free',22)); f=U*math.cos(th)+V*math.sin(th); W=E2+f*lf
                for b_ in ('upper','fore1','fore2','fore3','hand'): PB[b_+s].matrix_basis=Matrix.Identity(4)
                upd(); arm(s,sgn,W,E2-(sh+W)/2-V*0.03,V*math.cos(th)-U*math.sin(th),grab=False)      # free arm rests extended down the pad, hand open
        if 'pad' not in built:
            m=(els['L']+els['R'])/2; nd=Vector((0,0.69,-0.72)).normalized(); c=m-U*0.08+nd*0.085
            box('ppad',tuple(c),(0.52,0.07,0.36),PAD,(R(-46),0,0))
            for sx in (1,-1): box('ppost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('pfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL); box('pstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)
            built['pad']=c
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.45,YH-1.65,1.45),(0.0,YH-0.30,0.85),40))

@ex
def lying_rear_lateral():
    # Dumbbell_Lying_Rear_Lateral_Raise: chest on an incline bench, arms hanging straight down, palms in; raise the arms out to the
    # sides to shoulder level (rear delts), lower them
    activate(('scapular spinal part of deltoid',),('rhomboid','transverse part of&trapezius','infraspinatus','teres minor','acromial part of deltoid'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    TH=R(OPT.get('lr_th',52)); YP=Y0+0.10; PZ=OPT.get('lr_pz',0.80); built={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',TH,'X'); move('pelvis',(0,YP,PZ)); rot('neck',R(-20),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,YP+0.30,0.068),(sgn*0.15,-1,0.1),(sgn*0.10,-0.93,-0.36))
        Tc=tf('chest'); Rc=Tc.to_3x3(); up=(Rc@Vector((0,0,1))).normalized(); fw=(Rc@Vector((0,-1,0))).normalized()
        if 'pad' not in built:
            c=Tc@Vector((0,-0.155,1.10))+fw*0.04; a=math.atan2(up.z,abs(up.y))
            box('ipad',tuple(c),(0.30,0.08,0.58),PAD,(math.pi/2-a,0,0))
            low=c-up*0.14+fw*0.07; box('ipost',(0,low.y,low.z/2),(0.06,0.06,max(0.05,low.z)),STEEL); box('ibase',(0,low.y,0.03),(0.08,0.50,0.06),STEEL)
            hi_=c+up*0.14+fw*0.07; box('ipost2',(0,hi_.y,hi_.z/2),(0.06,0.06,hi_.z),STEEL); box('ibase2',(0,hi_.y,0.03),(0.50,0.08,0.06),STEEL)
            built['pad']=c
        g={}; a=R(OPT.get('lr_a0',8)+OPT.get('lr_rng',74)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); L=OPT.get('lr_L',0.55)
            w=sh+Vector((sgn*(0.03+math.sin(a)*L),0.0,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.3,0.25,1.0),Vector((-sgn*math.cos(a),0,-math.sin(a))),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.45,Y0-1.65,1.45),(0.0,Y0+0.10,0.70),40))
