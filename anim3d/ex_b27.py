# ex_b27.py — batch 27 (exec'd by ex_an.py after ex_b26.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _back_bar():
    """barbell on the upper back, hands wide (as in back_squat); call after the torso and legs are posed"""
    Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized(); g={}
    for sgn,s in ((1,'L'),(-1,'R')):
        rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
    return dict(g=g,c=c,ax=ax)

@ex
def wide_stance_bb_squat():
    # Wide_Stance_Barbell_Squat: bar on the upper back, feet well outside the shoulders with the toes out; sit down between the heels
    # with the knees tracking over the toes to parallel, stand back up
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus','gluteus maximus','adductor magnus'),('adductor longus','long head of biceps femoris','longissimus','iliocostalis','soleus'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); pz=0.80-OPT.get('ws_dz',0.31)*e; py=Y0+0.02+OPT.get('ws_dy',0.14)*e
        rot('pelvis',R(4+OPT.get('ws_hip',30)*e),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-12*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*OPT.get('ws_w',0.32),Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,32),(sgn*0.45,-0.82,-0.36))
        return _back_bar()
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((1.35,Y0-3.05,1.40),(0.0,Y0+0.05,0.85),38))

@ex
def front_squat_to_bench():
    # Front_Barbell_Squat_To_A_Bench: front squat (bar on the front delts, elbows high) sitting back until the glutes touch a flat
    # bench behind, then stand up
    OPT.setdefault('fs_dz',0.285); OPT.setdefault('fs_dy',0.14); OPT.setdefault('fs_z',1.39); OPT.setdefault('fc_z',0.075)
    flat_bench(Y0+0.74,0.42,L=1.20)
    d=EXS['front_squat'](); base=d['pose']
    def pose(p):      # crossed-arm grip (the instructions say so; v1 reused the clean grip of front_squat - user asked if the grip was right)
        st_=base(p); rot('neck',R(-OPT.get('fc_neck',10)),'X'); Tc=tf('chest'); T3=Tc.to_3x3(); c=st_['c']; ax=st_['ax']      # chin up over the crossed forearms
        up=(T3@Vector((0,0,1))).normalized(); fw=(T3@Vector((0,-1,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            lift=OPT.get('fc_lz',0.03) if s=='L' else 0.0      # left forearm crosses over the right one
            W=c+ax*(-sgn*OPT.get('fc_x',0.07))+up*(OPT.get('fc_z',0.045)+lift)+fw*OPT.get('fc_y',0.035)      # wrist in front of the throat, hand on top of the bar over the other shoulder
            hd=(ax*(-sgn)-fw*OPT.get('fc_hb',0.35)).normalized()
            arm(s,sgn,W,T3@Vector((sgn*OPT.get('fc_px',0.25),-1.0,OPT.get('fc_pz',-0.35))),-up,grab=False,roll=OPT.get('fc_roll',0))
            aim('hand'+s,hd-up*0.15); upd()
            ka_=(PB['index0'+s].head-PB['little0'+s].head).normalized()
            for f_ in FING:      # fingers hooked down over the far side of the bar
                for k_,a_ in ((1,0.55),(2,0.55)): rot('%s%d%s'%(f_,k_,s),-sgn*a_,ka_)
        return st_
    d['pose']=pose; d['cam']=tuple(OPT.get('fc_cam',d['cam'])); return d

@ex
def zercher_squat():
    # Zercher_Squats: the bar rests in the crooks of the elbows in front of the lower chest, hands clasped together in front of the
    # chest, torso upright; squat to parallel and stand back up
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','rectus abdominis','biceps brachii','longissimus','iliocostalis'),through=ERECT)
    bb=barbell(0.20,1.0,1)
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('zs_dz',0.33)*e; py=Y0+0.02+OPT.get('zs_dy',0.13)*e
        rot('pelvis',R(3+OPT.get('zs_hip',26)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-8*e),'X'); rot('neck',R(-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.20,Y0-0.04,0.068),(sgn*0.45,-1,0.1),(sgn*0.30,-0.88,-0.36))
        Tc=tf('chest'); T3=Tc.to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            E=Tc@Vector((sgn*OPT.get('zs_ex',0.15),-OPT.get('zs_ey',0.24),OPT.get('zs_ez',1.15))); W=Tc@Vector((sgn*0.035,-OPT.get('zs_wy',0.31),OPT.get('zs_wz',1.39)))
            g[s]=arm(s,sgn,W,E-(PB['upper'+s].head+W)/2,T3@Vector((-sgn,0,0)),grab=False)      # elbows bent hard in front, fists together
        cr=[PB['fore1'+s].head.lerp(PB['hand'+s].head,0.16) for s in 'LR']; up=(T3@Vector((0,0.35,1))).normalized()
        c=(cr[0]+cr[1])/2+up*OPT.get('zs_bu',0.11); ax=(T3@Vector((1,0,0))).normalized()      # bar sits on top of the forearms just past the elbows
        return dict(g=g,c=c,ax=ax)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((2.30,Y0-2.10,1.40),(0.0,Y0+0.05,0.85),38))

@ex
def bb_side_split_squat():
    # Barbell_Side_Split_Squat: bar on the upper back, very wide stance with the left foot turned out; sit down toward the left
    # bending the left knee while the right leg stays nearly straight, push back up
    OPT.setdefault("devmax",50)
    activate(('rectus femoris&left','vastus&left','gluteus maximus&left','adductor magnus&right'),('adductor longus&right','gracilis&right','long head of biceps femoris&left','soleus&left'),through=ERECT)
    bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(6+12*e),'X'); move('pelvis',(OPT.get('ss_dx',0.24)*e,Y0+0.03*e,OPT.get('ss_z0',0.74)-OPT.get('ss_dz',0.21)*e)); rot('neck',R(-8*e),'X')
        an=(0.45,Y0-0.04,0.068); leg('L',1,an,knee_over_toes('L',1,an,40),(0.55,-0.76,-0.34))
        leg('R',-1,(-0.45,Y0-0.04,0.068),(-0.25,-1,0.15),(-0.20,-0.90,-0.36))
        return _back_bar()
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((0.95,Y0-3.25,1.35),(0.10,Y0+0.05,0.80),38))

