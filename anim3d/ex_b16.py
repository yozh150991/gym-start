# ex_b16.py — batch 16 (exec'd by ex_an.py after ex_b15.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

@ex
def standing_db_press():
    # Standing_Dumbbell_Press: standing, feet shoulder width; dumbbells at head height, elbows out at ~90 deg; press overhead
    # without leg drive, lower back to the start
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.16); spine(OPT.get('sd_sp',-2)); rot('neck',R(-3),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*OPT.get('sd_lx',0.30),sh.y-0.08,sh.z+0.07)); hi=Vector((sgn*0.20,sh.y-0.03,sh.z+0.57))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.15,-0.6),(0,-1,0.1))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,Y0-2.55,1.55),(0.0,Y0+0.05,1.10),40))

def _decline_bench(YH,PZ,a):
    """decline bench: pad along the torso (head end low), knee hook roller and ankle rollers; returns torso dir t and pad normal n"""
    t=Vector((0,math.cos(a),-math.sin(a))); n=Vector((0,-math.sin(a),-math.cos(a))); PH=Vector((0,YH,PZ))
    c=PH+n*0.162+t*0.36; box('pad',c,(0.29,1.12,0.08),PAD,(-a,0,0)); box('spine',c+n*0.07,(0.07,1.04,0.05),STEEL,(-a,0,0))
    for tt in (-0.12,0.84):
        q=PH+n*0.232+t*tt; box('post',(0,q.y,q.z/2),(0.06,0.06,q.z),STEEL); box('foot',(0,q.y,0.025),(0.50,0.06,0.05),STEEL)
        for sx in (1,-1): box('cap',(sx*0.25,q.y,0.025),(0.045,0.07,0.056),RUB)
    return t,n

def _decline_legs(YH,PZ):
    """legs hooked at the high end: thighs up toward the feet end, knees bent ~95 deg over a roller, ankles under rollers"""
    b=R(OPT.get('dc_thigh',32)); u=Vector((0,-math.cos(b),math.sin(b))); sd=Vector((0,OPT.get('dc_sy',0.22),-1)).normalized(); K={}; A={}
    for sgn,s in ((1,'L'),(-1,'R')):
        hip=PB['thigh'+s].head.copy(); k_=hip+Vector((sgn*0.03,0,0))+u*PB['thigh'+s].bone.length; a_=k_+sd*PB['shin'+s].bone.length
        leg(s,sgn,a_,(sgn*0.05,-0.6,1.0),(sgn*0.05,-0.80,-0.60)); K[s]=PB['shin'+s].head.copy(); A[s]=PB['shin'+s].tail.copy()
    return K,A,u,sd

def _decline_press(impl):
    OPT.setdefault('pronfix',1)
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); t,n=_decline_bench(YH,PZ,a)
    activate(('sternocostal head of pectoralis major','abdominal part of pectoralis major'),('clavicular head of pectoralis major','triceps brachii','anconeus','clavicular part of&deltoid'))
    kr=cyl('kroll',(0,0,0),(0,0,0.1),0.05,PAD); ar=cyl('aroll',(0,0,0),(0,0,0.1),0.042,PAD); kb_=beam('kbeam',(0,0,0),(0,0,1),0.05,STEEL); ab_=beam('abeam',(0,0,0),(0,0,1),0.05,STEEL); fb_=beam('fpost',(0,0,0),(0,0,1),0.05,STEEL)
    imp=barbell() if impl=='bar' else {s:dumbbell() for s in 'LR'}; st0={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-90)-a,'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(6),'X')
        K,A,u,sd=_decline_legs(YH,PZ); Tc=tf('chest'); shL,shR=shoulders(); sm=(shL+shR)/2
        if impl=='bar':
            cb=Tc@Vector((0,-0.268,OPT.get('dc_bz',1.25))); ct=sm+Vector((0,OPT.get('dc_ty',-0.02),0.545)); wb,wt=0.36,0.34
            if 'rk' not in st0: st0['rk']=1; rack(YH,(ct.y-YH)+0.13,ct.z-0.07)
        else:
            cb=Tc@Vector((0,-0.305,OPT.get('dc_dz',1.16))); ct=sm+Vector((0,OPT.get('dc_ty',-0.02),0.53)); wb,wt=0.30,0.175
        c=cb.lerp(ct,e); g={}; w=wb+(wt-wb)*e
        for sgn,s in ((1,'L'),(-1,'R')):
            pole=Vector((0.9,-0.6,-0.45)).lerp(Vector((0.9,-0.4,-0.2)),e)
            if impl=='bar': g[s]=arm(s,sgn,c+Vector((sgn*w,0,0)),(sgn*pole.x,pole.y,pole.z),(0,-1,0.15),sq=0.05,bar=(1,0,0))
            else: g[s]=arm(s,sgn,c+Vector((sgn*w,0,0)),(sgn*pole.x,pole.y,pole.z),(0,-1,0.15),sq=0.05)
        km=(K['L']+K['R'])/2; am=(A['L']+A['R'])/2; bi=((-u)+sd).normalized()
        return dict(g=g,kc=km+bi*OPT.get('dc_kr',0.24),ac=am+Vector((0,-0.97,-0.22)).normalized()*OPT.get('dc_ar',0.095)+sd*(-0.05))
    def update(st_,p):
        if impl=='bar': g=st_['g']; place(imp,(g['L']+g['R'])/2,g['L']-g['R'])
        else:
            for s in 'LR': place(imp[s],st_['g'][s],KA[s])
        kc=st_['kc']; ac=st_['ac']; setcyl(kr,kc+Vector((-0.24,0,0)),kc+Vector((0.24,0,0))); setcyl(ar,ac+Vector((-0.22,0,0)),ac+Vector((0.22,0,0)))
        hi=Vector((0,YH,PZ))+n*0.232+t*(-0.12)
        setbeam(kb_,hi,kc+Vector((0,0,-0.03))); setbeam(ab_,kc+Vector((0,0,-0.03)),ac); setbeam(fb_,ac,Vector((ac.x,ac.y,0.0)))
    return dict(F=0.0,pose=pose,update=update,cam=((2.55,YH-0.95,1.55),(0.0,YH+0.12,0.70),44))

