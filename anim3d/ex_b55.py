# batch 56: arm circles, shoulder circles, standing hip circles, torso rotation with a ball, toe touchers, dynamic back stretch, soleus and achilles
# stretch, upper back stretch, the straddle, standing pelvic tilt

@ex
def arm_circles():
    # Arm_Circles: standing, arms straight out to the sides at shoulder height; draw circles about 30 cm across with both hands (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','clavicular part of&deltoid','scapular spinal part of deltoid'),('descending part of&trapezius','supraspinatus','serratus anterior'))
    def pose(p):
        _tall(wx=0.14); t=2*math.pi*p; r=OPT.get('ac_r',0.29)
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,-3*math.cos(t),4+3*math.sin(t)); sh=PB['upper'+s].head.copy(); f=Vector((sgn,-r*math.cos(t),r*math.sin(t))).normalized()
            arm(s,sgn,sh+f*0.505,(sgn*0.1,1.0,-0.35),(0,0,-1),curl=FLAT,grab=False,bar=(0,1,0)); _orient(s,f,Vector((0,0,-1)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ac_cam',((1.55,Y0-2.75,1.60),(0.0,Y0-0.03,1.12),39))))

@ex
def shoulder_circles():
    # Shoulder_Circles: arms hanging loosely; roll both shoulders forward, up, back and down (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('descending part of&trapezius','levator scapulae','acromial part of&deltoid'),('transverse part of&trapezius','rhomboid','clavicular part of&deltoid','pectoralis minor'))
    def pose(p):
        t=2*math.pi*p; _tall()
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,OPT.get('sc_r',2)-OPT.get('sc_f',19)*math.cos(t),OPT.get('sc_u0',9)+OPT.get('sc_u',13)*math.sin(t)); _free_hang(s,sgn,0.505)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sc_cam',((1.75,Y0-2.05,1.65),(0.0,Y0,1.20),43))))

@ex
def standing_hip_circles():
    # Standing_Hip_Circles: standing on the right leg holding a chair, the left knee raised with the shin hanging; open the hip and draw a big circle with
    # the knee, the trunk still (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); OPT.setdefault('wh_z',0.215); OPT.setdefault('wh_x',0.13); T=_chair(-0.46,Y0-0.10,-1)
    activate(('gluteus medius left','tensor fasciae latae left','gluteus minimus left'),('adductor longus left','iliacus&left','psoas&left','gluteus maximus&left','sartorius left'))
    def pose(p):
        t=2*math.pi*p; reset(); move('pelvis',(-0.055,Y0+0.01,ZH-0.004)); leg('R',-1,(-0.085,Y0-0.02,0.068),(-0.15,-1,0.1),(-0.08,-0.93,-0.36))
        a=R(OPT.get('ho_a',62)+OPT.get('ho_ar',22)*math.cos(t)); b=R(OPT.get('ho_b',32)+OPT.get('ho_br',30)*math.sin(t)); d=Vector((math.sin(b),-math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b))); aim('thighL',d)
        ref=Vector((0.0,0.22,-1)); sd=(ref-d*ref.dot(d)*OPT.get('ho_k',0.85)).normalized(); aim('shinL',sd); fr=(d-sd*d.dot(sd)).normalized(); aim('footL',fr*0.80+sd*0.60)
        c=T+Vector((0,0.02,0)); _flat_palm('R',-1,c+Vector((0.055,0.0,0.03)),Vector((-1,-0.15,-0.05)).normalized(),Vector((0,0,-1)),lambda r:r.z-T.z-0.022,(-0.4,1.0,-0.2),(1,0,-1),bar=(0,1,0)); close_fingers('R',0.55)
        _waist_hand('L',1); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ho_cam',((1.75,Y0-2.95,1.35),(-0.05,Y0-0.05,0.86),39))))