@ex
def elevated_back_lunge():
    # Elevated_Back_Lunge: bar on the upper back, both feet on a low platform; step the right foot back down to the floor and lower
    # until the rear knee nearly touches it, drive back up onto the platform
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','long head of biceps femoris','semitendinosus','soleus','gastrocnemius'),through=ERECT)
    H=OPT.get('eb_h',0.15); box('plat',(0,Y0-0.06,H/2),(0.62,0.50,H),GREY,None,0.012); bb=barbell(0.225,1.05,1)
    def ss(a,b,x): t=max(0.0,min(1.0,(x-a)/(b-a))); return t*t*(3-2*t)
    def pose(p):
        e=smooth(p); reset(); ky=ss(0.10,1.0,e); kz=ss(0.25,1.0,e); kf=ss(0.0,0.62,e)
        move('pelvis',(0,Y0+0.01+OPT.get('eb_dy',0.36)*ky,0.825+H-OPT.get('eb_dz',0.45)*kz)); rot('pelvis',R(-3*kz),'X')
        leg('L',1,(0.12,Y0-0.06,H+0.068),(0.15,-1,0.2),(0.07,-0.93,-0.36))
        a0=Vector((-0.12,Y0-0.06,H+0.068)); a1=Vector((-0.12,Y0+OPT.get('eb_back',0.92),0.105)); a=a0.lerp(a1,kf)+Vector((0,0,0.06*math.sin(math.pi*kf)))
        if a.y<Y0+0.22: a.z=max(a.z,H+0.068)      # clear the platform edge before dropping to the floor
        fd=Vector((-0.07,-0.93,-0.36)).lerp(Vector((0,-0.55,-0.83)),ss(0.3,0.75,e))
        leg('R',-1,tuple(a),(0,-1,-0.6*kz+0.2*(1-kz)),tuple(fd)); aim('toeR',Vector((0,-1,-0.3)).lerp(Vector((0,-1,0.02)),ss(0.4,0.8,e)))
        return _back_bar()
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((3.0,Y0-1.05,1.35),(0.0,Y0+0.30,0.82),35))

