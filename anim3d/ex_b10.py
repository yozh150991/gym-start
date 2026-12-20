# ex_b10.py — batch 10 (exec'd by ex_an.py after ex_b9.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md.

@ex
def db_curl():
    # Dumbbell_Bicep_Curl: standing, palms forward, elbows pinned to the sides, curl to shoulder level
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres','clavicular part of&deltoid'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); spine(3); stand_legs(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.04,-0.02,-PB['upper'+s].bone.length)); th=R(16+122*e)
            f=Vector((sgn*OPT.get('dc_out',0.30)*(1-e),-math.sin(th),-math.cos(th))).normalized()      # forearm angled out at the bottom so the bells clear the thighs
            # the outward shift is a direction, not an offset added to the target: an added offset put the hand beyond the arm's reach
            # near full extension, the elbow flicked between straight and bent (flex 2-10-2-14) and the arms jerked at the bottom
            g[s]=arm(s,sgn,E_+f*0.295,(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((-2.35,Y0-2.55,1.45),(0.0,Y0-0.08,0.98),40))

@ex
def bodyweight_squat():
    OPT.setdefault('pronfix',1)
    # Bodyweight_Squat: hands behind the head, elbows out, squat to full depth with the chest up and knees out over the toes
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','soleus','longissimus','iliocostalis'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('bw_dz',0.36)*e; py=Y0+0.02+0.16*e
        rot('pelvis',R(3+30*e),'X'); move('pelvis',(0,py,pz)); rot('chest',R(-8*e),'X'); rot('neck',R(-14*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*0.19,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,22),(sgn*0.35,-0.87,-0.36))
        Th=tf('head'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            w=Th@Vector((sgn*0.065,OPT.get('bw_hy',0.085),OPT.get('bw_hz',1.555)))      # fingertips behind the head, elbows out to the sides
            g[s]=arm(s,sgn,w,(Th.to_3x3()@Vector((sgn*1.0,-0.25,0.15))),Th.to_3x3()@Vector((-sgn*0.3,-1.0,0.0)),grab=False)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.30,Y0-2.20,1.35),(0.0,Y0+0.05,0.82),38))

@ex
def db_bent_row():
    # Bent_Over_Two-Dumbbell_Row: torso almost parallel to the floor, soft knees, palms facing back; row to the waist
    OPT.setdefault('pronfix',1); OPT.setdefault('hingemax',40)
    YH=Y0+0.15; PZ=0.74
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','longissimus','iliocostalis'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('dr_hip',66)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-34),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03,0.068),(sgn*0.25,-1,0.1),(sgn*0.10,-0.93,-0.36))
        T2=tf('spine2'); belly=T2@Vector((0,-0.20,1.02)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); low=Vector((sgn*0.21,sh.y-0.02,sh.z-0.58)); high=Vector((sgn*OPT.get('dr_hx',0.27),belly.y+0.02,belly.z+0.07))      # bells beside the waist, not in it
            g[s]=arm(s,sgn,low.lerp(high,e),(sgn*0.5,1.0,0.3),Vector((0,1,0)),sq=0.04)      # palms toward the legs
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.40,Y0-1.60,1.35),(0.0,Y0+0.05,0.62),40))

@ex
def db_rdl():
    # Stiff-Legged_Dumbbell_Deadlift: dumbbells in front of the thighs, knees slightly bent and fixed, hinge until the bells pass the shins
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('short head of biceps femoris','adductor magnus','longissimus','iliocostalis','multifidus'),through=ERECT)
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); pz=0.81-0.05*e; py=Y0+0.26*e
        rot('pelvis',R(2+74*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-3*e),'X'); rot('neck',R(-34*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,Y0-0.03,0.068),(sgn*0.15,-1,0.05),(sgn*0.10,-0.93,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):      # arms hang straight down from the shoulders, the bells sliding along the thighs and shins
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*OPT.get('sr_x',0.25),sh.y-0.035,sh.z-0.585),(sgn*0.6,1.0,0.0),(-sgn,0,0),sq=0.05)      # bells at the sides, palms in (library: 'by your side')
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.75,Y0-1.85,1.35),(0.0,Y0+0.08,0.84),38))      # whole body in frame standing (target 0.72 cut the head off)

@ex
def barbell_shrug():
    # Barbell_Shrug: bar in front of the thighs, overhand grip a little wider than the shoulders; shoulders straight up
    OPT.setdefault('pronfix',1)
    activate(('descending part of trapezius',),('levator scapulae','transverse part of&trapezius'))
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); stand_legs(); rot('neck',R(-3),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*24*e),'Y'); sh=PB['upper'+s].head.copy()
            g[s]=arm(s,sgn,sh+Vector((sgn*0.06,-OPT.get('bs_f',0.115),-0.575)),(sgn*0.4,1,0),(0,1,0),sq=0.05,bar=(1,0,0))      # bar just in front of the thighs
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((2.30,Y0-2.35,1.55),(0.0,Y0-0.05,1.05),40))