@ex
def torso_rotation():
    # Torso_Rotation: standing, an exercise ball held straight out in front in both hands; rotate the torso to one side and to the other, the eyes on the ball
    OPT.setdefault('pronfix',1); RB_=OPT.get('tr_r',0.235); bl=_fitball(RB_)
    activate(('external oblique','internal oblique'),('rectus abdominis','transversus abdominis','clavicular part of&deltoid','multifidus'))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.02,ZH-0.045)); a=R(OPT.get('tr_a',42))*(1-2*e); rot('pelvis',a*0.12,'Z'); stand_legs(wx=0.17,foot_out=0.14)
        for b,k in (('spine1',0.2),('spine2',0.27),('spine3',0.27),('chest',0.26)): rot(b,a*k,(PB[b].tail-PB[b].head).normalized())
        R3=tf('chest').to_3x3(); xs=(R3@Vector((1,0,0))).normalized(); fw=(R3@Vector((0,-1,0))); fw.z=0; fw.normalize(); sm=_shmid(); c=sm+fw*OPT.get('tr_d',0.46)+Vector((0,0,-0.09)); N={}; F_={}; po={}
        for sgn,s in ((1,'L'),(-1,'R')): N[s]=xs*sgn*0.97-fw*0.22; F_[s]=fw+Vector((0,0,0.35)); po[s]=tuple(xs*sgn*0.7+Vector((0,0,-1.0)))
        _ball_hands(c,RB_,N,F_,po); return dict(c=c)
    def update(st_,p): bl.location=st_['c']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('tr_cam',((1.75,Y0-3.05,1.60),(0.0,Y0-0.12,0.94),37))))

