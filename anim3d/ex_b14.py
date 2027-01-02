# ex_b14.py — batch 14 (exec'd by ex_an.py after ex_b13.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _smith_frame(cy):
    for sx in (1,-1):
        for y in (-0.06,0.06): box('rail',(sx*0.66,cy+y,1.10),(0.045,0.045,2.20),STEEL)
        box('rbase',(sx*0.66,cy,0.03),(0.12,0.70,0.06),STEEL)
    box('top',(0,cy,2.20),(1.45,0.18,0.07),STEEL)

@ex
def smith_close_bench():
    # Smith_Machine_Close-Grip_Bench_Press: flat bench under a Smith machine, hands about shoulder width, elbows along the body;
    # the bar runs straight down to the lower chest
    OPT.setdefault('pronfix',1)
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('triceps brachii','pectoralis major'),('clavicular part of&deltoid','anconeus'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH)
        shL,shR=shoulders(); sy=(shL.y+shR.y)/2; sz=(shL.z+shR.z)/2
        if 'c' not in st0: st0['c']=Vector((0,sy-OPT.get('scb_y',0.12),PZ+0.165)); _smith_frame(st0['c'].y)
        c=Vector((0,st0['c'].y,st0['c'].z+(sz+OPT.get('scb_top',0.52)-st0['c'].z)*e)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('scb_x',0.20),0,0)),(sgn*0.45,-0.6,-0.7+0.4*e),(0,-1,0.15),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.45,1.75),(0.0,YH+0.18,0.75),44))

@ex
def smith_calf_raise():
    # Smith_Machine_Calf_Raise: bar on the upper back in a Smith machine, balls of the feet on a block; rise as high as possible on
    # the toes, lower the heels below the block
    OPT.setdefault("devmax",50)
    SZ=0.10; box('step',(0,Y0-0.30,SZ/2),(0.60,0.26,SZ),GREY,None,0.01)
    activate(('medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('fibularis longus','tibialis posterior','flexor hallucis longus'))
    bb=barbell(0.20,1.05,1); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); reset(); a=R(-14+44*e); lf=PB['footL'].bone.length
        ball=Vector((0,Y0-0.20,SZ+0.035)); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf))
        move('pelvis',(0,ank.y+0.03,ank.z+0.745))
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,ank.y,ank.z),(sgn*0.2,-1,0.1),(sgn*0.08,-math.cos(a),-math.sin(a))); aim('toe'+s,(sgn*0.05,-1,0.02))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if 'cy' not in st0: st0['cy']=c.y; _smith_frame(c.y)
        c=Vector((c.x,st0['cy'],c.z))      # the rails keep the bar on one vertical line
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p):
        place(bb,st_['c'],st_['ax'])
        for sx in (1,-1): sl[sx].location=(sx*0.66,st_['c'].y,st_['c'].z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.55,Y0-2.05,1.30),(0.0,Y0-0.02,0.85),38))

