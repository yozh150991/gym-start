# ex_b18.py — batch 18 (exec'd by ex_an.py after ex_b17.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _free_arm_side(s='R',sgn=-1,dx=0.14,dy=0.16,dz=0.50,pd=(0,-1,0)):
    """lying: the free arm hangs relaxed beside the bench; reset from rest every frame (aim() keeps the previous roll)"""
    for b in ('upper','fore1','fore2','fore3','hand'): PB[b+s].matrix_basis=Matrix.Identity(4)
    upd(); sh=PB['upper'+s].head.copy()
    arm(s,sgn,sh+Vector((sgn*dx,-dy,-dz)),(sgn*1.0,-0.2,0.0),pd,grab=False)

def _bar_back_arms(Tc,c,ax):
    g={}
    for sgn,s in ((1,'L'),(-1,'R')):
        rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.42,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
    return g

@ex
def smith_shrug_behind():
    # Smith_Machine_Behind_the_Back_Shrug: Smith bar behind the thighs, overhand shoulder-width grip; shrug the shoulders straight up
    OPT.setdefault('pronfix',1)
    activate(('descending part of trapezius',),('levator scapulae','transverse part of&trapezius'))
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def pose(p):
        e=smooth(p); reset(); stand_legs(); rot('neck',R(-3),'X'); g={}
        if 'cy' not in st0: st0['cy']=(PB['upperL'].head.y+PB['upperR'].head.y)/2+OPT.get('sb_b',0.135); _smith_frame(st0['cy'])
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*24*e),'Y'); sh=PB['upper'+s].head.copy()
            g[s]=arm(s,sgn,Vector((sh.x+sgn*0.05,st0['cy'],sh.z-OPT.get('sb_z',0.570))),(sgn*0.4,-0.2,0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; place(bb,c,Vector((1,0,0)))
        for sx in (1,-1): sl[sx].location=(sx*0.66,c.y,c.z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.30,Y0+2.10,1.55),(0.0,Y0+0.05,1.00),40))

@ex
def smith_split_squat():
    # Smith_Single-Leg_Split_Squat: Smith bar on the upper back, front foot a little ahead under the bar, rear instep on a bench behind;
    # lower until the front thigh is about parallel, drive back up; the bar runs straight down the rails
    OPT.setdefault("devmax",50)
    BT=0.44; bench_x(0,Y0+OPT.get('ss_by',0.73),BT,0.90,0.30)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','gluteus medius','long head of biceps femoris','semitendinosus','soleus'),through=ERECT)
    bb=barbell(); sl={sx:box('slide',(0,0,0),(0.07,0.09,0.12),STEEL) for sx in (1,-1)}; st0={}
    def body(py,e):
        reset(); pz=OPT.get('ss_z0',0.70)-OPT.get('ss_dz',0.24)*e; move('pelvis',(0,py,pz)); spine(3+6*e); rot('neck',R(-4-4*e),'X')
        leg('L',1,(0.11,Y0-OPT.get('ss_fy',0.32),0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36))
        leg('R',-1,(-0.11,Y0+OPT.get('ss_ry',0.565),BT+OPT.get('ss_rz',0.058)),(0,-0.5,-1),(0,0.96,-0.22)); aim('toeR',(0,0.97,-0.15))
        Tc=tf('chest'); return Tc,Tc@Vector((0,0.045,1.395))
    def pose(p):
        e=smooth(p)
        if 'y' not in st0: st0['y']=body(Y0+0.08,0.0)[1].y
        _bis(lambda py:body(py,e)[1].y,Y0-0.15,Y0+0.30,st0['y'])      # the pelvis slides so the bar stays on the rail line
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        if 'rails' not in st0: st0['rails']=1; _smith_frame(c.y)
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    def update(st_,p):
        place(bb,st_['c'],st_['ax'])
        for sx in (1,-1): sl[sx].location=(sx*0.66,st_['c'].y,st_['c'].z)
    return dict(F=0.0,pose=pose,update=update,cam=((2.85,Y0-1.25,1.30),(0.0,Y0+0.12,0.80),34))

