# batch 54: stretches - hug knees to chest, one knee to chest, ankle on the knee, triceps, shoulder, side neck, calf (hands against a wall), middle back
# twist, overhead reach, lower back curl. Red = the stretched muscle (for the lower back curl: the working one)

def _thigh_hands(leg_,t,back,xs=((1,'L'),(-1,'R')),off=0.130,side=0.055,hdz=0.25,pl=None):
    """both hands behind the thigh (under the knee), t = place along the thigh, back = direction from the thigh to its rear side"""
    hp=PB['thigh'+leg_].head.copy(); kn=PB['shin'+leg_].head.copy(); u=(kn-hp).normalized(); b=(back-u*back.dot(u)).normalized(); c=hp.lerp(kn,t)
    for sgn,s in xs:
        n=(-b*0.75+Vector((-sgn*0.65,0,0))).normalized(); w=c+b*off*0.62+Vector((sgn*(side+0.045),0,0))-b*0.0; hd=(b*0.55+Vector((-sgn*0.75,0,0))+u*hdz).normalized(); hd=(hd-hd.dot(n)*n).normalized(); w=c-n*off-hd*0.045
        arm(s,sgn,w,(pl or {}).get(s,(sgn*1.0,0.35,-0.45)),tuple(n),curl=(0.12,0.16,0.10),grab=False,bar=tuple(hd.cross(n))); _orient(s,hd,n)

@ex
def hug_knees_to_chest():
    # Hug_Knees_To_Chest: on the back, arms under the knees (not over them); slowly pull both knees toward the shoulders, the tailbone lifting a little
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH+0.12,1.85)
    activate(('longissimus','iliocostalis','multifidus','gluteus maximus'),('gluteus medius','quadratus lumborum'),through=ERECT)
    def pose(p):
        e=smooth(p); supine(0.135+0.02*e,YH); rot('pelvis',R(-OPT.get('hk_p',12)*e),'X'); rot('spine1',R(OPT.get('hk_p',12)*0.6*e),'X'); rot('spine2',R(OPT.get('hk_p',12)*0.4*e),'X'); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25))
        a=R(OPT.get('hk_a0',34)+OPT.get('hk_a1',28)*e); k=R(OPT.get('hk_k0',104)+OPT.get('hk_k1',8)*e)
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*(0.05+0.10*e),math.sin(a),math.cos(a))); b=a-k; aim('shin'+s,(-sgn*0.06*e,math.sin(b),math.cos(b))); f=b+R(75); aim('foot'+s,(0,math.sin(f),math.cos(f)))
        bk=Vector((0,-math.cos(a),math.sin(a)))
        for sgn,s in ((1,'L'),(-1,'R')): _thigh_hands(s,OPT.get('hk_t',0.60),bk+Vector((sgn*0.5,0,0)),((sgn,s),))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('hk_cam',((1.9,Y0-1.9,1.2),(0.0,Y0+0.14,0.36),46))))

@ex
def one_knee_to_chest():
    # One_Knee_To_Chest: on the back, right leg straight on the floor, both hands under the left knee joint; gently pull the knee toward the chest
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15)
    activate(('gluteus maximus&left',),('long head of biceps femoris left','semitendinosus left','semimembranosus left','longissimus','iliopsoas','rectus femoris&right'),through=ERECT)
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); hR=PB['thighR'].head.copy(); leg('R',-1,(hR.x-0.02,hR.y-0.82,0.075),(0,0,1),(-0.08,-0.42,0.90))
        a=R(OPT.get('ok_a0',34)+OPT.get('ok_a1',26)*e); k=R(OPT.get('ok_k0',104)+OPT.get('ok_k1',8)*e); aim('thighL',(0.05,math.sin(a),math.cos(a))); b=a-k; aim('shinL',(0,math.sin(b),math.cos(b))); f=b+R(75); aim('footL',(0,math.sin(f),math.cos(f)))
        _thigh_hands('L',OPT.get('ok_t',0.60),Vector((0,-math.cos(a),math.sin(a)))); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ok_cam',((2.1,Y0-2.1,1.3),(0.0,Y0-0.02,0.30),41))))

