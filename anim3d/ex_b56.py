# batch 57: elbow circles, knee circles, windmills, chin to chest, knee across the body, seated calf stretch, triceps side stretch, groin and back
# stretch, one arm against a wall, standing biceps stretch

def _clasp_head(pole):
    """both palms on the back of the head, fingers of the two hands overlapping; pole[s] = elbow side in the head frame"""
    Th=tf('head'); R3=Th.to_3x3(); M=(_rest('head')+_rest('head','tail'))/2; out=(R3@Vector((0,1,0.05))).normalized()
    for sgn,s in ((1,'L'),(-1,'R')):
        hd=(R3@Vector((-sgn*0.88,0.0,0.40))); hd=(hd-hd.dot(out)*out).normalized(); c=Th@(M+Vector((sgn*OPT.get('ch_x',0.040),OPT.get('ch_y',0.128)+(0.012 if s=='R' else 0.0),OPT.get('ch_z',-0.005)))); W=c+out*0.026-hd*0.065
        arm(s,sgn,W,tuple(R3@Vector((sgn*pole[0],pole[1],pole[2]))),tuple(-out),curl=(0.14,0.20,0.12),grab=False,bar=tuple(hd.cross(out)),via=(sgn*0.4,-1,0.2),hinge=OPT.get('ch_hi',1)); _orient(s,hd,-out)
        if OPT.get('chdbg'): print('CHD',s,'miss %.3f'%(W-PB['hand'+s].head).length)

@ex
def elbow_circles():
    # Elbow_Circles: standing, fingertips on the shoulders, elbows out at shoulder level; draw slow circles with the elbows (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','clavicular part of&deltoid','scapular spinal part of deltoid'),('descending part of&trapezius','transverse part of&trapezius','rhomboid','serratus anterior'))
    def pose(p):
        _tall(wx=0.14); t=2*math.pi*p; r=OPT.get('ec_r',0.42)
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,-9*math.cos(t),6+7*math.sin(t)); sh=PB['upper'+s].head.copy(); d=Vector((sgn,-r*math.cos(t)-0.10,r*math.sin(t))).normalized()
            w=sh+Vector((sgn*OPT.get('ec_x',0.075),OPT.get('ec_y',-0.082),OPT.get('ec_z',0.128))); hd=Vector((-sgn*0.80,0.30,-0.50)).normalized(); n=Vector((-sgn*0.40,0.20,-0.88)).normalized()
            arm(s,sgn,w,tuple(d),tuple(n),curl=FLAT,grab=False,via=(sgn*0.5,-1,0),tw=R(OPT['ec_tw']) if 'ec_tw' in OPT else None); _orient(s,hd,n)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ec_cam',((1.55,Y0-2.35,1.65),(0.0,Y0-0.03,1.22),42))))

@ex
def knee_circles():
    # Knee_Circles: legs together, knees soft, hands on the waist; move both knees round in a circle, the feet flat (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('gastrocnemius','medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('rectus femoris','vastus','long head of biceps femoris','semitendinosus','tibialis anterior'))
    def pose(p):
        t=2*math.pi*p; reset(); sx,cy=math.sin(t),math.cos(t); rot('pelvis',R(7+4*cy),'X'); move('pelvis',(OPT.get('kc_x',0.035)*sx,Y0+0.045+0.03*cy,ZH-OPT.get('kc_z',0.085)-0.045*cy)); rot('spine2',R(-4-2*cy),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.068,Y0-0.02,0.074),(OPT.get('kc_p',0.38)*sx+sgn*0.02,-1,0.1),(sgn*0.03,-0.93,-0.36))
        _waist_hand('L',1); _waist_hand('R',-1); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('kc_cam',((1.75,Y0-2.95,1.15),(0.0,Y0,0.82),37))))

def _anchor(C_,base,az):
    """remember where the shoulders and both ankles lie before the hips roll (base = pose without the roll): only the pelvis and the working leg move after that"""
    if 'S' not in C_:
        base(); upd(); C_['S']=_shmid()
        for s in 'LR': C_[s]=Vector((PB['thigh'+s].head.x+(0.05 if s=='L' else -0.05)*0.8,0,az))