@ex
def toe_touchers():
    # Toe_Touchers: on the back, legs almost vertical with a slight knee bend, arms up at 45 deg; curl the shoulders off the floor reaching for the toes, lower back
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH+0.15,1.85)
    activate(('rectus abdominis',),('external oblique','internal oblique','iliacus','psoas'))
    def pose(p):
        e=smooth(p); supine(0.135,YH)
        for b,k in (('spine1',0.10),('spine2',0.28),('spine3',0.32),('chest',0.30)): rot(b,R(OPT.get('tc_c',50)*k*e),'X')
        aim('neck',Vector((0,1,0.25)).lerp((tf('chest').to_3x3()@Vector((0,-0.45,1))).normalized(),e)); aim('head',Vector((0,1,0.25)).lerp((tf('chest').to_3x3()@Vector((0,-0.65,1))).normalized(),e))
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.02,-0.05,1)); aim('shin'+s,(0,-0.22,1)); aim('foot'+s,(0,0.92,0.38))
        ft=(PB['toeL'].head+PB['toeR'].head)/2
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); d0=Vector((sgn*0.10,-0.72,0.69)).normalized(); d1=(ft+Vector((sgn*0.09,0.05,0))-sh).normalized(); f=d0.lerp(d1,e).normalized(); arm(s,sgn,sh+f*0.50,(sgn*1.0,0.3,-0.3),(-sgn,0,0),curl=FLAT,grab=False); _orient(s,f,Vector((-sgn,0,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('tc_cam',((2.55,YH-1.35,1.35),(0.0,YH+0.12,0.45),38))))

@ex
def dynamic_back_stretch():
    # Dynamic_Back_Stretch: feet shoulder width, arms straight; swing them up in front until they are above the head, let them come down again
    OPT.setdefault('pronfix',1)
    activate(('latissimus dorsi','teres major'),('clavicular part of&deltoid','serratus anterior','long head of triceps brachii'))
    def pose(p):
        e=smooth(p); _tall(dz=0.022,wx=0.17); q=R(OPT.get('dy_q0',6)+OPT.get('dy_q1',166)*e); rot('spine3',R(-4*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,-6*math.sin(q),2+20*e); sh=PB['upper'+s].head.copy(); f=Vector((sgn*0.20*(1-e)+sgn*0.02,-math.sin(q),-math.cos(q))).normalized(); arm(s,sgn,sh+f*0.505,(sgn*1.0,0.25*math.cos(q),0.25*math.sin(q)-0.2),(-sgn,0,0),curl=FLAT,grab=False,via=(sgn*0.1,-1,0)); _orient(s,f,Vector((-sgn,0,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('dy_cam',((2.95,Y0-1.75,1.45),(0.0,Y0-0.02,1.02),35))))

@ex
def standing_soleus_and_achilles_stretch():
    # Standing_Soleus_And_Achilles_Stretch: feet hip width, the left foot slightly in front; bend both knees keeping the back heel on the floor
    OPT.setdefault('pronfix',1)
    activate(('soleus&right',),('gastrocnemius&right','medial head of gastrocnemius right','lateral head of gastrocnemius right','tibialis posterior right'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(2+6*e),'X'); move('pelvis',(0,Y0+0.03-OPT.get('so_f',0.03)*e,ZH-0.035-OPT.get('so_d',0.145)*e)); rot('spine2',R(-3*e),'X'); leg('L',1,(0.11,Y0-0.17,0.068),(0.12,-1,0.1),(0.06,-0.93,-0.36)); leg('R',-1,(-0.11,Y0+0.12,0.068),(-0.10,-1,0.1),(-0.05,-0.93,-0.36))
        _waist_hand('L',1); _waist_hand('R',-1); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('so_cam',((-2.75,Y0+1.65,1.30),(0.0,Y0,0.84),38))))

@ex
def upper_back_stretch():
    # Upper_Back_Stretch: fingers clasped with the thumbs down, palms away; round the shoulders and reach the hands forward
    OPT.setdefault('pronfix',1)
    activate(('rhomboid','transverse part of&trapezius'),('ascending part of&trapezius','scapular spinal part of deltoid','infraspinatus','teres minor'))
    def pose(p):
        e=smooth(p); _tall(dz=0.025); 
        for b,k in (('spine2',0.25),('spine3',0.4),('chest',0.35)): rot(b,R(OPT.get('ub_c',20)*k*e),'X')
        rot('neck',R(2+12*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): _clav(s,sgn,2-OPT.get('ub_p',22)*e,0)
        H=_shmid()+Vector((0,-(OPT.get('ub_y0',0.30)+OPT.get('ub_y1',0.185)*e),-0.05)); n=Vector((0,-1,0))
        for sgn,s in ((1,'L'),(-1,'R')): hd=Vector((-sgn*0.93,-0.10,-0.10)).normalized(); arm(s,sgn,H+Vector((sgn*0.088,0,sgn*0.009)),(sgn*1.0,0.1,-0.25),(0,-1,0),curl=(0.12,0.30,0.30),grab=False,bar=(0,0,1)); _orient(s,hd,n)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ub_cam',((2.05,Y0+1.75,1.65),(0.0,Y0-0.12,1.22),43))))

@ex
def the_straddle():
    # The_Straddle: sitting with straight legs in a wide V, hands on the floor in front; lean forward from the hips as far as possible, the hands walking forward
    OPT.setdefault('pronfix',1); YH=Y0+0.30; box('mat',(0,YH-0.32,0.006),(1.45,1.45,0.012),MATM,None,0.003)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','short head of biceps femoris'),('adductor magnus','adductor longus','gracilis','gastrocnemius'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('st_h0',23)+OPT.get('st_h',14)*e),'X'); move('pelvis',(0,YH,0.150+0.012*e))
        for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.9),('chest',0.6)): rot(b,R((OPT.get('st_c0',9)+OPT.get('st_c',3)*e)*k),'X')
        rot('neck',R(-6-8*e),'X'); v=R(OPT.get('st_v',38))
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(h.x+sgn*0.80*math.sin(v),h.y-0.80*math.cos(v),0.078),(0,0,1),(sgn*0.20,-0.24,0.95))
        sm=_shmid()
        for sgn,s in ((1,'L'),(-1,'R')): _palms_mat(s,sgn,(sgn*0.15,sm.y-(OPT.get('st_y0',0.10)+OPT.get('st_y1',0.17)*e),0.06),(sgn*0.05,-1,0),(1.0,0.35,0.4))
        if OPT.get('stdbg'): print('ST %.2f'%p,'reach',round((PB['handL'].head-PB['upperL'].head).length,3),'hz',round(PB['handL'].head.z,3))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('st_cam',((1.95,YH-2.15,1.45),(0.0,YH-0.25,0.32),40))))

@ex
def standing_pelvic_tilt():
    # Standing_Pelvic_Tilt: feet hip width, soft knees, hands on the hips; tilt the pelvis from a small arch until the tailbone tucks forward and the lower back lengthens
    OPT.setdefault('pronfix',1)
    activate(('longissimus','iliocostalis','multifidus'),('gluteus maximus','rectus abdominis','quadratus lumborum'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); a=OPT.get('pt_a',14)-OPT.get('pt_b',32)*e; rot('pelvis',R(a),'X'); move('pelvis',(0,Y0+0.03-0.045*e,ZH-0.055)); rot('spine1',R(-a*0.62),'X'); rot('spine2',R(-a*0.30),'X'); stand_legs(wx=0.12)
        _waist_hand('L',1); _waist_hand('R',-1); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('pt2_cam',((2.85,Y0+0.95,1.30),(0.0,Y0,0.88),37))))