@ex
def decline_db_press():
    # Decline_Dumbbell_Bench_Press: legs hooked at the end of a decline bench; press the dumbbells from the lower chest to straight
    # arms over the shoulders, lower them back
    return _decline_press('db')

@ex
def decline_bb_press():
    # Decline_Barbell_Bench_Press: legs hooked at the end of a decline bench, medium grip; lower the bar to the lower chest and press it
    # back up over the shoulders
    return _decline_press('bar')

@ex
def bb_calf_raise():
    # Standing_Barbell_Calf_Raise: bar on the upper back (taken from a rack), feet flat, toes forward; rise on the toes as high as
    # possible, lower the heels back to the floor
    OPT.setdefault("devmax",50)
    activate(('medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('fibularis longus','tibialis posterior','flexor hallucis longus'))
    bb=barbell(0.20,1.05,1); st0={}
    def pose(p):
        e=smooth(p); reset(); a=R(OPT.get('bc_a0',21)+OPT.get('bc_rng',38)*e); lf=PB['footL'].bone.length
        ball=Vector((0,Y0-0.20,0.035)); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf))      # foot bone 21 deg down = flat on the floor (FOOT_FLAT); a smaller angle put the heels under the floor
        move('pelvis',(0,ank.y+0.03,ank.z+0.745))
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,ank.y,ank.z),(sgn*0.2,-1,0.1),(sgn*0.08,-math.cos(a),-math.sin(a))); aim('toe'+s,(sgn*0.05,-1,0.02))
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if 'rk' not in st0: st0['rk']=1; rack(Y0,(c.y-Y0)+0.42,c.z-0.04)
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((2.55,Y0-2.05,1.30),(0.0,Y0-0.02,0.85),38))

@ex
def wide_bb_curl():
    # Wide-Grip_Standing_Barbell_Curl: straight bar held at the wide outer grip, palms forward, elbows at the sides; curl to the chest
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    bb=barbell(0.15,0.80,1)
    def pose(p):
        e=smooth(p); reset(); spine(4); stand_legs(); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.02,-OPT.get('wb_ey',0.07),-lu)); th=R(OPT.get('wb_t0',24)+OPT.get('wb_rng',104)*e)
            f=Vector((sgn*OPT.get('wb_out',0.30),-math.sin(th),-math.cos(th))).normalized()      # forearms angled out to the wide grip (direction from the elbow)
            g[s]=arm(s,sgn,E_+f*(lf+OPT.get('wb_fist',0.062)),(sgn*0.1,1,-0.6),(0,-math.cos(th),math.sin(th)),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=((-2.45,Y0-2.55,1.45),(0.0,Y0-0.10,0.98),42))