@ex
def cuban_press():
    # Cuban_Press: standing, upper arms out to the sides level with the shoulders, elbows at 90 deg with the forearms hanging (scarecrow),
    # palms back; rotate the forearms up until the wrists are over the elbows, then press the dumbbells overhead; reverse
    activate(('infraspinatus','teres minor','acromial part of&deltoid'),('scapular spinal part of deltoid','supraspinatus','descending part of&trapezius','triceps brachii'))
    dbs={s:dumbbell(0.045,0.055,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); k1=_seg(p,0.0,0.52); k2=_seg(p,0.48,1.0); reset(); stand_legs(wx=0.16); spine(1); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn,-OPT.get('cu_fw',0.08),0)).normalized()*lu; ph=R(OPT.get('cu_p0',4)+(180-OPT.get('cu_p0',4)-OPT.get('cu_p1',4))*k1)
            f=Vector((0,-math.sin(ph),-math.cos(ph))); pd=Vector((0,math.cos(ph),-math.sin(ph)))      # forearm down -> forward -> up; palm back -> down -> forward
            if k2<=0.0: g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.04,bend=f,tw=R(OPT.get('cu_tw',40)))      # the turn is humeral rotation: the forearm keeps its twist
            else:
                W0=E_+f*lf; W1=Vector((sgn*0.18,sh.y-0.03,sh.z+0.57)); w=W0.lerp(W1,k2)
                g[s]=arm(s,sgn,w,Vector((sgn*0.67,0.05,-0.74)),(0,-1,0.1),sq=0.04,tw=R(OPT.get('cu_tw',40)-15*k2))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.05,Y0-2.75,1.55),(0.0,Y0+0.0,1.25),40))

