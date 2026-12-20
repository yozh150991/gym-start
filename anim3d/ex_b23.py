# ex_b23.py — batch 23 (exec'd by ex_an.py after ex_b22.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _low_towers(ty,XP,F=-0.005):
    """two weight towers left and right with a floor pulley on each inner side at x=+-XP (cable flyes on a bench)"""
    st={}; pp={}
    for sx in (1,-1):
        x0=sx*(XP+0.26); st[sx]=Stack(ty,F,1.9,x0=x0); pp[sx]=Vector((sx*XP,ty,0.13)); pulley(tuple(pp[sx]))
        box('lowarm',(sx*(XP+0.11),ty,0.06),(0.22,0.06,0.05),STEEL)
    return st,pp

def _two_handles(st,pp,k=1.0):
    """a single handle in each fist, straight cables to the pulleys; each stack lifts with its own cable"""
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}; L0={}
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); setcyl(cb[s],gp,pp[sgn]); L=(pp[sgn]-gp).length
            if s not in L0: L0[s]=L
            st[sgn].set(max(0.0,(L-L0[s])*k))
    return update

@ex
def front_delt_raise_overhead():
    # Standing_Dumbbell_Straight-Arm_Front_Delt_Raise_Above_Head: dumbbells in front of the thighs, palms toward the thighs; raise the
    # straight arms in a half circle in front to arm's length overhead, lower the same way
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid',),('acromial part of deltoid','clavicular head of pectoralis major','serratus anterior','descending part of&trapezius'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.16); spine(1); g={}; a=R(OPT.get('fo_a0',18)+OPT.get('fo_rng',150)*e); L=0.57
        via=tf('chest').to_3x3()@Vector((0,-1,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*0.05,-math.sin(a)*L,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.7,0.3,-0.4),Vector((0,math.cos(a),-math.sin(a))),via=via,roll=OPT.get('fo_roll',0)*e)      # RULES: overhead through 'forward from the chest'
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.75,Y0-2.25,1.55),(0.0,Y0-0.10,1.25),40))

@ex
def bb_front_raise_overhead():
    # Standing_Front_Barbell_Raise_Over_Head: barbell, overhand grip a little narrower than the shoulders, elbows slightly bent; raise
    # it in front and up until it is directly over the head, lower it back
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid',),('acromial part of deltoid','clavicular head of pectoralis major','serratus anterior','descending part of&trapezius'))
    bb=barbell(0.15,0.72,1)
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.16); spine(1); g={}; a=R(OPT.get('bo_a0',16)+OPT.get('bo_rng',150)*e); L=OPT.get('bo_L',0.56)
        shL,shR=shoulders(); sm=(shL+shR)/2; c=sm+Vector((0,-math.sin(a)*L,-math.cos(a)*L)); via=tf('chest').to_3x3()@Vector((0,-1,0))
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('bo_w',0.16),0,0)),(sgn*0.7,0.3,-0.4),Vector((0,math.cos(a),-math.sin(a))),bar=(1,0,0),via=via,roll=OPT.get('bo_roll',0)*e)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.75,Y0-2.25,1.55),(0.0,Y0-0.10,1.25),40))