@ex
def close_bb_curl():
    # Close-Grip_Standing_Barbell_Curl: straight bar, palms up, hands a few inches apart, elbows at the sides; curl to the chest
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    bb=barbell(0.15,0.72,1)
    def pose(p):
        e=smooth(p); reset(); spine(4); stand_legs(); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.01,-OPT.get('cb_ey',0.07),-lu)); th=R(OPT.get('cb_t0',24)+OPT.get('cb_rng',104)*e)
            f=Vector((-sgn*OPT.get('cb_in',0.30),-math.sin(th),-math.cos(th))).normalized()      # forearms angled in to the close grip (direction from the elbow, never an offset on the target)
            g[s]=arm(s,sgn,E_+f*(lf+OPT.get('cb_fist',0.056)),(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((-2.45,Y0-2.55,1.45),(0.0,Y0-0.10,0.98),42))

@ex
def kb_sumo_high_pull():
    # Kettlebell_Sumo_High_Pull: wide stance, toes out, one bell between the feet held with both hands; drive up with the legs and
    # pull the bell to the upper chest, elbows high and out, then lower it back between the feet
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',180)
    activate(('descending part of&trapezius','acromial part of&deltoid','gluteus maximus','vastus'),('rectus femoris','adductor magnus','biceps brachii','brachialis','clavicular part of&deltoid'),through=ERECT)
    KS=1.2; kb=kettlebell(0.075); kb.scale=(KS,KS,KS)      # a larger bell: both hands fit side by side on its handle
    def pose(p):
        e=smooth(p); q=1-smooth(min(1.0,e/0.6)); ka_=smooth(max(0.0,(e-0.40)/0.60))      # legs drive first, the arms pull in the second part
        reset(); rot('pelvis',R(4+38*q),'X'); move('pelvis',(0,Y0+0.10*q,0.80-OPT.get('sp_dz',0.24)*q)); rot('neck',R(-22*q),'X')
        ta_=R(35)
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.32,Y0-0.06,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,35),(sgn*math.sin(ta_)*0.93,-math.cos(ta_)*0.93,-0.36))
        shL,shR=shoulders(); sm=(shL+shR)/2
        lo=Vector((0,sm.y-OPT.get('sp_ly',0.17),_hang_z(shL,0.045,sm.y-OPT.get('sp_ly',0.17)))); hi=Vector((0,sm.y-OPT.get('sp_hy',0.26),sm.z-OPT.get('sp_hz',0.10)))
        c=lo.lerp(hi,ka_); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*0.045,0,0)),(sgn*OPT.get('sp_px',0.8),OPT.get('sp_py',0.15),OPT.get('sp_pz',0.6)),(0,1,0),sq=0.03,bar=(1,0,0),roll=OPT.get('sp_roll',-60)*ka_)      # elbows lead out and up (pole up: with the hands together a sideways pole let the hands curl up under low elbows and the elbow snapped); humeral external rotation keeps the forearm from spinning 120 deg
        return dict(g=g,c=c)
    def update(st_,p):
        c=(st_['g']['L']+st_['g']['R'])/2; _place_axes(kb,c-Vector((0,0,0.128*KS)),(1,0,0),(0,0,1))      # the bell hangs below the handle
    return dict(F=0.0,pose=pose,update=update,cam=((1.55,Y0-2.80,1.25),(0.0,Y0+0.0,0.70),36))

def _kb_rack(sgn,s,sh,T3):
    return sh+T3@Vector((-sgn*0.05,-OPT.get('kt_rf',0.20),-0.04))

@ex
def alt_kb_press():
    # Alternating_Kettlebell_Press: two bells in the rack; press one overhead while the other stays in the rack, lower, then the other
    # (cyclic, 'cycle2')
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior','external oblique'))
    kbs={s:kettlebell(0.075) for s in 'LR'}
    def pose(p):
        t=p%1.0; reset(); stand_legs(); spine(2)
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            q=t-ph; pr=(1-math.cos(2*math.pi*q/0.5))/2 if 0<=q<0.5 else 0.0      # up and down within its half of the cycle
            sh=PB['upper'+s].head.copy(); rack=_kb_rack(sgn,s,sh,T3); top=sh+Vector((sgn*0.05,0.02,OPT.get('ak_top',0.565)))
            w=rack.lerp(top,pr); pd=(T3@Vector((-sgn,0,0))).lerp(Vector((-sgn*OPT.get('kb_pin',0.2),-1,0)),pr)
            pole=(T3@Vector((sgn*0.25,-0.3,-1.0))).lerp(Vector((sgn*1.0,0.2,0.0)),pr)
            g[s]=arm(s,sgn,w,pole,pd,sq=0.03)
        return dict(g=g)
    def update(st_,p):
        for s in 'LR':
            gp=st_['g'][s]; ka,u_,w_=hand_frame(s); _place_axes(kbs[s],gp-w_*OPT.get('kt_bo',0.135)-u_*0.04,ka,w_)      # bell on the back of the forearm, handle in the palm
    return dict(F=0.0,pose=pose,update=update,cam=((2.40,Y0-2.30,1.45),(0.0,Y0+0.0,1.05),36))