@ex
def ankle_on_the_knee():
    # Ankle_On_The_Knee: on the back, the left ankle resting on the right thigh by the knee, both hands behind the right thigh; pull both legs toward the chest
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH+0.12,1.85)
    activate(('gluteus maximus&left','piriformis left','gluteus medius left'),('gluteus maximus&right','obturator'))
    def pose(p):
        e=smooth(p); supine(0.135+0.01*e,YH); rot('pelvis',R(-6*e),'X'); rot('spine1',R(6*e),'X'); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25))
        a=R(OPT.get('ak_a0',43)+OPT.get('ak_a1',15)*e); k=R(OPT.get('ak_k0',108)+4*e); aim('thighR',(-0.03,math.sin(a),math.cos(a))); b=a-k; aim('shinR',(0,math.sin(b),math.cos(b))); f=b+R(75); aim('footR',(0,math.sin(f),math.cos(f)))
        hp=PB['thighR'].head.copy(); kn=PB['shinR'].head.copy(); u=(kn-hp).normalized(); fr=Vector((0,math.cos(a),-math.sin(a)))      # fr: the front of the right thigh
        an=hp.lerp(kn,OPT.get('ak_t',0.84))+fr*OPT.get('ak_f',0.088)*-1.0*(-1.0)+Vector((OPT.get('ak_x',-0.062),0,0)); leg('L',1,tuple(an),tuple(Vector((1.0,0,0))-u*OPT.get('ak_u',0.25)+fr*OPT.get('ak_v',0.10)),(-0.3,0.2,0.9)); sd=(PB['shinL'].tail-PB['shinL'].head).normalized(); fd=(u-sd*u.dot(sd)).normalized(); aim('footL',(fd*0.93+sd*0.36)); _foot_level('L',tuple(-sd)); aim('toeL',(fd*0.98+sd*0.18)); print('AKN',tuple(round(v,3) for v in PB['shinL'].head),'ank',tuple(round(v,3) for v in PB['footL'].head),'rk',tuple(round(v,3) for v in kn)) if OPT.get('akdbg') else None
        _thigh_hands('R',OPT.get('ak_h',0.52),-fr,((1,'L'),(-1,'R')),off=0.134,pl={'L':tuple(OPT.get('ak_pl',(-0.6,0.0,0.4)))}); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ak_cam',((-1.75,Y0+1.20,1.62),(0.0,Y0+0.22,0.32),42))))