def _hold(C_,lift=0.0,sx=1):
    """turn the trunk a little about the shoulder line (hips up by lift) and put the shoulders back on their place"""
    if lift: rot('pelvis',lift/0.52*sx,'X')
    upd(); P=PB['pelvis'].head.copy(); move('pelvis',P+C_['S']-_shmid()); upd()

def _roll_low(sgn,w,deg):
    """lying on the back: the hips roll toward the other side (sgn = the leg that crosses), the shoulders stay on the floor"""
    a=-sgn*R(deg)*w; rot('pelvis',a,'Y')
    for b,k in (('spine1',0.28),('spine2',0.30),('spine3',0.24),('chest',0.18)): rot(b,-a*k,'Y')

@ex
def windmills():
    # Windmills: on the back, arms straight out to the sides; swing one straight leg up and across the body toward the opposite hand, back, then the other leg
    # (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15); C_={}
    activate(('gluteus medius','tensor fasciae latae','gluteus minimus'),('gluteus maximus','long head of biceps femoris','semitendinosus','external oblique','longissimus'))
    def pose(p):
        q=math.sin(2*math.pi*p); w=smooth(abs(q)); sg=1 if q>=0 else -1; _anchor(C_,lambda:supine(0.135,YH),0.095); supine(0.135,YH); _roll_low(sg,w,OPT.get('wm_r',62)); _hold(C_,OPT.get('wm_z',0.055)*w,-1); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25))
        for sgn,s in ((1,'L'),(-1,'R')):
            hp=PB['thigh'+s].head.copy()
            if sgn==sg: a=R(OPT.get('wm_a',98))*w; d=Vector((-sgn*math.sin(a),-math.cos(a),0.0)); dn=(0.10-hp.z)/0.80; d.z=dn+OPT.get('wm_l',1.05)*math.sin(math.pi*w); d.normalize()
            else: d=Vector((C_[s].x-hp.x,-0.80,C_[s].z-hp.z)).normalized()
            up=Vector((0,0,1)) if sgn!=sg else Vector((-sgn*0.0+0.0,0.75*w,1-0.55*w)); fr=(up-d*up.dot(d)).normalized(); aim('thigh'+s,d); aim('shin'+s,d); aim('foot'+s,fr*0.86+d*0.48)
        for sgn,s in ((1,'L'),(-1,'R')): sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.49,sh.y-0.02,0.045),(sgn*0.1,0.9,0.4),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*1.0,-0.05,0.0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('wm_cam',((1.75,YH-2.35,1.75),(0.0,YH+0.02,0.20),37))))

def _sit(YH,lean,c,z=0.135):
    reset(); rot('pelvis',R(lean),'X'); move('pelvis',(0,YH,z))
    for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.9),('chest',0.6)): rot(b,R(c*k),'X')

@ex
def chin_to_chest_stretch():
    # Chin_To_Chest_Stretch: sitting on the floor, fingers laced behind the head, elbows pointing ahead; gently pull the head down to the chest
    OPT.setdefault('pronfix',1); YH=Y0+0.20; floor_mat(YH-0.25,1.5)
    activate(('splenius capitis','semispinalis capitis','splenius cervicis','descending part of&trapezius'),('levator scapulae','rhomboid'))
    def pose(p):
        e=smooth(p); _sit(YH,-3,3+3*e); n=OPT.get('cc_a0',2)+OPT.get('cc_a1',40)*e; rot('neck',R(n*0.6),'X'); rot('head',R(n*0.4),'X')
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.15,h.y-0.47,0.081),(sgn*0.25,-0.3,1.0),(sgn*0.08,-0.93,-0.36))
        _clav('L',1,0,OPT.get('ch_cl',14)); _clav('R',-1,0,OPT.get('ch_cl',14)); _clasp_head((0.75,-1.0,-0.15))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cc_cam',((2.35,YH-1.35,1.05),(0.0,YH-0.10,0.48),39))))

