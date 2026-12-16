# ex_b19.py — batch 19 (exec'd by ex_an.py after ex_b18.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md. Comments only at the END of a line (RULES: comment swallow).

def _pin_arm(s,sgn,E_,f,lf,pdir,sq=0.04,bar=None,curl=None,its=4,bend=None,tw=None):
    """upper arm still: the fist target is corrected until the WRIST sits at E_+f*lf (pole at E_, biased away from the bend side so a
    near-straight arm keeps its elbow side)"""
    sh=PB['upper'+s].head.copy(); E_=sh+(Vector(E_)-sh).normalized()*PB['upper'+s].bone.length      # elbow exactly one upper-arm length out: a few mm too far straightened a 24 deg elbow
    W=E_+f*lf; gp=W+f*0.062; g=None; bias=(Vector(bend).normalized()*0.03) if bend is not None else Vector((0,0,0))
    for _ in range(its):
        g=arm(s,sgn,gp,E_-(sh+W)/2-bias,pdir,sq=sq,bar=bar,curl=curl,tw=tw); gp=gp+(W-PB['hand'+s].head)
    if OPT.get('pindbg'): print('PIN',s,'miss %.4f'%(W-PB['hand'+s].head).length,'reach %.3f'%(W-sh).length,'elbow-off %.4f'%(PB['fore1'+s].head-E_).length)
    return g

def _low_stack(ty,toward,x0=0.0,F=-0.005):
    """weight stack at y=ty with a floor pulley on the side facing the athlete (toward=+1: athlete at larger y)"""
    st=Stack(ty,F,1.9,x0=x0); pp=Vector((x0,ty+toward*0.16,0.13)); pulley(tuple(pp)); box('lowarm',(x0,ty+toward*0.08,0.06),(0.06,0.26,0.05),STEEL)
    return st,pp

def _cable_upd(st,pp,c1,getc,k=1.0):
    L0=[None]
    def f(st_,p):
        c=getc(st_); setcyl(c1,c,pp); L=(pp-c).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,(L-L0[0])*k))
    return f

