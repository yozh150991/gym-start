# ex_b25.py — batch 25 (exec'd by ex_an.py after ex_b24.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _kneel_tall():
    """kneeling upright on a mat, shins back along the floor (cable_crunch stance)"""
    reset(); move('pelvis',(0,Y0+0.0,OPT.get('kn_z',0.47))); rot('pelvis',R(OPT.get('kn_hip',6)),'X')
    for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0+0.36,OPT.get('kn_az',0.085)),(0,-1,-1.2),tuple(OPT.get('kn_fd',(0,0.97,-0.25)))); aim('toe'+s,tuple(OPT.get('kn_td',(0,1,0.0))))      # feet flatter behind: pointing down, the toes went 3.7-4.9 cm into the floor (FLOOR check)

def _cuff_upd(st,pp,s='L',k=0.6):
    """ankle cuff on the lower shin + straight cable from its outer face to the pulley"""
    cuff=cyl('cuff',(0,0,0),(0,0,0.06),0.05,PAD); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def update(st_,p):
        a=PB['shin'+s].tail.copy(); sd=(PB['shin'+s].tail-PB['shin'+s].head).normalized(); setcyl(cuff,a-sd*0.07,a-sd*0.01)
        m=a-sd*0.04; m=m+(pp-m).normalized()*0.055; setcyl(c1,m,pp); L=(pp-m).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*k))
    return update

@ex
def standing_cable_lift():
    # Standing_Cable_Lift: right side to a low pulley, handle in both hands low by the right knee in a half squat; stand and lift it
    # diagonally across the body to above the left shoulder turning the torso, return
    activate(('external oblique','rectus abdominis'),('internal oblique','clavicular part of deltoid','acromial part of deltoid','gluteus maximus'))
    X0=-1.15; ty=Y0-0.10; st=Stack(ty,-0.005,1.9,x0=X0); PP=Vector((X0+0.25,ty,0.13)); pulley(tuple(PP)); box('lowarm',(X0+0.12,ty,0.06),(0.24,0.06,0.05),STEEL)
    hdl=cyl('dh',(0,0,0),(0,0,0.14),RB,PAD); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.05*(1-e),ZH-OPT.get('cl_sq',0.20)*(1-e))); stand_legs(wx=0.22)
        tw=R(-OPT.get('cl_t0',30)+OPT.get('cl_rng',62)*e)
        for b in ('spine1','spine2','spine3','chest'): rot(b,tw/4,(PB[b].tail-PB[b].head).normalized())      # + turns the chest to the left
        rot('spine2',R(OPT.get('cl_fl',24)*(1-e)),'X'); rot('neck',-tw*0.3,'Z')
        sL=PB['upperL'].head.copy(); sR=PB['upperR'].head.copy(); sm=(sL+sR)/2
        d0=Vector(OPT.get('cl_d0',(-0.38,-0.40,-0.83))).normalized(); d1=Vector(OPT.get('cl_d1',(0.40,-0.55,0.73))).normalized(); d=d0.lerp(d1,e).normalized()
        def far(r): c=sm+d*r; return max((c-sL).length,(c-sR).length)
        hc=sm+d*_bis(far,0.05,0.9,OPT.get('cl_reach',0.555))      # arms straight the whole way: handle at full reach of the farther shoulder (user: arms were bent, handle ended at the face)
        ax=(d1-d0).normalized().cross(Vector((0,-1,0))).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,hc+ax*(0.045 if s=='L' else -0.045),Vector((sgn*0.4,0.6,-0.9)),Vector(OPT.get('cl_pd'+s,(0,-0.5,1) if s=='R' else (-0.6,0.3,0.6))),sq=0.04,bar=ax,tw=(R(OPT.get('cl_twL',10)) if s=='L' else R(OPT.get('cl_twR0',36)+(OPT.get('cl_twR1',140)-OPT.get('cl_twR0',36))*e)))      # hands side by side, left hand on the left (v2 had them crossed: user asked if the arms should cross); left forearm fixed (a free twist flipped 159 -> -6), right one pronates steadily 36 -> 140 (free it jumped 33 -> 116)
        return dict(g=g,hc=hc,ax=ax)
    def update(st_,p):
        hc=st_['hc']; ax=st_['ax']; setcyl(hdl,hc-ax*0.10,hc+ax*0.10); setcyl(c1,hc,PP); L=(PP-hc).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*0.6))
    return dict(F=-0.005,pose=pose,update=update,cam=((0.65,Y0-3.25,1.35),(-0.15,Y0-0.10,1.05),40))