@ex
def vbar_pushdown():
    # Triceps_Pushdown_-_V-Bar_Attachment: high pulley in front, V-bar (grips angled so the thumbs sit higher than the little fingers), elbows pinned
    OPT.setdefault('pronfix',1)
    F=-0.005; ty=Y0-0.95; st=Stack(ty,F,2.25); pp=Vector((0,Y0-0.50,2.02)); pulley(pp); beam('arm',(0,ty,2.14),(0,pp.y+0.1,2.14),0.07,STEEL)
    activate(('lateral head of triceps brachii','medial head of triceps brachii','long head of triceps brachii','anconeus'),('extensor carpi ulnaris','spinal part of&deltoid'))
    vb={s:cyl('vb'+s,(0,0,0),(0,0,0.1),0.014,STEEL) for s in 'LR'}; c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); spine(14); rot('neck',R(-9),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.14,Y0+0.03,0.068),(sgn*0.2,-1,0.2),(sgn*0.08,-0.93,-0.36))
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,-0.035,-PB['upper'+s].bone.length)); th=R(108-96*e)      # elbows a touch forward: forearms clear of the ribs at the top
            fp=Vector((0,math.cos(th),-math.sin(th))); K=(Vector((sgn*0.90,0,0))+fp*0.0+Vector((0,-math.sin(th),-math.cos(th)))*(-0.42)).normalized()      # knuckle line tilted 25 deg: thumb side up
            g[s]=arm(s,sgn,E_+Vector((-sgn*0.06,-math.sin(th)*0.297,-math.cos(th)*0.297)),(sgn*0.1,1,-0.5),(fp*0.85+Vector((-sgn*0.35,0,0))),sq=0.04,bar=tuple(K))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; A=m+(pp-m).normalized()*0.05
        for s in 'LR': setcyl(vb[s],A,g[s]+(g[s]-A).normalized()*0.06)
        setcyl(c1,A,pp); L=(pp-A).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=F,pose=pose,update=update,cam=((3.10,Y0+1.15,1.55),(0.0,Y0-0.30,1.05),40))

@ex
def reverse_barbell_curl():
    # Reverse_Barbell_Curl: overhand (palms-down) grip at shoulder width, elbows pinned; brachioradialis and brachialis work hardest
    OPT.setdefault('pronfix',1)
    activate(('brachioradialis','brachialis'),('biceps brachii','extensor carpi radialis','extensor digitorum right','extensor digitorum left'))
    bb=barbell(0.15,0.72,1)
    def pose(p):
        e=smooth(p); reset(); spine(4); stand_legs(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,-0.025,-PB['upper'+s].bone.length)); th=R(20+112*e)
            g[s]=arm(s,sgn,E_+Vector((sgn*0.0,-math.sin(th)*0.30,-math.cos(th)*0.30)),(sgn*0.1,1,-0.6),(0,math.cos(th),-math.sin(th)),sq=0.04,bar=(1,0,0))      # palm down/back
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((-2.45,Y0-2.55,1.45),(0.0,Y0-0.10,0.98),42))