@ex
def knee_across_the_body():
    # Knee_Across_The_Body: on the back, right leg straight; the bent left knee goes across the body toward the floor, held by the right hand, the left arm out to the
    # side and the head turned to the left
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15)
    activate(('gluteus maximus&left','gluteus medius left'),('piriformis left','tensor fasciae latae left','longissimus','iliocostalis','external oblique&left'),through=ERECT)
    def pose(p):
        e=smooth(p); supine(0.135,YH); _roll_low(1,e,OPT.get('ka_r',52)); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0.04*e,0,0.025*e))); upd(); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); rot('neck',R(18)*e,'Y'); rot('head',R(26)*e,'Y')
        hR=PB['thighR'].head.copy(); d=Vector((-0.03,-1,(0.095-hR.z)/0.80)).normalized(); aim('thighR',d); aim('shinR',d); aim('footR',(-0.08,-0.42,0.90))
        d0=Vector((-0.02,OPT.get('ka_y0',0.56),0.83)).normalized(); d1=Vector((-0.93,OPT.get('ka_y1',0.30),OPT.get('ka_z1',-0.14))).normalized(); th=d0.angle(d1); dL=(d0*math.sin((1-e)*th)+d1*math.sin(e*th))/math.sin(th); aim('thighL',dL)
        s0=Vector((0,-0.92,0.10)); s1=Vector((-0.12,-0.98,-0.10)); sd=s0.lerp(s1,e).normalized(); aim('shinL',sd); fr=(dL-sd*dL.dot(sd)).normalized(); aim('footL',fr*0.75+sd*0.66)
        kn=PB['shinL'].head.copy(); sR=PB['upperR'].head.copy(); out=Vector((0,0.35,0.94)).lerp(Vector((0.12,0.25,0.96)),e).normalized(); n=-out; hd=(kn-sR); hd=(hd-hd.dot(n)*n).normalized(); W=kn+out*OPT.get('ka_o',0.085+0.018*e)-hd*0.055
        arm('R',-1,W,(-1.0,0.30,-0.70),tuple(n),curl=(0.18,0.25,0.16),grab=False,bar=tuple(hd.cross(n))); _orient('R',hd,n)
        sL=PB['upperL'].head.copy(); arm('L',1,(sL.x+0.48,sL.y-0.08,0.045),(0.1,0.9,0.4),(0,0,-1),curl=FLAT,grab=False); flat_hand('L',(1.0,-0.15,0.0))
        if OPT.get('kadbg'): print('KA %.2f'%p,'miss %.3f'%(W-PB['handR'].head).length,'knee',tuple(round(v,3) for v in kn))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ka_cam',((-1.75,YH-2.05,1.65),(-0.05,YH+0.05,0.24),39))))

@ex
def seated_calf_stretch():
    # Seated_Calf_Stretch: sitting tall, the left knee bent with the foot flat, the right leg straight with a band round the ball of the foot; pull the toes toward you
    OPT.setdefault('pronfix',1); YH=Y0+0.32; floor_mat(YH-0.40,1.75); st=_tube('scst',0.008,BANDM)
    activate(('gastrocnemius&right','medial head of gastrocnemius right','lateral head of gastrocnemius right','soleus&right'),('long head of biceps femoris right','semitendinosus right','semimembranosus right'))
    def pose(p):
        e=smooth(p); _sit(YH,4-7*e,3-1*e); rot('neck',R(2),'X'); hR=PB['thighR'].head.copy(); hL=PB['thighL'].head.copy(); leg('L',1,(0.24,hL.y-0.44,0.081),(0.62,-0.3,1.0),(0.08,-0.93,-0.36)); f=R(OPT.get('se_f0',52)+OPT.get('se_f1',46)*e)      # angle of the foot from the shin line
        d=Vector((-0.03,-1,-0.075)).normalized(); fo=Vector((-0.02,-math.cos(f),math.sin(f))).normalized(); aim('thighR',d); aim('shinR',d); aim('footR',fo); aim('toeR',Vector((-0.02,-math.cos(f+R(10)),math.sin(f+R(10))))); upd()
        so=Vector((0,-math.sin(f),-math.cos(f))); so=so if so.dot(d)>0 else -so; bl=PB['toeR'].head.copy()+so*0.034; sm=_shmid(); g={}; base=sm+(bl-sm).normalized()*(OPT.get('se_r0',0.47)-OPT.get('se_r1',0.10)*e)
        for sgn,s in ((1,'L'),(-1,'R')): gp=Vector((bl.x*0.6+sgn*0.085,base.y,base.z)); dr=(Vector((bl.x+sgn*0.045,bl.y,bl.z))-gp).normalized(); g[s]=arm(s,sgn,gp,(sgn*1.0,0.3,-0.4),(-sgn,0,0),bar=tuple(dr),sq=0.03)
        return dict(g=g,bl=bl,so=so)
    def update(st_,p):
        g=st_['g']; bl=st_['bl']; so=st_['so']; X=Vector((1,0,0)); eL=bl+X*0.052-so*0.02; eR=bl-X*0.052-so*0.02; dL=(eL-g['L']).normalized(); dR=(eR-g['R']).normalized(); _set_tube(st,[g['L']-dL*OPT.get('btail',0.045),eL,bl+X*0.040+so*0.006,bl-X*0.040+so*0.006,eR,g['R']-dR*OPT.get('btail',0.045)],rnd=0.03)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('se_cam',((-2.35,YH-1.45,1.15),(0.0,YH-0.33,0.36),38))))