def _segdist(p1,q1,p2,q2,n=40):
    return min((p1.lerp(q1,i/n)-p2.lerp(q2,j/10)).length for i in range(n+1) for j in range(11))
@ex
def pallof_press_rotation():
    # Pallof_Press_With_Rotation: side to a tower at chest height, handle at the sternum in both hands; press it straight out, then
    # turn the torso and arms away from the tower, back to the middle, bring the handle in
    PY=OPT.get('pr_py',0.44); ty=Y0-PY+0.12; TX=-1.05; st=Stack(ty,0.0,2.25,x0=TX); PP=Vector((TX+0.14,ty-0.12,OPT.get('pp_z',1.20))); pulley(tuple(PP)); beam('pbr',(TX+0.04,ty-0.12,PP.z),PP+Vector((-0.06,0,0)),0.03,STEEL)      # user: the cable ran through the right arm; the pulley in line with the middle of the hands' travel (it was level with the body, so the cable ran back along the forearm)
    activate(('external oblique','internal oblique','rectus abdominis'),('transversus abdominis','clavicular part of&deltoid','gluteus medius'))
    grips={s:cyl('pg'+s,(0,0,0),(0,0,0.11),RB,PAD) for s in 'LR'}; xb=cyl('pxb',(0,0,0),(0,0,0.1),0.010,STEEL); c1=cable((0,0,0),(0,0,1)); lk=cyl('plink',(0,0,0),(0,0,0.04),0.006,STEEL); L0=[None]
    def pose(p):
        e=smooth(p); e1=_seg(p,0.0,0.50); e2=_seg(p,0.45,1.0); reset(); move('pelvis',(0,Y0,ZH-0.07)); spine(2)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,Y0-0.03,0.068),(sgn*0.25,-1,0.2),(sgn*0.10,-0.93,-0.36))
        tw=R(OPT.get('pr_tw',34))*e2
        for b in ('spine1','spine2','spine3','chest'): rot(b,tw/4,(PB[b].tail-PB[b].head).normalized())      # + turns away from the tower (to the left)
        Tc=tf('chest'); Rc=Tc.to_3x3(); fw=(Rc@Vector((0,-1,0))).normalized(); fw.z=0; fw.normalize()
        m=Tc@Vector((0,-OPT.get('pp_f',0.28),1.24))+fw*OPT.get('pp_reach',0.31)*e1; g={}
        side=Vector((-fw.y,fw.x,0)).normalized()      # the body's left in the floor plane
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,m+side*sgn*0.042,(Rc@Vector((sgn*0.6,0.3,-1.0))),-side*sgn,sq=0.05,bar=(0,0.25,1))      # palms in, thumbs up
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; ax=Vector((0,0.25,1)).normalized()
        for s in 'LR': setcyl(grips[s],g[s]-ax*0.055,g[s]+ax*0.055)
        setcyl(xb,g['L']-ax*0.06,g['R']-ax*0.06); a0=(g['L']+g['R'])/2-ax*0.06; a=a0-ax*OPT.get('pr_link',0.05); setcyl(lk,a0,a); setcyl(c1,a,PP); L=(PP-a).length
        if OPT.get('prdbg'): print('PRD %.2f'%p,{s_:round(min(_segdist(a,PP,PB[b_+s_].head,PB[b_+s_].tail) for b_ in ('fore1','fore2','fore3','upper')),3) for s_ in 'LR'})      # cable clipped to a link under the handle: it runs below the right forearm when turned away
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,OPT.get('pp_pre',0.12)+L-L0[0]))
    return dict(F=0.0,pose=pose,update=update,cam=((-1.9,Y0-2.86,1.55),(-0.35,Y0-0.16,1.0),30))