@ex
def bench_dips():
    OPT.setdefault('pronfix',1)      # palm down with the fingers forward and the arm behind = full pronation + wrist extension
    # Bench_Dips: hands on the bench edge behind, legs straight forward on the heels, body bent ~90 deg at the hips; bend the elbows to ~90 deg
    BT=0.45; BE=Y0+0.12      # bench top height, front edge y
    activate(('triceps brachii',),('clavicular part of&deltoid','sternocostal head of pectoralis major','anconeus'))
    box('bench',(0,BE+0.20,BT-0.04),(1.10,0.40,0.08),PAD); [box('bleg',(sx*0.45,BE+0.20,(BT-0.08)/2),(0.06,0.30,BT-0.08),STEEL) for sx in (1,-1)]
    C_={}
    def pose(p):
        e=smooth(p); g={}
        lu=PB['upperL'].bone.length; lf=(PB['fore3L'].bone.tail_local-PB['fore1L'].bone.head_local).length
        W0=Vector((0.21,BE+OPT.get('bd_wy',0.095),C_.get('wz',BT+0.03)))      # wrist height above the pad: measured once from the flat-palm solve below
        def chord(e_):      # shoulder-to-wrist distance for the elbow flexion at this point of the rep
            th=R(OPT.get('bd_f0',8)+(OPT.get('bd_f1',95)-OPT.get('bd_f0',8))*e_); return math.sqrt(lu*lu+lf*lf+2*lu*lf*math.cos(th))
        def at(pz,ank_y=None,e_=None):
            e_=e if e_ is None else e_
            reset(); rot('pelvis',R(-8),'X'); move('pelvis',(0,BE-OPT.get('bd_py',0.17)-OPT.get('bd_pf',-0.045)*e_,pz))      # hips drift a little back under the pad edge on the way down, so the planted heels need only a slight knee bend (forward drift doubled it)      # hips just in front of the bench edge (0.13 sat the lifter on the bench)
            if ank_y is not None:      # legs straight forward on the heels (app text: legs extended, body bent ~90 deg at the hips); foot ~110 deg to the shin, toes up-forward
                upd()
                for sgn,s in ((1,'L'),(-1,'R')):
                    A=Vector((sgn*0.11,ank_y,OPT.get('bd_az',0.075))); sd=(A-PB['thigh'+s].head).normalized()      # bd_az: heels up on a second bench (weighted_bench_dip)
                    leg(s,sgn,A,(sgn*0.1,-0.3,1.0),(Vector((sgn*0.05,0,0))+Vector((0,sd.z,-sd.y))+0.35*sd).normalized())
            upd(); return (PB['upperL'].head-W0).length
        # the shoulder height is solved from the arm length (v2 used a fixed height: at the top the arms could not reach the bench and the hands hung above it)
        def hands():
            pn=Vector((0,0,-1)); dtop=lambda q: q.z-BT; W=None
            for sgn,s in ((1,'L'),(-1,'R')):      # palm flat on the bench top, knuckles at the front edge, fingers curled down over it
                # (v1 set only the wrist point and a fixed hand angle: the palm floated above the pad at the top and dug into it at the bottom)
                W=Vector((sgn*0.21,BE+OPT.get('bd_wy',0.095),BT+0.03)); hd=Vector((sgn*0.06,-1,0)).normalized()
                for _ in range(6):
                    arm(s,sgn,W,(sgn*0.25,1.0,0.0),(0,1,0),curl=FLAT,grab=False)      # palm faces back before the wrist bends: (0,0,-1) was parallel to the forearm and the twist flipped
                    aim('hand'+s,hd); upd()
                    ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
                    w2=(w_-w_.dot(bd)*bd).normalized(); wp=(pn-pn.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                    g_=palm_dist(s,dtop)
                    if abs(g_)<0.0015: break
                    W=W+pn*g_
                kx=(PB['index0'+s].head-PB['little0'+s].head).normalized()
                for f_ in FING:
                    for k_,a_ in ((1,0.75),(2,0.45)): rot('%s%d%s'%(f_,k_,s),-sgn*a_,kx)
            return [W.z]
        if 'wz' not in C_:
            _bisect(lambda z: at(z,None,0.5),0.15,1.2,chord(0.5)); C_['wz']=hands()[0]; W0.z=C_['wz']      # measured with bent elbows: at full reach the wrist cannot follow the palm search and the loop drifts
        if 'ank' not in C_:
            ae=OPT.get('bd_ae',0.0); _bisect(lambda z: at(z,None,ae),0.15,1.2,chord(ae)); hp=PB['thighL'].head; L=(PB['thighL'].bone.length+PB['shinL'].bone.length)*OPT.get('bd_lk',0.995)      # bd_ae 1: legs set nearly straight at the bottom (heels up on a bench the hips drop away from them)
            C_['ank']=hp.y-math.sqrt(max(0.0,L*L-(hp.z-OPT.get('bd_az',0.075))**2))      # heel placed so the knees are almost straight at the top
        _bisect(lambda z: at(z,C_['ank']),0.15,1.2,chord(e))
        hands()
        if OPT.get('bddbg'): print('BD p=%.2f C=%s W0=%s chord=%.3f dist=%.3f wrist=%s'%(p,{k:round(v,3) for k,v in C_.items()},tuple(round(x,3) for x in W0),chord(e),(PB['upperL'].head-W0).length,tuple(round(x,3) for x in PB['handL'].head)))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.70,Y0-1.30,1.15),(0.0,Y0-0.20,0.55),38))