@ex
def tricep_side_stretch():
    # Tricep_Side_Stretch: the right arm across the body and over the left shoulder, the left hand holding the elbow and pressing it in
    OPT.setdefault('pronfix',1)
    activate(('long head of triceps brachii right','lateral head of triceps brachii right','medial head of triceps brachii right'),('scapular spinal part of deltoid right','acromial part of&deltoid right','infraspinatus right','teres minor right'))
    def pose(p):
        e=smooth(p); _tall(dz=0.03); _clav('R',-1,-4-12*e,3); _clav('L',1,-3,0); lu,lf=_arm_len(); sR=PB['upperR'].head.copy(); sL=PB['upperL'].head.copy(); q=R(OPT.get('ts_q0',30)+OPT.get('ts_q1',24)*e); u=Vector((math.sin(q),-math.cos(q),OPT.get('ts_z',0.10))).normalized(); E_=sR+u*lu
        T=sL+Vector((OPT.get('ts_tx',0.00)+0.02*e,OPT.get('ts_ty',-0.03),OPT.get('ts_tz',0.125))); f=(T-E_).normalized(); W=E_+f*lf; arm('R',-1,W,tuple(E_-(sR+W)/2),(0,0.6,-1),curl=FLAT,grab=False,via=(0,-1,0)); hd=(f+Vector((0.15,0.75,-0.35))).normalized(); _orient('R',hd,Vector((0,-0.15,-1)))
        el=PB['fore1R'].head.copy(); n=Vector((-0.30,0.88,0.38)).normalized(); hd=Vector((-0.85,-0.10,-0.10)); hd=(hd-hd.dot(n)*n).normalized(); V=el-n*OPT.get('ts_o',0.060)-hd*0.065; arm('L',1,V,(0.8,-0.2,-1.0),tuple(n),curl=(0.22,0.30,0.20),grab=False,bar=tuple(hd.cross(n))); _orient('L',hd,n)
        if OPT.get('tsdbg'): print('TSS %.2f'%p,'T-W %.3f'%(T-W).length,'missR %.3f'%(W-PB['handR'].head).length,'missL %.3f'%(V-PB['handL'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ts_cam',((-1.35,Y0-2.25,1.65),(0.0,Y0-0.08,1.24),43))))

@ex
def groin_and_back_stretch():
    # Groin_and_Back_Stretch: sitting with the soles together and the knees out, fingers laced behind the head; curl down bringing the elbows inside the thighs
    OPT.setdefault('pronfix',1); YH=Y0+0.16; floor_mat(YH-0.18,1.45)
    activate(('adductor longus','adductor magnus','adductor brevis','gracilis','pectineus'),('longissimus','iliocostalis','multifidus'),through=ERECT)
    def pose(p):
        e=smooth(p); _sit(YH,-2+OPT.get('gb_h',24)*e,2+OPT.get('gb_c',13)*e,z=0.143+0.028*e); rot('neck',R(4+16*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.052,h.y-OPT.get('gb_fy',0.40),0.084),(sgn*1.0,-0.25,OPT.get('gb_kz',0.42)),(-sgn*0.05,-0.92,0.05)); aim('toe'+s,(-sgn*0.03,-0.99,0.05))
        _clav('L',1,-8*e,OPT.get('gb_cl',8)); _clav('R',-1,-8*e,OPT.get('gb_cl',8)); _clasp_head((1.0-0.20*e,-0.35-0.60*e,OPT.get('gb_pz',-0.70)+0.35*e))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('gb_cam',((2.15,YH-1.50,1.10),(0.0,YH-0.12,0.40),41))))

@ex
def one_arm_against_wall():
    # One_Arm_Against_Wall: standing side on to a wall, the raised left arm bent with the forearm on the wall; lean toward the arm until the lat stretches
    OPT.setdefault('pronfix',1); XW=0.44; box('wall',(XW+0.05,Y0+0.0,1.05),(0.10,1.4,2.10),mat('wallm',(0.62,0.62,0.60),0.8)); C_={}
    activate(('latissimus dorsi left',),('teres major left','long head of triceps brachii left','external oblique&left','serratus anterior left'))
    def pose(p):
        e=smooth(p); th=R(OPT.get('ow_t0',52)-OPT.get('ow_t1',30)*e); lu,lf=_arm_len(); u=Vector((math.sin(th),-0.06,math.cos(th))).normalized(); X=0.0; Z=ZH-0.02
        for it in range(3):      # the elbow stays at one spot on the wall: the body moves under it
            reset(); move('pelvis',(X,Y0+0.01,Z)); a=R(OPT.get('ow_b',10))*e; rot('spine2',a*0.5,'Y'); rot('spine3',a*0.5,'Y'); rot('neck',-a*0.7,'Y'); _clav('L',1,0,20+4*e); upd(); E_=PB['upperL'].head+u*lu
            if 'E' not in C_: X+=XW-0.045-E_.x; 
            else: X+=C_['E'].x-E_.x; Z+=C_['E'].z-E_.z
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13+C_.get('fx',X),Y0-0.02,0.068),(sgn*0.25,-1,0.15),(sgn*0.10,-0.93,-0.36))
        E_=PB['upperL'].head+u*lu
        if 'E' not in C_: C_['E']=E_.copy(); C_['fx']=X
        f=Vector((0.02,-0.12,1)).normalized(); W=E_+f*lf; arm('L',1,W,tuple(E_-(PB['upperL'].head+W)/2),(1,0,0),curl=FLAT,grab=False,via=(0.5,-1,0.1)); _orient('L',f,Vector((1,0,0))); _waist_hand('R',-1)
        if OPT.get('owdbg'): print('OW %.2f'%p,'E',tuple(round(v,3) for v in PB['fore1L'].head),'W',tuple(round(v,3) for v in PB['handL'].head),'X %.3f Z %.3f'%(X,Z-ZH))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ow_cam',((-1.45,Y0-3.05,1.45),(0.08,Y0,1.02),36))))