@ex
def one_leg_cable_kickback():
    # One-Legged_Cable_Kickback: facing a low pulley ~60 cm away, cuff on the left ankle, hands on the frame, knees and hips soft;
    # kick the left leg back in an arc as high as is comfortable, return
    activate(('gluteus maximus&left',),('long head of biceps femoris&left','semitendinosus&left','semimembranosus&left','gluteus medius&left'))
    X0=0.08; ty=Y0-OPT.get('kk_ty',0.62); st,pp=_low_stack(ty,1,x0=X0)
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.02,ZH-0.03)); rot('pelvis',R(OPT.get('kk_lean',12)),'X'); spine(6); rot('neck',R(-8),'X'); g={}
        leg('R',-1,(-0.12,Y0-0.02,0.068),(-0.25,-1,0.15),(-0.10,-0.93,-0.36))
        hip=PB['thighL'].head.copy(); he=R(OPT.get('kk_h0',-6)+OPT.get('kk_rng',44)*e); kf=R(OPT.get('kk_kf',12)); ph=he+kf
        kn=hip+Vector((0.0,math.sin(he),-math.cos(he)))*0.41; an=kn+Vector((0.0,math.sin(ph),-math.cos(ph)))*0.36; an.x=0.12; an.z=max(an.z,0.075)
        fd=Vector((0.06,-0.93*math.cos(ph)+0.36*math.sin(ph),-0.93*math.sin(ph)-0.36*math.cos(ph)))
        leg('L',1,an,(0.15,-1,-0.25),fd)
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((X0+sgn*0.22,ty,OPT.get('kk_hz',1.15))),(sgn*0.8,0.6,-0.6),Vector((-sgn*0.6,0.5,0)),bar=(0,0,1))      # hands on the stack uprights
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_cuff_upd(st,pp,'L'),cam=((2.95,Y0+0.15,1.25),(0.0,Y0-0.15,0.85),38))

@ex
def cable_lying_tri_ext():
    # Cable_Lying_Triceps_Extension: flat bench with a low pulley behind the head, straight bar in a narrow overhand grip, arms vertical
    # over the chest; bend the elbows to lower the bar toward the forehead with the upper arms still, extend back up
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); st,pp=_low_stack(YH+OPT.get('ct_ty',1.42),-1)
    bar=cyl('cbar',(-0.26,0,0),(0.26,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((-sgn*0.06,OPT.get('ct_uy',0.06),1)).normalized(); E_=sh+u*lu
            ph=math.atan2(u.y,u.z)+R(OPT.get('ct_t0',6)+OPT.get('ct_rng',100)*e); f=Vector((0,math.sin(ph),math.cos(ph)))
            g[s]=_pin_arm(s,sgn,E_,f,lf,Vector((0,-math.cos(ph),math.sin(ph))),sq=0.04,bend=(0,1,0),bar=(1,0,0))
        return dict(g=g)
    cu=_cable_upd(st,pp,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; setcyl(bar,c+Vector((-0.26,0,0)),c+Vector((0.26,0,0))); cu(st_,p)
    return dict(F=-0.005,pose=pose,update=update,cam=((2.65,YH+0.05,1.40),(0.0,YH+0.45,0.75),44))

@ex
def kneeling_high_pulley_row():
    # Kneeling_High_Pulley_Row: kneeling in front of a high pulley, rope held out at arm's length up toward it; pull the rope to the
    # upper chest with the elbows out, squeezing the shoulder blades, return
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius'),('scapular spinal part of deltoid','biceps brachii','brachialis','teres major'))
    ty=Y0-OPT.get('kr_ty',1.45); H=2.25; st=Stack(ty,0.0,H); PP=Vector((0,ty+0.13,H-0.11)); beam('arm',(0,ty,H),(0,ty+0.18,H),0.07,STEEL); pulley(tuple(PP)); floor_mat(Y0+0.05)      # kneeling ~1.4 m back: the cable rises ~35 deg, arms out in front (user: at 1.05 m it looked like a pulldown)
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); _kneel_tall(); spine(-3*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,OPT.get('kr_ret',14)*e,0)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); d=(PP-sh).normalized(); lo=sh+d*0.56+Vector((-sgn*0.12,0,0)); hi=sh+Vector((sgn*0.02,-0.24,-0.06))
            w=lo.lerp(hi,e)+Vector((sgn*0.10*math.sin(math.pi*e),0,0))      # hands travel out a little as the elbows flare
            g[s]=arm(s,sgn,w,Vector((sgn*1.0,0.6,-0.3)),Vector((-sgn,0,0)),sq=0.04,tw=R(OPT.get('kr_tw',96)))      # rope: neutral grip held the whole way (a free twist jumped 139 -> 24)
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(PP-m).normalized()*OPT.get('kr_knot',0.25)
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(rp[s],g[s]+(g[s]-kn).normalized()*0.04,kn)
        setcyl(c1,kn,PP); L=(PP-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L0[0]-L)*0.0+(L-L0[0])))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('kr_cam',((2.85,Y0-2.10,1.45),(0.0,Y0-0.62,1.05),40))))