@ex
def reverse_cable_curl():
    # Reverse_Cable_Curl: low pulley in front, straight bar, overhand shoulder-width grip, elbows pinned to the sides; curl to the
    # shoulders with only the forearms moving
    OPT.setdefault('pronfix',1)
    activate(('brachioradialis','brachialis'),('biceps brachii','extensor carpi radialis','extensor digitorum right','extensor digitorum left'))
    st,pp=_low_stack(Y0-1.05,1); bar=cyl('cbar',(-0.26,0,0),(0.26,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); spine(4); stand_legs(); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,-0.03,-lu)); th=R(OPT.get('rc_t0',26)+106*e)
            f=Vector((0,-math.sin(th),-math.cos(th))); g[s]=_pin_arm(s,sgn,E_,f,lf,(0,math.cos(th),-math.sin(th)),bar=(1,0,0),bend=(0,-1,0))
        return dict(g=g)
    cu=_cable_upd(st,pp,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; setcyl(bar,c+Vector((-0.26,0,0)),c+Vector((0.26,0,0))); cu(st_,p)
    return dict(F=-0.005,pose=pose,update=update,cam=((-3.1,Y0-1.65,1.55),(0.0,Y0-0.35,0.95),45))

@ex
def cable_preacher_curl():
    # Cable_Preacher_Curl: preacher bench ~60 cm in front of a low pulley, straight bar, palms up; curl from straight arms on the pad
    # to the shoulders, lower back
    OPT.setdefault('pronfix',1)
    PZ=0.60; YH=Y0
    activate(('biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    box('seat',(0,YH+0.06,PZ-0.16),(0.36,0.32,0.08),PAD); box('spost',(0,YH+0.06,(PZ-0.20)/2),(0.07,0.07,PZ-0.20),STEEL); box('base',(0,YH+0.06,0.03),(0.50,0.40,0.06),STEEL)
    st,pp=_low_stack(YH-1.25,1); bar=cyl('cbar',(-0.26,0,0),(0.26,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1)); built={}
    U=Vector((0,-0.72,-0.69)).normalized(); V=Vector((0,-0.69,0.72)).normalized()
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2),'X'); move('pelvis',(0,YH,PZ)); spine(14); rot('neck',R(-10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,YH-0.36,0.068),(0,0,1))
        th=R(OPT.get('cp_t0',14)+OPT.get('cp_rng',112)*e); g={}; els={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=(U+Vector((sgn*0.10,0,0))).normalized(); E_=sh+u*lu
            f=U*math.cos(th)+V*math.sin(th); pd=V*math.cos(th)-U*math.sin(th)
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.0,bar=(1,0,0),curl=CURL_RING,bend=V); els[s]=E_
        if 'pad' not in built:
            m=(els['L']+els['R'])/2; nd=Vector((0,0.69,-0.72)).normalized(); c=m-U*0.08+nd*0.085
            box('ppad',tuple(c),(0.52,0.07,0.36),PAD,(R(-46),0,0))
            for sx in (1,-1): box('ppost',(sx*0.30,c.y,(c.z-0.04)/2),(0.05,0.05,c.z-0.04),STEEL); box('pfoot',(sx*0.30,c.y,0.025),(0.08,0.40,0.05),STEEL); box('pstub',(sx*0.285,c.y,c.z-0.03),(0.05,0.05,0.05),STEEL)
            built['pad']=c
        return dict(g=g)
    cu=_cable_upd(st,pp,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; setcyl(bar,c+Vector((-0.26,0,0)),c+Vector((0.26,0,0))); cu(st_,p)
    return dict(F=-0.005,pose=pose,update=update,cam=((2.65,YH-1.75,1.45),(0.0,YH-0.45,0.80),42))

@ex
def cable_shrugs():
    # Cable_Shrugs: standing close to a low pulley, straight bar held in front of the thighs on straight arms, overhand grip a little
    # wider than the shoulders; shrug the shoulders straight up and lower them
    OPT.setdefault('pronfix',1)
    activate(('descending part of trapezius',),('levator scapulae','transverse part of&trapezius'))
    st,pp=_low_stack(Y0-0.72,1); bar=cyl('cbar',(-0.30,0,0),(0.30,0,0),RB,KNURL); c1=cable((0,0,0),(0,0,1))
    def pose(p):
        e=smooth(p); reset(); stand_legs(); rot('neck',R(-3),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*24*e),'Y'); sh=PB['upper'+s].head.copy()
            g[s]=arm(s,sgn,sh+Vector((sgn*0.06,-OPT.get('cs_f',0.13),-0.575)),(sgn*0.4,1,0),(0,1,0),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    cu=_cable_upd(st,pp,c1,lambda st_:(st_['g']['L']+st_['g']['R'])/2)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; setcyl(bar,c+Vector((-0.30,0,0)),c+Vector((0.30,0,0))); cu(st_,p)
    return dict(F=-0.005,pose=pose,update=update,cam=((-2.85,Y0-1.75,1.45),(0.0,Y0-0.25,0.95),42))

@ex
def standing_cable_chest_press():
    # Standing_Cable_Chest_Press: two pulleys at chest height behind, staggered stance; handles at the chest with the upper arms out
    # and the elbows ~90 deg, press forward until the arms are straight and the hands meet in front, return
    activate(('pectoralis major',),('clavicular part of&deltoid','triceps brachii','serratus anterior'))
    TX=1.05; ty=Y0+0.55
    stw={sx:Stack(ty,0.0,2.0,x0=sx*TX) for sx in (1,-1)}
    PT={sx:Vector((sx*(TX-0.14),ty-0.12,1.30)) for sx in (1,-1)}
    for sx in (1,-1): pulley(tuple(PT[sx])); beam('pbr',(sx*(TX-0.14),ty-0.02,PT[sx].z+0.075),PT[sx]+Vector((0,0,0.075)),0.03,STEEL)
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}; L0={}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.0,ZH-0.04)); spine(OPT.get('sp_lean',8)); rot('neck',R(-4),'X')
        leg('L',1,(0.13,Y0-0.26,0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36)); leg('R',-1,(-0.13,Y0+0.26,0.068),(0,-1,0.15),(-0.06,-0.93,-0.36))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lo=sh+Vector((sgn*0.14,-0.20,-0.04)); hi=sh+Vector((-sgn*0.08,-0.54,-0.04))
            g[s]=arm(s,sgn,lo.lerp(hi,e),(sgn*0.9,0.5,-0.2),Vector((-sgn*0.3,0,-1)).lerp(Vector((-sgn,0,-0.2)),e),sq=0.04)
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); setcyl(cb[s],gp,PT[sgn]); L=(PT[sgn]-gp).length
            if s not in L0: L0[s]=L
            stw[sgn].set(max(0.0,L-L0[s]))
    return dict(F=0.0,pose=pose,update=update,cam=((2.25,Y0-2.85,1.55),(0.0,Y0+0.05,1.10),38))