@ex
def kb_row_1arm():
    # One-Arm_Kettlebell_Row: hinged with soft knees, one bell rowed to the stomach; the free hand rests on the thigh above the knee
    OPT.setdefault('hingemax',40); OPT.setdefault('pronfix',1)
    YH=Y0+0.12; PZ=0.75
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','longissimus','iliocostalis'))
    kb=kettlebell(0.075)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('k1_hip',55)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-24),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,Y0-0.03,0.068),(sgn*0.25,-1,0.1),(sgn*0.12,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.20,1.04)); g={}
        sh=PB['upperL'].head.copy(); low=Vector((0.22,sh.y-0.02,sh.z-0.58)); high=Vector((OPT.get('k1_hx',0.31),belly.y+0.06,belly.z))
        g['L']=arm('L',1,low.lerp(high,e),(0.35,1.0,0.3),Vector((-1,0,0)),sq=0.04)
        thR=PB['thighR']; wr=thR.head.lerp(thR.tail,OPT.get('k1_rk',0.80))+Vector((0.0,-OPT.get('k1_rf',0.16),0.02))      # free hand on the front of the thigh above the knee
        arm('R',-1,wr,(-1.0,0.2,-0.2),Vector((0,1,0)),grab=False)
        return dict(g=g)
    def update(st_,p):
        gp=st_['g']['L']; _place_axes(kb,gp-Vector((0,0,0.128)),KA['L'],(0,0,1))
    return dict(F=0.0,pose=pose,update=update,cam=((2.35,Y0-1.65,1.40),(0.0,Y0+0.05,0.62),40))

@ex
def rear_delt_bb_row():
    # Barbell_Rear_Delt_Row: torso near parallel, wide overhand grip; row the bar to the upper chest with the elbows flared out to
    # the sides (upper arms about 90 deg from the torso)
    OPT.setdefault('pronfix',1)
    YH=Y0+OPT.get('rd_yh',0.17); PZ=OPT.get('rd_pz',0.76)
    activate(('scapular spinal part of deltoid','transverse part of&trapezius','rhomboid'),('infraspinatus','teres minor','latissimus dorsi','biceps brachii','brachialis'))
    bb=barbell()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('rd_hip',68)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-30),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.15,-1,0.1),(sgn*0.12,-0.93,-0.36))
        Tc=tf('chest'); chest=Tc@Vector((0,-OPT.get('rd_cf',0.235),OPT.get('rd_cz',1.30))); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*0.36,sh.y-0.02,_hang_z(sh,sgn*0.36,sh.y-0.02))); high=Vector((sgn*0.36,chest.y,chest.z))
            g[s]=arm(s,sgn,low.lerp(high,e),(sgn*1.0,0.15,0.3),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.35,Y0-1.75,1.45),(0.0,Y0+0.05,0.72),40))

@ex
def kb_front_squat():
    # Front_Squats_With_Two_Kettlebells: two bells in the rack, elbows down in front; squat as low as possible between the legs,
    # knees out, chest up
    OPT.setdefault('hingemax',45); OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','longissimus','iliocostalis','soleus','rectus abdominis'),through=ERECT)
    kbs={s:kettlebell(0.075) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); pz=0.815-OPT.get('kf_dz',0.33)*e; py=Y0+0.02+0.14*e
        rot('pelvis',R(3+24*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-6*e),'X'); rot('neck',R(-8*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.21,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,30),(sgn*0.30,-0.88,-0.36))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,_kb_rack(sgn,s,sh,T3),T3@Vector((sgn*0.25,-0.3,-1.0)),T3@Vector((-sgn,0,0)),sq=0.03)
        return dict(g=g)
    def update(st_,p):
        for s in 'LR':
            gp=st_['g'][s]; ka,u_,w_=hand_frame(s); _place_axes(kbs[s],gp-w_*OPT.get('kt_bo',0.135)-u_*0.04,ka,w_)
    return dict(F=0.0,pose=pose,update=update,cam=((2.30,Y0-2.30,1.35),(0.0,Y0+0.03,0.85),38))