@ex
def pallof_press():
    # Pallof_Press: side to a cable tower at chest height, handle held at the sternum with both hands, press straight out and resist the rotation
    PY=OPT.get('pp_py',0.44); ty=Y0-PY+0.12; TX=-1.05; st=Stack(ty,0.0,2.25,x0=TX); PP=Vector((TX+0.14,ty-0.12,OPT.get('pp_z',1.20))); pulley(tuple(PP)); beam('pbr',(TX+0.04,ty-0.12,PP.z),PP+Vector((-0.06,0,0)),0.03,STEEL)      # pulley in line with the middle of the hands' travel: level with the body the cable ran back through the right forearm
    activate(('external oblique','internal oblique','rectus abdominis'),('transversus abdominis','clavicular part of&deltoid','gluteus medius'))
    grips={s:cyl('pg'+s,(0,0,0),(0,0,0.11),RB,PAD) for s in 'LR'}; xb=cyl('pxb',(0,0,0),(0,0,0.1),0.010,STEEL); c1=cable((0,0,0),(0,0,1)); lk=cyl('plink',(0,0,0),(0,0,0.04),0.006,STEEL); L0=[None]
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0,ZH-0.07)); spine(2)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,Y0-0.03,0.068),(sgn*0.25,-1,0.2),(sgn*0.10,-0.93,-0.36))
        Tc=tf('chest'); m=Tc@Vector((0,-OPT.get('pp_f',0.28),1.24)); m=m+Vector((0,-OPT.get('pp_reach',0.31)*e,0)); g={}      # press out to nearly straight elbows (0.29 stopped at ~50 deg elbow flex); handle a hand's width in front of the sternum (0.20 put the fists in the chest)
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,m+Vector((sgn*0.042,0,0)),(sgn*0.6,0.3,-1.0),Vector((-sgn,0,0)),sq=0.05,bar=(0,0.25,1))      # palms in, thumbs up
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; ax=Vector((0,0.25,1)).normalized()
        for s in 'LR': setcyl(grips[s],g[s]-ax*0.055,g[s]+ax*0.055)
        setcyl(xb,g['L']-ax*0.06,g['R']-ax*0.06); a0=(g['L']+g['R'])/2-ax*0.06; a=a0-ax*OPT.get('pp_link',0.05); setcyl(lk,a0,a); setcyl(c1,a,PP); L=(PP-a).length
        if L0[0] is None: L0[0]=L
        if OPT.get('prdbg'): print('PRD %.2f'%p,{s_:round(min(_segdist(a,PP,PB[b_+s_].head,PB[b_+s_].tail) for b_ in ('fore1','fore2','fore3','upper')),3) for s_ in 'LR'})
        st.set(max(0.0,OPT.get('pp_pre',0.12)+L-L0[0]))      # the weight hangs in tension the whole time (lifter stepped away from the tower); pressing out barely changes the cable length
    return dict(F=0.0,pose=pose,update=update,cam=((-1.9,Y0-2.86,1.55),(-0.35,Y0-0.16,1.0),30))      # front three-quarter from the tower side: the press goes away from the pulley and the cable reads as a straight sideways pull (the old view pressed toward the camera)

@ex
def single_leg_glute_bridge():
    # Single_Leg_Glute_Bridge: on the back, left foot planted, right knee pulled toward the chest; drive through the left heel to lift the hips
    OPT.setdefault('pronfix',1)
    YS=Y0+0.40; floor_mat(YS-0.25); D_=0.45; PM=R(OPT.get('sg_pm',19))
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','gluteus medius','longissimus','iliocostalis'),through=ERECT)
    def hipz(ph): return D_*math.sin(ph)+0.142*math.cos(ph)
    def pose(p):
        ph=PM*smooth(p); h=hipz(ph); yh=YS-D_*math.cos(ph)+0.122*math.sin(ph)
        reset(); rot('pelvis',R(-90)-ph,'X'); move('pelvis',(0,yh,h)); aim('neck',Vector((0,1,OPT.get('gb_n0',0.25))).lerp(Vector((0,1,OPT.get('gb_n1',0.60))),p)); aim('head',(0,1,OPT.get('gb_h',0.25)))      # head lifted a little: aimed flat it sank 2-3.6 cm into the floor (FLOOR check)
        yk=YS-D_*math.cos(PM)+0.122*math.sin(PM)-0.41*math.cos(PM)
        leg('L',1,(0.13,yk,0.07),(0.15,-0.4,1.0))
        Tp=tf('pelvis').to_3x3(); up_=(Tp@Vector((0,0,1))).normalized(); fw_=(Tp@Vector((0,-1,0))).normalized()      # pelvis frame: 'up' toward the head, 'fw' toward the ceiling
        aim('thighR',(fw_*0.80+up_*0.60+Vector((-0.08,0,0))).normalized()); aim('shinR',(fw_*0.15-up_*1.0).normalized()); aim('footR',(fw_*0.9-up_*0.2).normalized())      # knee pulled toward the chest
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.50,OPT.get('fh_z',0.05)),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))      # palms on the mat (were up to 18 mm under the floor)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,Y0-1.35,1.25),(0.0,Y0+0.15,0.30),44))