@ex
def decline_db_tri_ext():
    # Decline_Dumbbell_Triceps_Extension: legs hooked on a decline bench, dumbbells over the shoulders on straight arms, palms in;
    # upper arms still and vertical, lower the bells in a half circle until the thumbs are beside the ears, extend back up
    OPT.setdefault('pronfix',1)
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    dbs={s:dumbbell(0.045,0.055,0.06) for s in 'LR'}
    def pose(p):
        e=smooth(p); kc,ac=body(); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((-sgn*OPT.get('dt_in',0.0),OPT.get('dt_uy',0.12),1)).normalized(); E_=sh+u*lu
            ph=math.atan2(u.y,u.z)+R(OPT.get('dt_t0',12)+OPT.get('dt_rng',134)*e)      # start in line with the upper arm: a smaller angle asked for hyperextension and the elbow bent the wrong way
            f=Vector((0,math.sin(ph),math.cos(ph))); mid_=(sh+E_+f*lf)/2; W=E_+f*lf; gp=W+f*0.062
            for _ in range(4):      # fist target so the WRIST lands at E_+f*lf: the elbow then stays at E_ (upper arm still)
                g[s]=arm(s,sgn,gp,E_-(sh+W)/2+Vector((0,-0.03,0)),Vector((-sgn,0,0)),sq=0.04); gp=gp+(W-PB['hand'+s].head)      # pole biased to the feet side: with a near-straight arm E_-mid vanishes and the elbow side flipped
            if OPT.get('dtdbg'): print('DT',s,'p=%.2f'%p,'sh',tuple(round(c,3) for c in sh),'E',tuple(round(c,3) for c in PB['fore1'+s].head),'E_',tuple(round(c,3) for c in E_),'W',tuple(round(c,3) for c in PB['hand'+s].head),'grip',tuple(round(c,3) for c in g[s]))
        return dict(g=g,kc=kc,ac=ac)
    def update(st_,p):
        for s in 'LR': place(dbs[s],st_['g'][s],KA[s])
        rollers(st_['kc'],st_['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.65,YH+0.05,1.40),(0.0,YH+0.30,0.80),44))      # from the side: the half circle of the forearms reads clearly

@ex
def one_arm_flat_fly():
    # One-Arm_Flat_Bench_Dumbbell_Flye: flat bench, one dumbbell over the chest on a nearly straight arm, palm in; open the arm out to
    # the side in a wide arc and bring it back; the free arm rests at the side
    BT=0.44; PZ=BT+0.122; YH=Y0; flat_bench(YH+0.30,BT)
    activate(('pectoralis major',),('clavicular part of&deltoid','biceps brachii','coracobrachialis'))
    db=dumbbell(0.05,0.065,0.07)
    def pose(p):
        e=smooth(p); supine(PZ,YH); rot('neck',R(4),'X'); feet_floor(YH)
        ph=R(OPT.get('fly_lo',76)*(1-e)+6*e); sh=PB['upperL'].head.copy(); L=0.56
        w=sh+Vector((math.sin(ph)*L,0.03,math.cos(ph)*L))
        g={'L':arm('L',1,w,(0.35,0.35,-1.0),Vector((-math.cos(ph),0,math.sin(ph))))}
        _free_arm_side()
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((2.45,YH-1.35,1.70),(0.0,YH+0.18,0.62),46))

@ex
def db_scaption():
    # Dumbbell_Scaption: light dumbbells at the sides, thumbs up; raise the straight arms forward and out, ~30 deg from the frontal
    # plane, to shoulder height and lower them
    activate(('acromial part of deltoid','clavicular part of deltoid','supraspinatus'),('descending part of&trapezius','serratus anterior'))
    dbs={s:dumbbell(0.045,0.06,0.06) for s in 'LR'}; ZU=Vector((0,0,1))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); g={}; b=R(OPT.get('sc_pl',30))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); a=R(OPT.get('sc_a0',12)+78*e); L=0.57
            hz=Vector((sgn*math.cos(b),-math.sin(b),0)); d=(hz*math.sin(a)-ZU*math.cos(a)).normalized(); w=sh+d*L+Vector((0,-0.04*(1-e),0))
            n=ZU.cross(d); n=n if n.length>1e-3 else Vector((-sgn,0,0)); n.normalize()
            if n.x*sgn>0: n=-n
            pd=Vector((-sgn,0,0)).lerp(n,min(1.0,e*1.5)).normalized()      # thumbs up the whole way: palm square to the arm, facing in and forward
            g[s]=arm(s,sgn,w,(sgn*0.3,0.6,-0.4+0.5*e),pd,sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((1.95,Y0-2.95,1.45),(0.0,Y0,0.98),38))