@ex
def bb_shrug_behind():
    # Barbell_Shrug_Behind_The_Back: bar held behind the thighs with an overhand grip about shoulder width; shoulders straight up
    OPT.setdefault('pronfix',1)
    activate(('descending part of trapezius',),('levator scapulae','transverse part of&trapezius'))
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); rot('neck',R(-3),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*24*e),'Y'); sh=PB['upper'+s].head.copy()
            g[s]=arm(s,sgn,sh+Vector((sgn*0.05,OPT.get('sb_b',0.135),-OPT.get('sb_z',0.570))),(sgn*0.4,-0.2,0),(0,1,0),sq=0.05,bar=(1,0,0))      # bar just behind the thighs, below the glutes
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.30,Y0+2.10,1.55),(0.0,Y0+0.05,1.00),40))

@ex
def jump_squat():
    # Freehand_Jump_Squat: arms crossed on the chest; squat to parallel, jump straight up off the balls of the feet, land softly
    # back into a shallow squat and stand (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus','gluteus maximus','medial head of gastrocnemius','lateral head of gastrocnemius'),('soleus','adductor magnus','longissimus'),through=ERECT)
    SQ=[(0.0,0.0),(0.34,1.0),(0.46,0.0),(0.62,0.0),(0.74,0.45),(0.90,0.05),(1.0,0.0)]      # squat depth
    AIR=[(0.0,0.0),(0.44,0.0),(0.47,0.02),(0.54,0.12),(0.61,0.02),(0.64,0.0),(1.0,0.0)]      # lift of the whole body (m)
    TOE=[(0.0,0.0),(0.40,0.0),(0.46,1.0),(0.60,1.0),(0.66,0.0),(1.0,0.0)]      # on the toes at take-off and in the air
    def pose(p):
        t=p%1.0; q=max(0.0,min(1.0,_cr(SQ,t))); h=max(0.0,_cr(AIR,t)); tp=max(0.0,min(1.0,_cr(TOE,t)))
        reset(); pz=0.82-0.34*q+h+0.09*tp; py=Y0+0.02+0.15*q
        rot('pelvis',R(3+30*q),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-8*q),'X'); rot('neck',R(-12*q),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=Vector((sgn*0.17,Y0-0.04+0.05*tp,0.068+h+OPT.get('js_tz',0.10)*tp)); fz=-0.36-0.55*tp
            leg(s,sgn,an_,knee_over_toes(s,sgn,tuple(an_),18) if h<0.01 else (sgn*0.2,-1,0.1),(sgn*0.20,-0.88+0.4*tp,fz))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # arms crossed: each hand on the opposite shoulder, the left forearm in front of the right
            lf=s=='L'; w=Tc@Vector(OPT.get('js_w',(-0.10,-0.20,1.36)) if lf else (0.060,-0.210,1.318)); f_=(T3@Vector(OPT.get('js_fd',(-0.75,0.62,0.15)) if lf else (0.72,0.14,0.52))).normalized(); pn=T3@Vector(OPT.get('js_pn',(-0.2,0.7,-0.65)) if lf else (0.12,1.0,-0.10)); pn=(pn-f_*pn.dot(f_)).normalized()
            arm(s,sgn,w,T3@Vector((sgn*0.45,-0.8,-0.85)),pn,curl=(0.15,0.25,0.2),grab=False); _orient(s,f_,pn)      # the palm lies on the opposite shoulder; before, the hand kept the line of the forearm and hung in the air
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,Y0-2.45,1.40),(0.0,Y0+0.04,0.98),37))