@ex
def see_saw_press():
    # See-Saw_Press_Alternating_Side_Press: dumbbells at the shoulders, palms toward you (Arnold start); press the left one overhead
    # turning the palm forward while bending sideways to the right, lower it, then the right one bending to the left ('cycle1')
    activate(('clavicular part of&deltoid','acromial part of&deltoid','external oblique'),('triceps brachii','internal oblique','quadratus lumborum','serratus anterior'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        t=p%1.0; kL=(1-math.cos(4*math.pi*t))/2 if t<0.5 else 0.0; kR=(1-math.cos(4*math.pi*(t-0.5)))/2 if t>=0.5 else 0.0
        reset(); stand_legs(wx=0.18); sb=R(OPT.get('sw_b',14))*(kR-kL)
        for b in ('spine1','spine2','spine3','chest'): rot(b,sb/4,'Y')      # + bends to the left (head toward +x)
        g={}
        for sgn,s,k in ((1,'L',kL),(-1,'R',kR)):
            sh=PB['upper'+s].head.copy(); k1=min(1.0,k/0.55); k2=max(0.0,(k-0.35)/0.65)
            lo=Vector((sgn*0.12,sh.y-0.29,sh.z+0.04)); mid=Vector((sgn*0.30,sh.y-0.12,sh.z+0.12)); hi=Vector((sgn*0.20,sh.y-0.04,sh.z+0.57))
            w=lo.lerp(mid,smooth(k1)).lerp(hi,smooth(k2)); pole=Vector((sgn*0.15,-1,-0.7)).lerp(Vector((sgn*1.0,0.15,-0.6)),smooth(k1))
            ph_=math.pi*smooth(k1); pd=Vector((-sgn*math.sin(ph_),math.cos(ph_),0.12))
            g[s]=arm(s,sgn,w,pole,pd,tw=R(20+50*k))      # Arnold-press palm turn with a monotonic forearm twist
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((1.35,Y0-3.05,1.55),(0.0,Y0+0.0,1.15),40))

def _supine_legs(hf,kf,roll=0.0,wx=0.10):
    """legs of a supine body from hip and knee flexion angles (radians); roll tips them further over the head"""
    for sgn,s in ((1,'L'),(-1,'R')):
        hip=PB['thigh'+s].head.copy(); a1=hf+roll; a2=hf+roll-kf
        dt=Vector((0,-math.cos(a1),math.sin(a1))); ds=Vector((0,-math.cos(a2),math.sin(a2)))
        kn=hip+Vector((sgn*(wx-0.09),0,0))+dt*0.41; an=kn+ds*0.36; an.z=max(an.z,0.075)
        pole=kn-(hip+an)/2; foot=(Vector((0,math.sin(a2),math.cos(a2)))*0.9+ds*0.35).normalized()      # knee side; toes toward the front of the shin, a little pointed
        leg(s,sgn,an,(sgn*0.05,pole.y,pole.z),(sgn*0.05,foot.y,foot.z))

@ex
def bottoms_up():
    # Bottoms_Up: lying, legs straight, arms at the sides; tuck the knees to the chest, extend the legs straight up, then roll the
    # pelvis and lift the glutes off the floor; reverse
    YH=Y0; PZ=0.142; floor_mat(YH+0.15)
    activate(('rectus abdominis',),('iliacus','psoas','external oblique','rectus femoris'))
    def pose(p):
        k1=_seg(p,0.0,0.40); k2=_seg(p,0.38,0.72); k3=_seg(p,0.70,1.0)
        supine(PZ+OPT.get('bu_lift',0.07)*k3,YH+0.06*k3,-OPT.get('bu_roll',18)*k3); upd()      # pelvis rolls back and lifts at the end
        rot('spine1',R(OPT.get('bu_roll',18)*k3*0.6),'X'); rot('spine2',R(OPT.get('bu_roll',18)*k3*0.4),'X')      # upper back stays on the floor
        rot('neck',R(6),'X')
        hf=R(110*k1-20*k2); kf=R(OPT.get('bu_kmin',8)+(120-OPT.get('bu_kmin',8))*(k1-k2)); _supine_legs(hf,kf)      # knees never fully straight: under 3 deg the hinge rule picks the other side and the thighs snapped +-30 deg (user: the muscles change between start and end)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.50,OPT.get('bu_hz',0.05)),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))      # palms on the mat (were 13 mm under the floor)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.30,1.15),(0.0,YH+0.05,0.40),40))

@ex
def frog_situp():
    # Frog_Sit-Ups: lying, knees dropped out with the soles together (diamond), arms crossed on the chest; curl the torso up about a
    # quarter of a sit-up pressing the lower back down, lower back
    YH=Y0; PZ=0.142; floor_mat(YH+0.15)
    activate(('rectus abdominis',),('external oblique','iliacus','psoas'))
    def pose(p):
        e=smooth(p); supine(PZ,YH)
        for b,k in (('spine2',9),('spine3',12),('chest',10)): rot(b,R(k*e),'X')
        rot('neck',R(8+12*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*OPT.get('fr_ax',0.06),hip.y-OPT.get('fr_ay',0.52),0.10),(sgn*1.0,-0.1,0.25),(-sgn*0.35,-0.90,-0.10))      # knees out, soles together
        Tc=tf('chest'); T3=Tc.to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):      # each hand on the opposite shoulder, forearms crossed on the chest
            w=Tc@Vector((-sgn*OPT.get('fr_hx',0.13),-OPT.get('fr_hy',0.27),OPT.get('fr_hz',1.24)+(0.035 if s=='L' else 0.0)))
            arm(s,sgn,w,T3@Vector((sgn*0.5,-1.0,-0.9)),T3@Vector((0,1,0)),curl=FLAT,grab=False)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.25,YH-1.55,1.35),(0.0,YH+0.05,0.30),40))