@ex
def decline_ez_tri_ext():
    # Decline_EZ_Bar_Triceps_Extension: legs hooked on a decline bench, EZ bar over the chest on locked arms with a close grip, elbows
    # in; upper arms still and vertical, lower the bar in a half circle until it nearly touches the forehead, extend back up
    OPT.setdefault('pronfix',1)
    YH=Y0+0.05; PZ=OPT.get('dc_pz',0.72); a=R(OPT.get('dc_ang',18)); body,rollers=_decline_scene(YH,PZ,a)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii'),('anconeus',))
    bb=barbell(0.12,0.62,1); ez=_ez_parts(bb); EZD=R(OPT.get('ezd',-28))
    def pose(p):
        e=smooth(p); kc,ac=body(); g={}; lu,lf=_arm_len()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); u=Vector((-sgn*0.10,OPT.get('de_uy',0.12),1)).normalized(); E_=sh+u*lu
            ph=math.atan2(u.y,u.z)+R(OPT.get('de_t0',18)+OPT.get('de_rng',96)*e)
            f=Vector((-sgn*OPT.get('de_in',0.10),math.sin(ph),math.cos(ph))).normalized()      # forearms angled in a little to the close grip
            bx=Matrix.Rotation(sgn*EZD,3,f)@Vector((1,0,0))
            g[s]=_pin_arm(s,sgn,E_,f,lf,-f.cross(bx),sq=0.0,bar=bx,curl=CURL_RING,bend=(0,1,0))
        return dict(g=g,kc=kc,ac=ac)
    eu=_ez_update(bb,ez)
    def update(st_,p): eu(st_,p); rollers(st_['kc'],st_['ac'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.65,YH+0.05,1.40),(0.0,YH+0.30,0.80),44))

@ex
def flutter_kicks():
    # Flutter_Kicks: lying face down on a flat bench with the hips at its end, hands holding the front of the bench, legs straight and
    # level with the hips; scissor the straight legs up and down, one up while the other goes down (cyclic, 'cycle2')
    BT=0.44; YH=Y0+0.30; flat_bench(YH-0.58,BT)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus'),('gluteus medius','longissimus','iliocostalis','multifidus'),through=ERECT)
    def pose(p):
        sw=R(OPT.get('fk_a',14))*math.sin(2*math.pi*p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH,BT+OPT.get('fk_pz',0.115))); rot('neck',R(-14),'X')
        for sgn,s,k in ((1,'L',1),(-1,'R',-1)):
            a=R(OPT.get('fk_base',2))+k*sw; d=Vector((sgn*0.03,math.cos(a),math.sin(a)))
            aim('thigh'+s,d); aim('shin'+s,d); aim('foot'+s,(0,0.75,-0.66)); aim('toe'+s,(0,0.9,-0.4))
        for sgn,s in ((1,'L'),(-1,'R')):      # hands on the front corners of the pad, fingers curled over its edge
            arm(s,sgn,Vector((sgn*OPT.get('fk_hx',0.13),YH-OPT.get('fk_hy',1.12),BT+0.03)),(sgn*1.0,0.2,-0.3),(0,0,-1),grab=False)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((2.55,Y0-1.05,1.25),(0.0,Y0+0.05,0.50),42))

@ex
def oblique_floor_crunch():
    # Oblique_Crunches_-_On_The_Floor: lying on the right side, legs stacked with the knees a little bent, left hand behind the head, the
    # bottom arm stretched forward along the floor; lift the upper body sideways (left elbow toward the ceiling), hold, lower back down
    YH=Y0; floor_mat(YH+0.20)
    activate(('external oblique&left','internal oblique&left'),('quadratus lumborum&left','rectus abdominis&left'))      # only the top (left) side works
    st0={}
    def body(e):
        reset(); rot('pelvis',R(-90),'X'); rot('pelvis',R(-90),'Y'); move('pelvis',(0,YH,OPT.get('of_pz',0.21)))
        sb=R(OPT.get('of_b0',14)+OPT.get('of_a',24)*e)      # (pelvis 0.21, start 14: the bottom shoulder was 2.9 cm in the floor) the chest rests a little higher than the hips on the bottom shoulder, then lifts sideways
        for b,k in (('spine2',0.30),('spine3',0.35),('chest',0.35)): rot(b,sb*k,'X')
        rot('neck',sb*0.3+R(OPT.get('of_nk',14))*(1-e),'X')
        for sgn,s,dz in ((1,'L',0.11),(-1,'R',0.0)):
            hip=PB['thigh'+s].head.copy(); leg(s,sgn,(hip.x-0.10,hip.y-0.72,OPT.get('of_az',0.08)+dz),(-1,0,0.1),(-0.35,-0.85,0.0))
    def pose(p):
        e=smooth(p)
        if 'w' not in st0:
            body(0.0); sR=PB['upperR'].head.copy(); st0['w']=Vector((sR.x-OPT.get('of_rx',0.50),sR.y+OPT.get('of_ry',0.04),OPT.get('of_rz',0.045)))      # bottom hand flat on the floor in front of the chest, fixed
        body(e); Th=tf('head')
        w=Th@Vector((0.055,0.085,1.55)); arm('L',1,w,(Th.to_3x3()@Vector((1.0,-0.35,0.1))),Th.to_3x3()@Vector((-0.3,-1.0,0.0)),grab=False)
        for b_ in ('upper','fore1','fore2','fore3','hand'): PB[b_+'R'].matrix_basis=Matrix.Identity(4)
        upd(); arm('R',-1,st0['w'],(0.0,0.3,1.0),(0,0,-1),grab=False,curl=FLAT); flat_hand('R',(-1,0.05,-0.02))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((-2.45,Y0-1.35,1.15),(0.0,Y0+0.15,0.30),40))