@ex
def rear_delt_head_on_bench():
    # Bent_Over_Dumbbell_Rear_Delt_Raise_With_Head_On_Bench: bent forward until the torso is parallel to the floor with the forehead on
    # the top of an incline bench, arms hanging straight down, palms in; raise the arms out to the sides to shoulder level, lower them
    activate(('scapular spinal part of deltoid',),('rhomboid','transverse part of&trapezius','infraspinatus','teres minor','acromial part of deltoid'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}; built={}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+OPT.get('rh_py',0.16),ZH-OPT.get('rh_pz',0.10))); rot('pelvis',R(OPT.get('rh_hip',78)),'X'); spine(6); rot('neck',R(-30),'X'); rot('head',R(-14),'X')
        stand_legs(Y0-0.04,0.17,-1.0,0.08)
        if 'pad' not in built:      # incline bench in front; the top of its back pad under the forehead
            Th=tf('head'); Rh=Th.to_3x3(); fh=Th@Vector((0,-0.105,1.62)); fw=(Rh@Vector((0,-1,0))).normalized()
            a=R(OPT.get('rh_ang',30)); t=Vector((0,-math.cos(a),-math.sin(a))); n=Vector((0,math.sin(a),-math.cos(a)))      # pad runs down and away from the head
            c=fh+fw*OPT.get('rh_gap',0.075)+t*0.40+Vector((0,0,-0.05)); box('ipad',tuple(c),(0.30,0.08,0.80),PAD,(-(math.pi/2-a),0,0))
            lo=c+t*0.40; sc=Vector((0,lo.y-0.17,lo.z-0.03)); box('iseat',tuple(sc),(0.30,0.36,0.08),PAD)      # user ("what is with the bench?"): at 50 deg the pad ran into the floor with the seat lying on it; a 30 deg incline keeps the low end at seat height
            q1=c-t*0.22+n*0.07; q2=sc+Vector((0,0,-0.07)); box('ispine',tuple((q1+lo+n*0.07)/2),(0.07,0.05,0.62),STEEL,(-(math.pi/2-a),0,0))
            for q in (q1,q2): box('ipost',(0,q.y,q.z/2),(0.06,0.06,q.z),STEEL); box('ifoot',(0,q.y,0.025),(0.50,0.06,0.05),STEEL)
            box('ibase',(0,(q1.y+q2.y)/2,0.03),(0.06,abs(q1.y-q2.y)+0.06,0.06),STEEL)
            built['pad']=c
        g={}; a=R(OPT.get('rh_a0',8)+OPT.get('rh_rng',76)*e); L=OPT.get('rh_L',0.55)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*(0.03+math.sin(a)*L),0.0,-math.cos(a)*L))
            g[s]=arm(s,sgn,w,(sgn*0.3,0.25,1.0),Vector((-sgn*math.cos(a),0,-math.sin(a))),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,Y0-1.85,1.55),(0.0,Y0-0.15,0.85),40))

@ex
def curl_over_incline_bench():
    # Standing_One-Arm_Dumbbell_Curl_Over_Incline_Bench: standing behind an incline bench, chest on the top of the back pad, the left
    # upper arm lying down the pad, palm up; curl to the shoulder with the upper arm still, lower until almost straight; the right hand
    # holds the top corner of the pad
    OPT.setdefault('pronfix',1)
    activate(('biceps brachii&left','brachialis&left'),('brachioradialis&left','flexor carpi&left'))
    db=dumbbell(0.05,0.06,0.07); built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized(); ND=Vector((0,0.69,-0.72)).normalized()
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.04,ZH-0.03)); rot('pelvis',R(OPT.get('cb_hip',30)),'X'); spine(OPT.get('cb_sp',16)); rot('neck',R(-14),'X')
        stand_legs(Y0-0.02,OPT.get('cb_wx',0.24),-1.0,0.10); g={}; lu,lf=_arm_len()
        sh=PB['upperL'].head.copy(); u=(U+Vector((0.10,0,0))).normalized(); E_=sh+u*lu
        if 'pad' not in built:
            c=E_+U*OPT.get('cb_up',0.10)+ND*0.085; c.x=E_.x-OPT.get('cb_px',0.06); a=math.atan2(-U.z,-U.y)
            box('ipad',tuple(c),(0.30,0.07,0.84),PAD,(-(math.pi/2-a),0,0)); top=c-U*0.42; bot=c+U*0.42
            box('iseat',(c.x,bot.y-0.16,0.44),(0.30,0.36,0.08),PAD); box('ipost',(c.x,bot.y+0.02,0.22),(0.06,0.06,0.44),STEEL)
            box('ifoot',(c.x,bot.y-0.10,0.03),(0.50,0.08,0.06),STEEL); mid=c+ND*0.05; box('ipost2',(c.x,mid.y-0.10,mid.z/2),(0.06,0.06,mid.z),STEEL)      # back pad held from under its middle, away from the legs
            built['pad']=c; built['top']=top
        th=R(OPT.get('cb_t0',16)+OPT.get('cb_rng',104)*e); f=U*math.cos(th)+V*math.sin(th); pd=V*math.cos(th)-U*math.sin(th)
        g['L']=_pin_arm('L',1,E_,f,lf,pd,sq=0.04,bend=V)
        tp=built['top']+U*OPT.get('cb_hd',0.30); arm('R',-1,Vector((built['pad'].x-0.17,tp.y,tp.z)),(-1.0,0.6,-0.2),(1,0,0),grab=False)      # right hand holds the right edge of the pad near its top
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.45,Y0-1.85,1.45),(0.0,Y0-0.35,0.95),40))