@ex
def cross_hammer_curl():
    # Cross_Body_Hammer_Curl: standing, palms in; the left dumbbell curls across the body toward the right shoulder over p 0..0.5,
    # then the right one over 0.5..1 (cyclic, 'cycle2'); no twist of the forearm
    activate(('brachioradialis','brachialis'),('long head of biceps brachii','short head of biceps brachii','extensor carpi radialis'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        t=p%1.0; reset(); stand_legs(); g={}; lu,lf=_arm_len()
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            q=t-ph
            k=(1-math.cos(2*math.pi*q/0.5))/2 if 0<=q<0.5 else 0.0
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*(0.05-OPT.get('xh_ein',0.03)*k),0.03-OPT.get('xh_efw',0.18)*k,-lu))
            d=Vector((-sgn*OPT.get('xh_in',0.42)*k,-1.0,0)).normalized(); th=R(10+OPT.get('xh_rng',118)*k)      # straight hammer plane at the bottom (bells clear the thighs), turning across the body as it rises
            f=(d*math.sin(th)-Vector((0,0,1))*math.cos(th)).normalized()
            pv=Vector((d.y,-d.x,0)); pv=pv if pv.x*sgn<0 else -pv      # palm square to the curl plane, facing the midline (thumb up, no forearm twist)
            g[s]=arm(s,sgn,E_+f*0.30+Vector((sgn*0.06*(1-k),0,0)),(sgn*0.1,1,-0.6),pv,sq=0.05)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def smith_ohp():
    # Smith_Machine_Overhead_Shoulder_Press: sitting on a bench with an upright back under a Smith machine, bar in front of the face;
    # press it from chin height to straight arms and lower it back
    OPT.setdefault('pronfix',1)
    ST=0.45; PZ=ST+0.13; YH=Y0; PH=Vector((0,YH,PZ)); incline_bench(PH,ST,OPT.get('so_A',80))
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('so_A',80)-90),'X'); move('pelvis',(0,YH,PZ)); rot('neck',R(-4),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.24,YH-0.46,0.068),(sgn*0.3,-1,0.4),(sgn*0.08,-0.93,-0.36))
        shL,shR=shoulders(); sm=(shL+shR)/2
        if 'cy' not in st0: st0['cy']=sm.y-OPT.get('so_y',0.14); _smith_frame(st0['cy'])
        c=Vector((0,st0['cy'],sm.z+OPT.get('so_lo',0.06)+(OPT.get('so_hi',0.55)-OPT.get('so_lo',0.06))*e)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('so_x',0.27),0,0)),(sgn*1.0,0.15,-0.6+0.3*e),(0,-1,0.1),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,YH-2.25,1.55),(0.0,YH+0.05,1.10),40))

@ex
def smith_upright_row():
    # Smith_Machine_Upright_Row: Smith bar at mid-thigh, overhand grip a little narrower than the shoulders; pull the bar straight up
    # along the body to the chin, elbows leading out and up, lower it back
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','descending part of&trapezius'),('clavicular part of&deltoid','biceps brachii','brachialis','supraspinatus'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(3); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy()
            if 'cy' not in st0: st0['cy']=sh.y-OPT.get('su_y',0.19); _smith_frame(st0['cy'])
            lo=Vector((sgn*OPT.get('bu_x',0.14),st0['cy'],sh.z-0.56)); hi=Vector((sgn*OPT.get('bu_hx',0.17),st0['cy'],sh.z-OPT.get('bu_hz',0.14)))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*1.0,0.20,0.15),(0,1,0),bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.25,Y0-2.65,1.45),(0.0,Y0,0.95),38))

@ex
def plie_db_squat():
    # Plie_Dumbbell_Squat: wide stance, toes turned out, one dumbbell hanging vertically between the legs, both hands on its top head;
    # squat straight down with the torso upright until the thighs are about parallel, knees over the toes, then stand up
    OPT.setdefault('hingemax',180)
    activate(('adductor magnus','adductor longus','gluteus maximus','vastus'),('rectus femoris','gracilis','adductor brevis','soleus'))
    HR=0.06; HL=0.065; HH=0.07; db=dumbbell(HR,HL,HH); ZU=Vector((0,0,1)); XS=Vector((1,0,0))
    def pose(p):
        e=smooth(p); reset(); pz=OPT.get('pl_hi',0.775)-(OPT.get('pl_hi',0.775)-OPT.get('pl_lo',0.55))*e
        rot('pelvis',R(4+OPT.get('pl_tilt',12)*e),'X'); move('pelvis',(0,Y0+0.03*e,pz)); rot('chest',R(-4*e),'X'); rot('neck',R(-6*e),'X')
        ta_=R(OPT.get('pl_toe',40)); sw_=OPT.get('pl_w',0.33)
        for sgn,s in ((1,'L'),(-1,'R')):
            an_=(sgn*sw_,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,math.degrees(ta_)),(sgn*math.sin(ta_)*0.93,-math.cos(ta_)*0.93,-0.36))
        shL,shR=shoulders(); sm=(shL+shR)/2; lu,lf=_arm_len()
        HC=Vector((0,sm.y-OPT.get('pl_fy',0.26),sm.z-OPT.get('pl_drop',0.58)))      # top head centre: the arms hang almost straight, slightly in front of the hips
        def dcyl(q):
            v=q-HC; a=v.dot(ZU); r=(v-ZU*a).length; aa=abs(a)-HH/2; rr=r-HR
            return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
        for sgn,s in ((1,'L'),(-1,'R')):      # palms on the sides of the top head, fingers down and wrapping under its rim
            hd_=(-ZU+Vector((0,-0.15,0))).normalized(); P=HC+XS*sgn*(HR+0.022); W=P-hd_*0.045
            for _ in range(5):
                arm(s,sgn,W,(sgn*0.6,1.0,-0.2),XS*(-sgn),grab=False)
                aim('hand'+s,hd_); upd()
                ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
                tp=XS*(-sgn); w2=(w_-w_.dot(bd)*bd).normalized(); wp=(tp-tp.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                g_=palm_dist(s,dcyl,pt=0.022)
                if abs(g_)<0.0015: break
                W=W-XS*sgn*g_
            close_fingers(s,0.75); cup_shape(s,dcyl,ft=0.012)
            KA[s]=(PB['index0'+s].head-PB['little0'+s].head).normalized()
        return dict(c=HC-ZU*(HH/2+HL),f=ZU)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['f']),cam=((1.50,Y0-2.83,1.25),(0.0,Y0+0.0,0.70),36))