@ex
def decline_oblique_crunch():
    # Decline_Oblique_Crunch: legs hooked on a decline bench, torso held up ~40 deg from the floor, right hand behind the head, left hand
    # on the thigh; crunch up turning the torso to the left until the right elbow nears the left knee, lower back
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); t,n=_decline_bench(YH,PZ,a)
    activate(('external oblique right','internal oblique left','rectus abdominis'),('external oblique left','iliacus','psoas'))
    kr=cyl('kroll',(0,0,0),(0,0,0.1),0.05,PAD); ar=cyl('aroll',(0,0,0),(0,0,0.1),0.042,PAD)
    kb_=beam('kbeam',(0,0,0),(0,0,1),0.05,STEEL); ab_=beam('abeam',(0,0,0),(0,0,1),0.05,STEEL); fb_=beam('fpost',(0,0,0),(0,0,1),0.05,STEEL)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90)-a,'X'); move('pelvis',(0,YH,PZ)); upd(); H0=(PB['thighL'].head+PB['thighR'].head)/2
        reset(); rot('pelvis',R(-90)-a+R(OPT.get('do_t0',52)+OPT.get('do_t1',10)*e),'X'); move('pelvis',(0,YH,PZ)); upd(); H1=(PB['thighL'].head+PB['thighR'].head)/2
        P=PB['pelvis'].head.copy(); move('pelvis',P+(H0-H1)); upd()      # torso raised about the hip joints
        tw=R(OPT.get('do_tw',26))*e
        for b in ('spine2','spine3','chest'): rot(b,tw/3,(PB[b].tail-PB[b].head).normalized())      # right shoulder turns toward the left knee
        for b,kk in (('spine2',6),('spine3',8),('chest',6)): rot(b,R(kk*e),'X')
        rot('neck',R(10+8*e),'X')
        K,A,u,sd=_decline_legs(YH,PZ); km=(K['L']+K['R'])/2; am=(A['L']+A['R'])/2; bi=((-u)+sd).normalized()
        kc=km+bi*OPT.get('dc_kr',0.24); ac=am+Vector((0,-0.97,-0.22)).normalized()*OPT.get('dc_ar',0.095)+sd*(-0.05)
        Th=tf('head'); Rh=Th.to_3x3()
        arm('R',-1,Th@Vector((-0.075,0.085,1.55)),Rh@Vector((-1.0,-0.35,0.1)),Rh@Vector((0.3,-1.0,0.0)),grab=False)      # right hand behind the head, elbow out
        thL=PB['thighL']; td=(thL.tail-thL.head).normalized(); upv=(Vector((0,0,1))-td*td.z).normalized(); arm('L',1,thL.head.lerp(thL.tail,0.55)+Vector((0.02,0,0))+upv*OPT.get('do_hz',0.22),(1.0,0.3,0.0),Vector((0,0,-1)),curl=FLAT,grab=False)      # left hand resting on top of the left thigh
        return dict(kc=kc,ac=ac)
    def update(st_,p):
        kc=st_['kc']; ac=st_['ac']; setcyl(kr,kc+Vector((-0.24,0,0)),kc+Vector((0.24,0,0))); setcyl(ar,ac+Vector((-0.22,0,0)),ac+Vector((0.22,0,0)))
        hi=Vector((0,YH,PZ))+n*0.232+t*(-0.12); setbeam(kb_,hi,kc+Vector((0,0,-0.03))); setbeam(ab_,kc+Vector((0,0,-0.03)),ac); setbeam(fb_,ac,Vector((ac.x,ac.y,0.0)))
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-1.40,1.45),(0.0,YH+0.15,0.85),42))