@ex
def kneeling_single_arm_row():
    # Kneeling_Single-Arm_High_Pulley_Row: kneeling in front of a high pulley, single handle in the left hand at arm's length, palm
    # forward; pull it down to the side of the torso turning the palm toward you, squeeze the shoulder blade, return
    activate(('latissimus dorsi&left','teres major&left'),('rhomboid major left','transverse part of trapezius left','biceps brachii&left','brachialis&left','scapular spinal part of deltoid&left'))
    X0=0.16; ty=Y0-OPT.get('kr_ty',1.45); H=2.25; st=Stack(ty,0.0,H,x0=X0); PP=Vector((X0,ty+0.13,H-0.11)); beam('arm',(X0,ty,H),(X0,ty+0.18,H),0.07,STEEL); pulley(tuple(PP)); floor_mat(Y0+0.05)
    hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); _kneel_tall(); g={}; _clav('L',1,OPT.get('ks_ret',14)*e,0)
        sh=PB['upperL'].head.copy(); d=(PP-sh).normalized(); lo=sh+d*0.56; hi=sh+Vector((0.04,-0.12,-0.34))
        w=lo.lerp(hi,e); pd=Vector((0,-1,0)).lerp(Vector((-1,0.2,0)),e).normalized()      # palm forward -> palm toward the body
        g['L']=arm('L',1,w,Vector((0.6,1.0,-0.4)),pd,sq=0.04,tw=R(OPT.get('ks_tw0',150)-OPT.get('ks_twr',54)*e))      # palm forward (pronated) turning to face the body
        _waist_hand('R',-1)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_dhandle_upd(st,PP,hdl,c1,s='L'),cam=tuple(OPT.get('kr_cam',((2.85,Y0-2.10,1.45),(0.0,Y0-0.62,1.05),40))))

@ex
def bent_low_pulley_lateral():
    # Bent_Over_Low-Pulley_Side_Lateral: bent at the waist until the torso is nearly parallel to the floor, soft knees, left hand on the
    # lower left thigh; the right hand holds a low-pulley handle (pulley to the left) hanging in front; raise the arm out to the side to
    # shoulder level, lower it
    activate(('scapular spinal part of deltoid right','acromial part of deltoid right'),('rhomboid major right','transverse part of trapezius right','infraspinatus right','teres minor right'))
    YB=Y0-OPT.get('bl_yb',0.42); XP=OPT.get('bl_xp',0.62); st=Stack(YB,-0.005,1.9,x0=XP+0.26); pp=Vector((XP,YB,0.13)); pulley(tuple(pp)); box('lowarm',(XP+0.12,YB,0.06),(0.24,0.06,0.05),STEEL)
    hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.12,ZH-0.09)); rot('pelvis',R(OPT.get('bl_hip',70)),'X'); spine(10); rot('neck',R(-24),'X'); rot('head',R(-8),'X')
        stand_legs(Y0-0.04,0.15,-1.0,0.08); g={}
        thL=PB['thighL']; wr=thL.head.lerp(thL.tail,OPT.get('bl_rk',0.80))+Vector((0.0,-OPT.get('bl_rf',0.16),0.02))
        arm('L',1,wr,(1.0,0.2,-0.2),Vector((0,1,0)),grab=False)      # free hand on the front of the left thigh above the knee
        sh=PB['upperR'].head.copy(); a=R(OPT.get('bl_a0',-12)+OPT.get('bl_rng',92)*e); L=OPT.get('bl_L',0.55)
        w=sh+Vector((-(0.03+math.sin(a)*L),0.0,-math.cos(a)*L))
        g['R']=arm('R',-1,w,(-0.3,0.25,1.0),Vector((math.cos(a),0,-math.sin(a))),sq=0.04)
        return dict(g=g)
    return dict(F=-0.005,pose=pose,update=_dhandle_upd(st,pp,hdl,c1,s='R',k=0.6),cam=((-1.35,Y0-2.65,1.55),(0.05,Y0-0.25,0.80),40))