@ex
def flat_bench_cable_fly():
    # Flat_Bench_Cable_Flyes: flat bench between two low pulleys, chest in line with them; arms out to the sides parallel to the floor,
    # palms up, elbows slightly bent; bring the handles together over the chest in a wide arc, open back out
    OPT.setdefault('pronfix',1)
    activate(('sternocostal head of pectoralis major','clavicular head of pectoralis major'),('clavicular part of deltoid','short head of biceps brachii','serratus anterior'))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); st,pp=_low_towers(YH+0.46,OPT.get('fb_xp',0.92))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; ph=R(OPT.get('fb_lo',84)*(1-e)+6*e); L=0.56
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*math.sin(ph)*L,0.02,math.cos(ph)*L))
            g[s]=arm(s,sgn,w,(sgn*0.35,0.35,-1.0),Vector((-sgn*math.cos(ph),0,math.sin(ph))),sq=0.04)
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=((1.65,YH-2.55,1.75),(0.0,YH+0.30,0.70),42))

@ex
def incline_cable_fly():
    # Incline_Cable_Flye: 45 deg incline bench between two floor pulleys, handles together at arm's length in front of the face, elbows
    # slightly bent; lower the arms out to the sides in an arc until the chest stretches, bring them back together
    OPT.setdefault('pronfix',1)
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of deltoid','short head of biceps brachii','serratus anterior'))
    ST=0.45; PZ=ST+0.13; YH=Y0; A=45; incline_bench(Vector((0,YH,PZ)),ST,A); st,pp=_low_towers(YH+0.30,OPT.get('ic_xp',0.92))
    Fr=Vector((0,-math.cos(R(A)),math.sin(R(A)))); X=Vector((1,0,0))
    def pose(p):
        e=smooth(p); _incline_seat(YH,PZ,A); rot('neck',R(8),'X'); g={}; ph=R(6+OPT.get('icf_lo',80)*e); L=0.56      # p=0: hands together in front of the face
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+(X*sgn*math.sin(ph)+Fr*math.cos(ph))*L
            g[s]=arm(s,sgn,w,(sgn*0.35,0.6,-0.8),-X*sgn*math.cos(ph)+Fr*math.sin(ph),sq=0.04)
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=((1.75,YH-2.55,1.65),(0.0,YH+0.15,0.95),42))

@ex
def lying_cable_curl():
    # Lying_Cable_Curl: lying on a mat with the feet against the frame of a low pulley, legs straight, straight bar in an underhand
    # shoulder-width grip, arms along the body; curl the bar toward the chest with the upper arms still, lower back
    OPT.setdefault('pronfix',1)
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi'))
    YH=Y0; PZ=0.142; floor_mat(YH-0.30,2.2); st,pp=_low_stack(YH-OPT.get('lc_ty',0.98),1); bar=cyl('cbar',(-0.26,0,0),(0.26,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(14),'X'); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*OPT.get('lc_w',0.13),hip.y-OPT.get('lc_ly',0.75),0.10),(sgn*0.1,0,1),(sgn*0.05,-0.25,1.0))      # legs straight, soles against the frame
        th=R(OPT.get('lc_t0',22)+OPT.get('lc_rng',104)*e); Yd=Vector((0,-1,0)); ZU=Vector((0,0,1))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.06,-lu,-0.02)); f=(Yd*math.cos(th)+ZU*math.sin(th)).normalized(); pd=(ZU*math.cos(th)-Yd*math.sin(th)).normalized()
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=ZU,bar=(1,0,0))
        return dict(g=g)
    cu=_cable_upd(st,pp,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; setcyl(bar,c+Vector((-0.26,0,0)),c+Vector((0.26,0,0))); cu(st_,p)
    return dict(F=-0.005,pose=pose,update=update,cam=((2.35,YH-1.55,1.25),(0.0,YH-0.25,0.25),42))

@ex
def seated_cable_shoulder_press():
    # Seated_Cable_Shoulder_Press: sitting on a bench between two low pulleys, handles at the shoulders with the upper arms out to the
    # sides and the elbows at 90 deg; press the handles together overhead, lower back
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT); st,pp=_low_towers(YH+0.02,OPT.get('sp_xp',1.05))
    def pose(p):
        e=smooth(p); _seated(YH,BT); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*OPT.get('sp_lx',0.32),sh.y-0.05,sh.z+0.06)); hi=Vector((sgn*0.10,sh.y-0.03,sh.z+0.56))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.15,-0.6),(0,-1,0.1))
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_two_handles(st,pp,0.6),cam=((1.45,YH-3.05,1.45),(0.0,YH,1.05),40))