@ex
def triceps_stretch():
    # Triceps_Stretch: standing, left elbow pointing up with the hand between the shoulder blades; the right hand holds the left elbow behind the head and gently pulls it
    # to the right; both arms move together, the grip does not slide
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii left','lateral head of triceps brachii left','medial head of triceps brachii left'),('latissimus dorsi left','teres major left'))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.01,ZH-0.03)); stand_legs(wx=0.13); rot('neck',R(OPT.get('ts_n',16)),'X'); b=R(OPT.get('ts_b',5))*e; rot('spine3',-b,'Y'); _clav('L',1,0,OPT.get('ts_el',32)); _clav('R',-1,0,OPT.get('ts_er',24)); upd(); T3=tf('chest').to_3x3(); lu,lf=_arm_len()
        sL=PB['upperL'].head.copy(); q=R(OPT.get('ts_q0',9)-OPT.get('ts_q1',25)*e); u=(T3@Vector((math.sin(q),OPT.get('ts_uy',0.30),math.cos(q)))).normalized(); E_=sL+u*lu; dn=(T3@Vector((-0.42+0.10*e,OPT.get('ts_dy',0.17),-1.0))).normalized(); w=E_+dn*lf
        arm('L',1,w,tuple(E_-(sL+w)/2),tuple(T3@Vector((0,-1,0))),curl=FLAT,grab=False,via=(0.6,-1,0.1),hinge=1); _orient('L',(dn+T3@Vector((-0.1,0.05,-0.2))).normalized(),T3@Vector((0,-1,-0.1)))
        E_=PB['fore1L'].head.copy(); out=(T3@Vector((0.62,0.60,0.50))).normalized(); hd=T3@Vector((0.80,-0.10,-0.60)); hd=(hd-out*hd.dot(out)).normalized(); c=E_+out*OPT.get('ts_g',0.050)      # palm on the outer back side of the elbow, fingers over it
        W=c-hd*0.070; arm('R',-1,W,tuple(T3@Vector((-1.0,OPT.get('ts_py',0.30),OPT.get('ts_pz',0.25)))),tuple(-out),curl=(0.35,0.50,0.30),grab=False,bar=tuple(hd.cross(out)),via=(-0.8,-0.6,0.1),hinge=1); _orient('R',hd,-out)
        if OPT.get('tsdbg'): print('TS %.2f'%p,'E',tuple(round(v,3) for v in E_),'reach R %.3f'%(W-PB['upperR'].head).length,'miss %.3f'%(W-PB['handR'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ts_cam',((1.45,Y0-2.10,1.65),(0.03,Y0,1.40),50))))

@ex
def shoulder_stretch():
    # Shoulder_Stretch: standing, the straight left arm across the body at shoulder height; the right hand holds it above the elbow and draws it to the chest
    OPT.setdefault('pronfix',1)
    activate(('scapular spinal part of deltoid left','acromial part of&deltoid left'),('infraspinatus left','teres minor left','rhomboid major left','transverse part of trapezius left'))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.01,ZH-0.03)); stand_legs(wx=0.13); _clav('L',1,-OPT.get('ss_pr',14)*e-4,0); sh=PB['upperL'].head.copy(); q=R(OPT.get('ss_q0',34)+OPT.get('ss_q1',32)*e); f=Vector((-math.sin(q),-math.cos(q),OPT.get('ss_z',-0.06))).normalized(); no=Vector((-math.cos(q),math.sin(q),0))*-1.0      # along the arm; no: horizontal, away from the chest
        no=Vector((math.cos(q),-math.sin(q),0)); no=no if no.y<0 else -no
        arm('L',1,sh+f*0.503,(0.3,0.2,-1.0),(0,0.35,-1),curl=FLAT,grab=False,via=(0,-1,0)); flat_hand('L',tuple(f)); el=PB['fore1L'].head.copy(); c=sh.lerp(el,OPT.get('ss_t',0.93)); n=(no+Vector((0,0,-0.25))).normalized(); hd=Vector((0.30,0,0.95)); hd=(hd-hd.dot(n)*n).normalized()
        W=c+n*OPT.get('ss_g',0.072)-hd*0.065; arm('R',-1,W,(-0.65,-0.25,-1.0),tuple(-n),curl=(0.18,0.26,0.16),grab=False,bar=tuple(hd.cross(n))); _orient('R',hd,-n)
        if OPT.get('ssdbg'): print('SS %.2f'%p,'reach R %.3f'%(W-PB['upperR'].head).length,'miss %.3f'%(W-PB['handR'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ss_cam',((1.45,Y0-2.30,1.60),(0.0,Y0-0.05,1.22),42))))

@ex
def side_neck_stretch():
    # Side_Neck_Stretch: standing with relaxed shoulders, tilt the head toward the right shoulder, the right hand over the head helping with a gentle pull
    OPT.setdefault('pronfix',1)
    activate(('sternocleidomastoid left','scalenus anterior left','scalenus medius left','scalenus posterior left','descending part of&trapezius left','levator scapulae left'),('splenius capitis left','splenius cervicis left'))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.01,ZH-0.03)); stand_legs(wx=0.13); t=R(OPT.get('sn_a0',4)+OPT.get('sn_a1',26)*e); rot('neck',-t*0.6,'Y'); rot('head',-t*0.4,'Y'); _clav('L',1,0,-5*e)
        Th=tf('head'); R3=Th.to_3x3(); M=(_rest('head')+_rest('head','tail'))/2; n=(R3@Vector((0.75,0,1.0))).normalized(); c=Th@(M+Vector((OPT.get('sn_x',0.050),-0.005,OPT.get('sn_z',0.088)))); hd=(R3@Vector((0.85,-0.10,-0.45))); hd=(hd-hd.dot(n)*n).normalized()
        W=c+n*OPT.get('sn_g',0.043)-hd*0.075; _clav('R',-1,0,OPT.get('sn_er',18)); arm('R',-1,W,(-1.0,-0.15,OPT.get('sn_pz',-0.10)),tuple(-n),curl=(0.12,0.16,0.10),grab=False,bar=tuple(hd.cross(n)),via=(-1,-0.2,0.1),hinge=1); _orient('R',hd,-n)
        _free_hang('L',1)
        if OPT.get('sndbg'): print('SN %.2f'%p,'reach R %.3f'%(W-PB['upperR'].head).length,'miss %.3f'%(W-PB['handR'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sn_cam',((1.15,Y0-2.25,1.70),(0.0,Y0,1.30),45))))

@ex
def calf_stretch_hands_against_wall():
    # Calf_Stretch_Hands_Against_Wall: facing a wall, right foot in front, left leg straight behind with the heel on the floor; hands on the wall, lean forward keeping heel,
    # hip and head in one line
    OPT.setdefault('pronfix',1); YW=Y0-0.590; box('wall',(0,YW-0.05,1.05),(1.5,0.10,2.10),mat('wallm',(0.62,0.62,0.60),0.8)); C_={}
    activate(('gastrocnemius&left','medial head of gastrocnemius left','lateral head of gastrocnemius left','soleus left'),('long head of biceps femoris left','semitendinosus left'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('cw_l0',13)+OPT.get('cw_l1',9)*e),'X'); move('pelvis',(0,Y0,0.8)); rot('neck',R(-6-6*e),'X'); upd(); LA=Vector((0.10,Y0+OPT.get('cw_by',0.40),0.068)); hp=PB['thighL'].head.copy(); L=(PB['thighL'].bone.length+PB['shinL'].bone.length)*0.996
        hy=Y0+OPT.get('cw_h0',0.035)-OPT.get('cw_h1',0.105)*e; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,hy-hp.y,LA.z+math.sqrt(L*L-(hy-LA.y)**2-(hp.x-LA.x)**2)-hp.z))); upd()
        leg('L',1,tuple(LA),(0.05,-1,0.1),(0.04,-0.93,-0.36)); leg('R',-1,(-0.11,Y0-OPT.get('cw_fy',0.16),0.068),(-0.1,-1,0.1),(-0.05,-0.93,-0.36)); sm=_shmid()
        if 'Z' not in C_: C_['Z']=sm.z-0.03
        for sgn,s in ((1,'L'),(-1,'R')): _flat_palm(s,sgn,Vector((sgn*0.20,YW+0.05,C_['Z']-0.05)),Vector((sgn*0.08,0,1)).normalized(),Vector((0,-1,0)),lambda q:q.y-YW-0.022,(sgn*0.6,0.2,-1.0),(0,-1,-0.6),bar=(1,0,0))
        if OPT.get('cwdbg'): print('CW %.2f'%p,'reach %.3f'%(PB['handL'].head-PB['upperL'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cw_cam',((2.85,Y0+0.75,1.35),(0.0,Y0-0.08,0.88),35))))

@ex
def middle_back_stretch():
    # Middle_Back_Stretch: feet shoulder width, hands on the hips; twist at the waist to one side until the middle back stretches, the hips staying forward
    OPT.setdefault('pronfix',1)
    activate(('rhomboid','transverse part of&trapezius','ascending part of&trapezius'),('latissimus dorsi','external oblique','internal oblique','longissimus','iliocostalis'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.01,ZH-0.035)); stand_legs(wx=0.18,foot_out=0.14); a=R(OPT.get('mb_a',46))*e
        for b,k in (('spine1',0.2),('spine2',0.27),('spine3',0.27),('chest',0.26)): rot(b,a*k,(PB[b].tail-PB[b].head).normalized())
        rot('neck',a*0.35,(PB['neck'].tail-PB['neck'].head).normalized()); Rc=tf('chest').to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); wr=hip+Vector((sgn*0.125,OPT.get('mb_wy',0.01),0.135)); arm(s,sgn,wr,tuple(Rc@Vector((sgn*1.0,0.45,0.0))),(-sgn,0,0),curl=FLAT,grab=False); flat_hand(s,(-sgn*0.10,-1,-0.35))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('mb_cam',((1.6,Y0+2.75,1.55),(0.0,Y0+0.02,0.90),37))))

@ex
def overhead_stretch():
    # Overhead_Stretch: standing tall, fingers laced with the palms turned to the ceiling; extend the arms up from above the head until they are straight, shoulders down,
    # tailbone tucked, the whole torso long
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1)
    activate(('rectus abdominis','external oblique'),('pectoralis major','latissimus dorsi','long head of triceps brachii','flexor carpi','flexor digitorum superficialis'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-2*e),'X'); move('pelvis',(0,Y0+0.01,ZH-0.02)); stand_legs(wx=0.12); rot('spine2',R(-2*e),'X'); _clav('L',1,0,14+8*e); _clav('R',-1,0,14+8*e); sm=_shmid(); H=sm+Vector((0,OPT.get('oh_y',0.02),OPT.get('oh_z0',0.37)+(OPT.get('oh_z1',0.495)-OPT.get('oh_z0',0.37))*e))
        for sgn,s in ((1,'L'),(-1,'R')):      # palms up, fingers of the two hands crossing over the middle
            hd=Vector((-sgn*0.93,-0.10,0.10)).normalized(); n=Vector((0,0,1)); W=H+Vector((sgn*OPT.get('oh_x',0.088),sgn*0.009,0)); arm(s,sgn,W,(sgn*1.0,-0.10+0.1*e,0.1),(0,0,1),curl=(0.12,0.30,0.30),grab=False,bar=(0,1,0),via=(sgn*0.35,-1,0.1)); _orient(s,hd,n)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('oh_cam',((1.25,Y0-3.25,1.35),(0.0,Y0,1.10),33))))

@ex
def lower_back_curl():
    # Lower_Back_Curl: face down, arms out to the sides; extend the spine with the lower back muscles lifting the chest off the floor, the arms not pushing, head up
    OPT.setdefault('pronfix',1); YH=Y0+0.10; floor_mat(YH+0.25,2.05)
    activate(('longissimus','iliocostalis','multifidus'),('gluteus maximus','transverse part of&trapezius','rhomboid'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,YH+0.55,0.143)); upd(); l=OPT.get('lb_l',30)*e
        for b,k in (('spine1',0.26),('spine2',0.28),('spine3',0.26),('chest',0.20)): rot(b,R(-l*k),'X')
        rot('neck',R(4-14*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): hip=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.10,hip.y+0.80,0.075),(0,0,-1),(0,0.97,-0.20)); aim('toe'+s,(0,1,-0.05))
        R3=tf('chest').to_3x3()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=sh+Vector((sgn*0.47,-0.06,0)); w.z=max(0.045,0.045+(sh.z-0.17)*0.95); arm(s,sgn,tuple(w),(sgn*0.1,1.0,0.35),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*1.0,-0.25,0.0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lb_cam',((2.05,Y0-1.75,1.25),(0.0,Y0+0.22,0.20),41))))