@ex
def alt_db_press():
    # Standing_Alternating_Dumbbell_Press: standing, both dumbbells at the shoulders, palms forward, elbows out; the left presses up
    # and returns over p 0..0.5 while the right stays, then the right (cyclic, 'cycle2')
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','descending part of&trapezius','serratus anterior'))
    dbs={s:dumbbell(0.05,0.065,0.07) for s in 'LR'}
    def pose(p):
        t=p%1.0; reset(); stand_legs(wx=0.16); spine(-2); rot('neck',R(-3),'X'); g={}
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            q=t-ph; k=(1-math.cos(2*math.pi*q/0.5))/2 if 0<=q<0.5 else 0.0
            sh=PB['upper'+s].head.copy(); lo=Vector((sgn*0.30,sh.y-0.08,sh.z+0.07)); hi=Vector((sgn*0.20,sh.y-0.03,sh.z+0.57))
            g[s]=arm(s,sgn,lo.lerp(hi,k),(sgn*1.0,0.15,-0.6),(0,-1,0.1))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.35,Y0-2.55,1.55),(0.0,Y0+0.05,1.10),40))

@ex
def bb_side_bend():
    # Barbell_Side_Bend: bar on the upper back, feet shoulder width; bend sideways at the waist to the right, back up, then to the left
    # (cyclic, 'cycle2'); hips and legs still
    OPT.setdefault("devmax",50)
    activate(('external oblique','internal oblique'),('quadratus lumborum','rectus abdominis','longissimus','iliocostalis'))
    bb=barbell(0.20,1.05,1)
    def pose(p):
        a=R(OPT.get('bsb_a',20))*math.sin(2*math.pi*p)
        reset(); stand_legs(wx=0.16); fwd=Vector((0,1,0))
        for b,k in (('spine2',0.30),('spine3',0.35),('chest',0.35)): rot(b,-a*k,fwd)
        rot('neck',a*0.30,fwd)
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((0.45,Y0-3.10,1.35),(0.0,Y0,1.00),36))

@ex
def seated_bb_twist():
    # Seated_Barbell_Twist: sitting at the end of a flat bench, bar resting across the base of the neck, wide overhand grip; turn the
    # waist to one side and back, then to the other (cyclic, 'cycle2'); feet and head stay still
    OPT.setdefault("devmax",50)
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT)
    activate(('external oblique','internal oblique'),('rectus abdominis','quadratus lumborum','longissimus'))
    bb=barbell(0.16,0.95,1)
    def pose(p):
        tw=R(OPT.get('st_tw',32))*math.sin(2*math.pi*p); _seated(YH,BT)
        for b,k in (('spine2',0.30),('spine3',0.35),('chest',0.35)): rot(b,tw*k,(PB[b].tail-PB[b].head).normalized())
        rot('neck',-tw*0.6,(PB['neck'].tail-PB['neck'].head).normalized())      # head keeps looking forward
        Tc=tf('chest'); c=Tc@Vector((0,0.045,1.395)); ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        return dict(g=_bar_back_arms(Tc,c,ax),c=c,ax=ax)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],st_['ax']),cam=((1.55,Y0-2.75,1.55),(0.0,Y0+0.05,0.95),38))