@ex
def db_one_leg_calf():
    # Dumbbell_Seated_One-Leg_Calf_Raise: sitting on a bench, the ball of the left foot on a block in front, a dumbbell on the left thigh
    # just above the knee held by the left hand; rise on the toes as high as possible and lower the heel below the block
    OPT.setdefault('pronfix',1)
    SY=Y0+0.10; BT=0.44; flat_bench(SY+0.45,BT); box('block',(0.12,Y0-0.47,0.07),(0.22,0.16,0.14),GREY,None,0.01)
    activate(('soleus',),('medial head of gastrocnemius','lateral head of gastrocnemius','fibularis longus'))
    db=dumbbell(0.05,0.06,0.07)
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,SY,BT+0.12)); spine(10); rot('neck',R(-8),'X'); a=R(-16+46*e); lf=PB['footL'].bone.length
        ball=Vector((0.12,Y0-0.47,0.14+0.06)); ank=ball+Vector((0,math.cos(a)*lf,math.sin(a)*lf))
        leg('L',1,ank,(0.1,-1,0.6),(0.04,-math.cos(a),-math.sin(a))); aim('toeL',(0,-1,0.02))
        leg('R',-1,(-0.16,Y0-0.38,0.068),(-0.1,-1,0.6),(-0.08,-0.93,-0.36))
        kn=PB['shinL'].head.copy(); th=(PB['thighL'].tail-PB['thighL'].head).normalized()
        c=kn-th*0.08+Vector((0,0,OPT.get('oc_z',0.145))); g={'L':arm('L',1,c,(0.6,0.6,-0.3),(0,0,-1),sq=0.05)}
        shR=PB['upperR'].head.copy(); arm('R',-1,shR+Vector((-0.06,0.03,-0.55)),(-1.0,0.2,0.0),(1,0,0),grab=False)      # free arm hangs relaxed beside the bench
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:place(db,st_['g']['L'],KA['L']),cam=((1.95,Y0-2.25,0.95),(0.0,Y0-0.25,0.50),36))

@ex
def seated_inner_curl():
    # Seated_Dumbbell_Inner_Biceps_Curl: sitting on the end of a bench, dumbbells at arm's length, palms in; curl out and up with the
    # forearms in line with the outer deltoids, turning the palms up, upper arms still
    activate(('short head of biceps brachii','long head of biceps brachii','brachialis'),('brachioradialis','flexor carpi','pronator teres'))
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT); dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def pose(p):
        e=smooth(p); _seated(YH,BT); g={}; lu,lf=_arm_len(); ZU=Vector((0,0,1))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.05,-0.02,-lu)); th=R(OPT.get('ic_t0',24)+OPT.get('ic_rng',114)*e)
            d=Vector((sgn*OPT.get('ic_out',0.55),-1.0,0)).normalized()      # curl plane turned out toward the outer deltoid
            f=(d*math.sin(th)-ZU*math.cos(th)+Vector((sgn*OPT.get('ic_bo',0.35)*(1-e),0,0))).normalized()      # forearm angled out at the bottom: the bells clear the thighs
            pd=Vector((-sgn,0,0)).lerp((d*math.cos(th)+ZU*math.sin(th)).normalized(),e).normalized()      # palms in at the bottom, turning up/out evenly over the lift
            g[s]=_pin_arm(s,sgn,E_,f,lf,pd,sq=0.05,bend=d,tw=R(OPT.get('ic_tw0',96)-OPT.get('ic_twr',118)*e))      # forearm supinates evenly from palms-in to palms-up (a palm-direction lerp turned 63 deg in a quarter of the lift)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((-2.35,Y0-2.45,1.40),(0.0,Y0+0.05,0.82),40))