@ex
def seated_triceps_press():
    # Seated_Triceps_Press: sitting on a bench with a short back support, one dumbbell overhead in both hands, palms up under the top
    # head; upper arms by the head, lower the bell behind the head until the forearms near the biceps, extend back up
    OPT.setdefault('pronfix',1)
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT)
    BY=YH+OPT.get('st_by',0.165); box('sback',(0,BY,BT+0.33),(0.30,0.07,0.40),PAD); box('sbpost',(0,BY+0.06,BT+0.07),(0.06,0.05,0.14),STEEL)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    HR=OPT.get('te_hr',0.075); HH=0.05; HL=OPT.get('te_hl',0.065); db=dumbbell(HR,HL,HH); ZU=Vector((0,0,1)); YB=Vector((0,1,0))      # top plate big enough for both palms (0.055 left the palms past the rim)
    def pose(p):
        e=smooth(p); _seated(YH,BT); rot('neck',R(OPT.get('te_neck',10)),'X')
        Rc=tf('chest').to_3x3(); fw=(Rc@Vector((0,-1,0))).normalized(); xs=Vector((1,0,0))
        u=(ZU+YB*OPT.get('te_ub',0.06)).normalized(); bk=(u.cross(xs)).normalized()
        if bk.dot(fw)>0: bk=-bk
        th=R(OPT.get('te_t0',6)+OPT.get('te_rng',110)*e); f=(u*math.cos(th)+bk*math.sin(th)).normalized()
        lu,lf=_arm_len()
        E={s:PB['upper'+s].head+(u+xs*(-sgn)*OPT.get('te_in',0.05)).normalized()*lu for sgn,s in ((1,'L'),(-1,'R'))}
        Em=(E['L']+E['R'])/2; HC=Em+f*(lf+OPT.get('te_hc',-0.028))+YB*OPT.get('te_yb',0.05)+ZU*(HH/2+0.024)
        def dcyl(q):
            v=q-HC; a=v.dot(ZU); r=(v-ZU*a).length; aa=abs(a)-HH/2; rr=r-HR
            return max(aa,rr) if (aa<=0 and rr<=0) else math.hypot(max(aa,0.0),max(rr,0.0))
        for sgn,s in ((1,'L'),(-1,'R')):
            hd_=(xs*sgn*OPT.get('te_hx',0.55)+YB*0.83).normalized()
            P=HC-ZU*(HH/2+0.024)+xs*sgn*OPT.get('te_px',0.062); W=P-hd_*0.045
            pd=-hd_; pd=(pd-pd.dot(f)*f)
            pd=pd.normalized() if pd.length>1e-3 else xs*(-sgn)
            for _ in range(5):
                arm(s,sgn,W,u+xs*sgn*0.25+fw*0.1,pd,grab=False,via=(tf('chest').to_3x3()@Vector((0,-1,0))),roll=OPT.get('te_roll',0)*e)
                aim('hand'+s,hd_); upd()
                ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
                w2=(w_-w_.dot(bd)*bd).normalized(); wp=(ZU-ZU.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                g_=palm_dist(s,dcyl,pt=0.024)
                if abs(g_)<0.0015: break
                W=W+ZU*g_
            close_fingers(s,0.75); cup_shape(s,dcyl,ft=0.012); _thumb_round(s,HC-ZU*(HH/2),ZU)      # thumbs round the handle
            KA[s]=(PB['index0'+s].head-PB['little0'+s].head).normalized()
        return dict(c=HC-ZU*(HH/2+HL),f=ZU)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['c'],st_['f']),cam=((2.70,Y0-1.30,1.45),(0.0,Y0+0.05,0.90),38))