@ex
def leg_lift():
    # Leg_Lift: standing tall holding a bar in front for balance; lift the left leg behind, bending the knee as in a leg curl while
    # the hip extends a little, the standing leg straight; lower it back
    activate(('gluteus maximus&left',),('long head of biceps femoris&left','semitendinosus&left','semimembranosus&left','gastrocnemius&left'))
    BZ=OPT.get('ll_bz',1.00); BY=Y0-OPT.get('ll_by',0.42); cyl('rbar',(-0.55,BY,BZ),(0.55,BY,BZ),RB,KNURL)
    for sx in (1,-1): box('upr',(sx*0.58,BY,0.80),(0.06,0.06,1.60),STEEL); box('ubase',(sx*0.58,BY,0.03),(0.10,0.50,0.06),STEEL)
    def pose(p):
        e=smooth(p); reset(); spine(OPT.get('ll_sp',6)); rot('neck',R(-4),'X'); g={}
        leg('R',-1,(-0.12,Y0-0.02,0.068),(-0.25,-1,0.15),(-0.10,-0.93,-0.36))
        hip=PB['thighL'].head.copy(); he=R(OPT.get('ll_he',22)*e); kf=R(OPT.get('ll_kf',95)*e); ph=he+kf
        kn=hip+Vector((0.0,math.sin(he),-math.cos(he)))*0.41; an=kn+Vector((0.0,math.sin(ph),-math.cos(ph)))*0.36
        an.x=0.12; an.z=max(an.z,0.068)
        fd=Vector((0.06,-0.93*math.cos(ph)+0.36*math.sin(ph),-0.93*math.sin(ph)-0.36*math.cos(ph)))
        leg('L',1,an,(0.15,-1,-0.25),fd)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*0.21,BY,BZ)),(sgn*0.8,0.5,-0.6),(0,0.2,-1),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((3.05,Y0+0.45,1.35),(0.0,Y0-0.05,0.90),38))

@ex
def alt_deltoid_raise():
    # Alternating_Deltoid_Raise: standing, dumbbells at the sides; raise them in front to shoulder height and lower, then raise them
    # out to the sides to shoulder height and lower (one front + one side rep per cycle, 'cycle1')
    OPT.setdefault('pronfix',1)
    activate(('clavicular part of deltoid','acromial part of deltoid'),('scapular spinal part of deltoid','supraspinatus','descending part of&trapezius'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}; ZU=Vector((0,0,1))
    def pose(p):
        s_=(p%1.0+0.05)%1.0
        fr=_seg(s_,0.04,0.20)*(1-_seg(s_,0.24,0.40)); la=_seg(s_,0.55,0.71)*(1-_seg(s_,0.75,0.90)); az_=_seg(s_,0.40,0.55)*(1-_seg(s_,0.90,1.0))      # front rep, side rep; the palms turn at the bottom over 15 %
        el=R(18+68*(fr+la)); az=R(4+84*az_); L=0.57
        reset(); stand_legs(); spine(2); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); r=Vector((sgn*math.sin(az),-math.cos(az),0))
            w=sh+(r*math.sin(el)-ZU*math.cos(el))*L+Vector((sgn*0.05*(1-az_),-0.04*az_,0))
            pd=(-r*math.cos(el)-ZU*math.sin(el)).normalized(); pole=Vector((sgn*0.7,0.3,-0.4)).lerp(Vector((sgn*0.3,0.6,0.1)),az_)
            g[s]=arm(s,sgn,w,tuple(pole),pd,sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,Y0-2.65,1.50),(0.0,Y0,1.05),40))