@ex
def db_tri_ext_pronated():
    # Dumbbell_Tricep_Extension_-Pronated_Grip: flat bench, dumbbells straight up over the shoulders, palms toward the feet, elbows in;
    # lower the bells toward the ears with the upper arms still, extend back up
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); dbs={s:dumbbell(0.045,0.05,0.055) for s in 'LR'}
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((sgn*OPT.get('dp_ux',0.10),OPT.get('dp_uy',0.08),1)).normalized(); E_=sh+u*lu
            ph=math.atan2(u.y,u.z)+R(OPT.get('dp_t0',18)+OPT.get('dp_rng',94)*e); f=Vector((0,math.sin(ph),math.cos(ph)))      # top keeps an 18 deg elbow: near-straight (8 deg) the pinned elbow wandered 7-22 mm between frames (user: arms jerk at the end point)
            g[s]=_pin_arm(s,sgn,E_,f,lf,Vector((0,-math.cos(ph),math.sin(ph))),sq=0.04,bend=(0,1,0))      # palms toward the feet, turning with the forearm
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.65,YH+0.05,1.40),(0.0,YH+0.30,0.75),44))

def _one_arm_lying_ext(sup):
    """one dumbbell straight up over the left shoulder; lower it toward the head with the upper arm still; right hand on the left
    upper arm; sup: palm toward the face, else toward the feet"""
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii&left','lateral head of triceps brachii&left','medial head of triceps brachii&left'),('anconeus&left',))
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT); db=dumbbell(0.045,0.05,0.055)
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH); g={}; lu,lf=_arm_len()
        sh=PB['upperL'].head.copy(); u=Vector((OPT.get('oa_ux',0.10),OPT.get('oa_uy',0.08),1)).normalized(); E_=sh+u*lu
        ph=math.atan2(u.y,u.z)+R(OPT.get('oa_t0',18)+OPT.get('oa_rng',94)*e); f=Vector((0,math.sin(ph),math.cos(ph))); pf=Vector((0,-math.cos(ph),math.sin(ph)))
        g['L']=_pin_arm('L',1,E_,f,lf,-pf if sup else pf,sq=0.04,bend=(0,1,0))
        mid=sh.lerp(PB['fore1L'].head,OPT.get('oa_hk',0.80)); arm('R',-1,mid+Vector((-0.06,-0.02,0.0)),Vector(OPT.get('oa_pole',(-0.8,-0.4,0.6))),Vector((1,0,0)),curl=FLAT,grab=False)      # right palm against the left upper arm
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.65,YH+0.05,1.40),(0.0,YH+0.30,0.75),44))

@ex
def one_arm_supinated_tri_ext():
    # One_Arm_Supinated_Dumbbell_Triceps_Extension: lying, one dumbbell over the shoulder, palm toward the face; lower it toward the head
    return _one_arm_lying_ext(True)

@ex
def one_arm_pronated_tri_ext():
    # One_Arm_Pronated_Dumbbell_Triceps_Extension: lying, one dumbbell over the shoulder, palm toward the feet; lower it toward the head
    return _one_arm_lying_ext(False)