@ex
def standing_biceps_stretch():
    # Standing_Biceps_Stretch: hands clasped behind the back, arms straight; lift the arms up behind until the biceps and the front of the shoulders stretch
    OPT.setdefault('pronfix',1)
    activate(('biceps brachii',),('pectoralis major','clavicular part of&deltoid','coracobrachialis','brachialis'))
    def pose(p):
        e=smooth(p); _tall(dz=0.025); rot('spine3',R(-3*e),'X'); _clav('L',1,8+14*e,0); _clav('R',-1,8+14*e,0); sm=_shmid(); a=R(OPT.get('sb_a0',20)+OPT.get('sb_a1',36)*e); hd=Vector((0,math.sin(a),-math.cos(a))); x=0.030; dx=abs(PB['upperL'].head.x)-x; r=math.sqrt(0.510**2-dx*dx); c=sm+hd*r
        for sgn,s in ((1,'L'),(-1,'R')): W=c+Vector((sgn*x,0,0)); arm(s,sgn,W,(sgn*1.0,-0.2,0.1),(-sgn,0,0),curl=(0.35,0.55,0.40),grab=False); h2=(hd+Vector((-sgn*0.10,0,0))).normalized(); _orient(s,h2,Vector((-sgn,0,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sb_cam',((2.75,Y0+1.15,1.45),(0.0,Y0+0.08,1.12),39))))