@ex
def hands_overhead_crunch():
    # Crunch_-_Hands_Overhead: lying, knees bent, arms stretched overhead with the hands stacked; curl the shoulder blades off the
    # floor keeping the arms in line with the torso, lower back down
    YH=Y0; PZ=0.142; floor_mat(YH+0.40,2.30)
    activate(('rectus abdominis',),('external oblique',))
    def pose(p):
        e=smooth(p); supine(PZ,YH)
        for b,k in (('spine2',9),('spine3',11),('chest',9)): rot(b,R(k*e),'X')
        rot('neck',R(4+10*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,hip.y-0.42,0.07),(sgn*0.2,-0.4,1.0),(sgn*0.05,-0.93,-0.36))
        Tc=tf('chest'); Rc=Tc.to_3x3()
        for sgn,s,dy in ((1,'L',-OPT.get('ho_dy',0.035)),(-1,'R',0.0)):      # left hand on top of the right one
            w=Tc@Vector((sgn*OPT.get('ho_x',0.06),OPT.get('ho_y',-0.16)+dy,OPT.get('ho_z',1.95)))
            arm(s,sgn,w,Rc@Vector((sgn*1.0,0.2,0.0)),Rc@Vector((0,-1,0)),grab=False,curl=FLAT,via=Rc@Vector((0,-1,0)),roll=OPT.get('ho_roll',180))      # raising the arm through the front left the humerus turned 180 deg from a natural overhead position (pull-up): the shoulders and armpits crumpled
            flat_hand(s,Rc@Vector((-sgn*0.15,0,1)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.45,YH-1.20,1.25),(0.0,YH+0.30,0.30),42))

@ex
def bb_seated_calf():
    # Barbell_Seated_Calf_Raise: sitting on a bench, balls of the feet on a block in front, a barbell across the thighs a little above
    # the knees held with both hands; rise on the toes as high as possible, lower the heels below the block
    OPT.setdefault('pronfix',1)
    SY=Y0+0.10; BT=0.44; flat_bench(SY+0.45,BT); box('block',(0,Y0-0.47,0.07),(0.50,0.16,0.14),GREY,None,0.01)
    activate(('soleus',),('medial head of gastrocnemius','lateral head of gastrocnemius','fibularis longus'))
    bb=barbell(0.16,0.85,1)
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,SY,BT+0.12)); spine(4); a=R(OPT.get('bsc_a0',-16)+OPT.get('bsc_rng',46)*e); lf=PB['footL'].bone.length
        for sgn,s in ((1,'L'),(-1,'R')):
            ball=Vector((sgn*0.12,Y0-0.47,0.14+OPT.get('bsc_bz',0.06))); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf))
            leg(s,sgn,ank,(sgn*0.1,-1,0.6),(sgn*0.04,-math.cos(a),-math.sin(a))); aim('toe'+s,(0,-1,0.02))
        kn=(PB['shinL'].head+PB['shinR'].head)/2; th=(PB['thighL'].tail-PB['thighL'].head).normalized()
        c=kn-th*OPT.get('bsc_b',0.08)+Vector((0,0,OPT.get('bsc_z',0.10))); g={}      # bar across the thighs ~8 cm above the knees
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*OPT.get('bsc_x',0.27),0,0)),(sgn*0.6,0.6,-0.3),(0,0,-1),sq=0.05,bar=(1,0,0))
        return dict(g=g,c=c)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(bb,st_['c'],Vector((1,0,0))),cam=((0.85,Y0-2.65,0.95),(0.0,Y0-0.20,0.50),36))      # from the front: a side camera put the plate over the calves
