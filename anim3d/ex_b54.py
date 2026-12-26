# batch 55: upward stretch, shoulder raise, elbows back, dynamic chest stretch, standing hip flexors, scissor kick, hip circles on all fours, hamstring stretch
# with a strap, runner's stretch, sit squats. Red = the stretched muscle in the stretches, the working one in the rest

def _tall(dz=0.02,wx=0.13,out=0.10):
    reset(); move('pelvis',(0,Y0+0.01,ZH-dz)); stand_legs(wx=wx,foot_out=out)

@ex
def upward_stretch():
    # Upward_Stretch: standing, palms together above the head; push the hands up and slightly back until the arms are straight, the back staying straight
    OPT.setdefault('pronfix',1)
    activate(('acromial part of&deltoid','scapular spinal part of deltoid','clavicular part of&deltoid'),('pectoralis major','latissimus dorsi','teres major','serratus anterior'))
    def pose(p):
        e=smooth(p); _tall(); _clav('L',1,0,OPT.get('us_c0',20)+OPT.get('us_c1',16)*e); _clav('R',-1,0,OPT.get('us_c0',20)+OPT.get('us_c1',16)*e); upd(); sm=_shmid(); H=sm+Vector((0,-0.05+OPT.get('us_b',0.13)*e,0.35+(OPT.get('us_z1',0.475)-0.35)*e)); up=Vector((0,0.10*e-0.03,1)).normalized()
        for sgn,s in ((1,'L'),(-1,'R')): arm(s,sgn,H+Vector((sgn*0.021,0,0)),(sgn*1.0,-0.25+0.2*e,0.0),(-sgn,0,0),curl=FLAT,grab=False,bar=(0,1,0),via=(sgn*OPT.get('us_vx',0.35),OPT.get('us_vy',-1),0.1),roll=OPT.get('us_ro',0.0),hinge=OPT.get('us_h',1)); _orient(s,up,Vector((-sgn,0,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('us_cam',((1.65,Y0-2.65,1.65),(0.0,Y0,1.32),38))))

@ex
def shoulder_raise():
    # Shoulder_Raise: standing with the arms relaxed at the sides; raise the shoulders toward the ears, lower them again
    OPT.setdefault('pronfix',1)
    activate(('descending part of&trapezius','levator scapulae'),('acromial part of&deltoid','rhomboid'))
    def pose(p):
        e=smooth(p); _tall(); _clav('L',1,0,-3+OPT.get('sr_u',27)*e); _clav('R',-1,0,-3+OPT.get('sr_u',27)*e); _free_hang('L',1,0.505); _free_hang('R',-1,0.505); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sr_cam',((1.35,Y0-2.35,1.60),(0.0,Y0,1.18),42))))

@ex
def elbows_back():
    # Elbows_Back: standing, both hands on the lower back with the fingers down, elbows out; pull the elbows back as if to touch them together, chest opening
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1)
    activate(('pectoralis major',),('clavicular part of&deltoid','pectoralis minor','biceps brachii'))
    def pose(p):
        e=smooth(p); _tall(); rot('spine3',R(-4*e),'X'); rot('chest',R(-3*e),'X'); _clav('L',1,OPT.get('eb_r',22)*e,0); _clav('R',-1,OPT.get('eb_r',22)*e,0); TP=tf('pelvis')
        for sgn,s in ((1,'L'),(-1,'R')):
            hd=Vector((-sgn*OPT.get('eb_i',0.50),0.05,-0.86)).normalized(); W=TP@Vector((sgn*OPT.get('eb_x',0.125),OPT.get('eb_y',0.075),OPT.get('eb_z',1.095)))
            _flat_palm(s,sgn,W,hd,Vector((-sgn*0.15,-1,0)).normalized(),lambda q:-(TP@Vector((0,OPT.get('eb_w',0.006),1.0))).y+q.y-0.022,(sgn*(1.0-0.45*e),0.40+0.60*e,-0.10),(0,-1,0),bar=(1,0,0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('eb_cam',((2.05,Y0-1.55,1.65),(0.0,Y0+0.02,1.22),44))))

@ex
def dynamic_chest_stretch():
    # Dynamic_Chest_Stretch: standing, straight arms together in front at shoulder height; swing them open as far back as possible and in again, like a big clap
    OPT.setdefault('pronfix',1)
    activate(('pectoralis major',),('clavicular part of&deltoid','rhomboid','transverse part of&trapezius'))
    def pose(p):
        e=smooth(p); _tall(wx=0.15); q=R(OPT.get('dc_q0',99)-OPT.get('dc_q1',117)*e)      # 90 = straight ahead, 0 = to the side, below 0 = behind
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,-10+30*e,0); sh=PB['upper'+s].head.copy(); f=Vector((sgn*math.cos(q),-math.sin(q),0.0)); tn=Vector((-sgn*math.sin(q),-math.cos(q),0)); w=sh+f*0.505
            if e<0.001: w.x=sgn*max(abs(w.x),0.021)
            arm(s,sgn,w,tuple(-tn*0.6+Vector((0,0,-0.6))),tuple(tn),curl=FLAT,grab=False,bar=(0,0,1),via=(sgn*0.4,-1,0)); _orient(s,f,tn)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('dc_cam',((-1.6,Y0-2.7,1.60),(0.0,Y0-0.05,1.10),38))))

@ex
def standing_hip_flexors():
    # Standing_Hip_Flexors: upright, left foot a step in front of the right; bend both knees, lift the back heel and press the right hip forward, the spine vertical
    OPT.setdefault('pronfix',1)
    activate(('iliacus right','psoas major right','rectus femoris right','vastus&right'),('tensor fasciae latae right','sartorius right','gluteus maximus&right'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(1-9*e),'X'); rot('spine1',R(4*e),'X'); rot('spine2',R(4*e),'X'); move('pelvis',(0,Y0+0.06-OPT.get('sh_f',0.10)*e,ZH-0.042-OPT.get('sh_d',0.145)*e)); leg('L',1,(0.10,Y0-0.17,0.068),(0.08,-1,0.1),(0.05,-0.93,-0.36))
        h=R(OPT.get('sh_h',48)*e); ty=Y0+0.10; L_=OPT.get('sh_l',0.135); c,s_=math.cos(h),math.sin(h)      # the back foot rolls up on its ball, the ball stays put
        fo=Vector((-0.05,-0.93*c+0.36*s_,-0.36*c-0.93*s_)).normalized(); ball=Vector((-0.115,ty,0.020+0.026*min(1.0,h/R(48)))); an=ball-fo*L_*1.03; leg('R',-1,tuple(an),(-0.08,-1,0.05),tuple(fo)); aim('toeR',(-0.05,-1,-0.02))
        _waist_hand('L',1); _waist_hand('R',-1)
        if OPT.get('shdbg2'): print('SHF %.2f'%p,'ball',tuple(round(v,3) for v in PB['toeR'].head),'miss',round((PB['footR'].head-an).length,3))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sh_cam',((-2.75,Y0-1.75,1.35),(0.0,Y0,0.86),39))))

@ex
def scissor_kick():
    # Scissor_Kick: on the back, arms out with the palms down, legs almost straight just off the floor; one leg rises to about 45 deg while the other lowers, then they swap,
    # the lower back pressed to the floor (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15)
    activate(('rectus abdominis',),('external oblique','iliacus','psoas','rectus femoris','tensor fasciae latae'))
    def pose(p):
        supine(0.135,YH); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); w=math.sin(2*math.pi*p)
        for sgn,s in ((1,'L'),(-1,'R')):
            a=R(OPT.get('sk_m',27)+OPT.get('sk_r',18)*w*sgn); b=a-R(8); aim('thigh'+s,(sgn*0.04,-math.cos(a),math.sin(a))); aim('shin'+s,(-sgn*0.01,-math.cos(b),math.sin(b))); f=b+R(52); aim('foot'+s,(0,-math.cos(f),math.sin(f)))
            sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.33,sh.y-0.36,0.045),(sgn*0.8,0.6,0.3),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.65,-0.75,0.0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sk_cam',((2.55,YH-1.45,1.25),(0.0,YH-0.05,0.32),39))))

@ex
def hip_circles_prone():
    # Hip_Circles_(Prone): on hands and knees, one knee lifted off the floor and kept bent; draw a big circle with the knee, the trunk still (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.17,1.75); C_={}; KY=Y0+0.28
    activate(('gluteus medius left','tensor fasciae latae left','gluteus minimus left'),('adductor longus left','adductor magnus&left','gluteus maximus&left','piriformis left'))
    def pose(p):
        reset(); rot('pelvis',R(84),'X'); move('pelvis',(-0.015,KY,0.5)); rot('neck',R(-18),'X'); upd(); L1=PB['thighL'].bone.length; hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY+0.01-hm.y,0.062+L1-hm.z))); upd(); _kneel_shin('R',-1,-0.115,KY)
        t=2*math.pi*p; b=R(OPT.get('hc_b',42)-OPT.get('hc_br',24)*math.cos(t)); a=R(OPT.get('hc_a',4)+OPT.get('hc_ar',30)*math.sin(t)); d=Vector((math.sin(b),math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b))); aim('thighL',d)
        ref=Vector((0,1.0,0.44+0.10*math.sin(a))); sd=(ref-d*ref.dot(d)).normalized(); sd=(sd-d*0.05).normalized(); aim('shinL',sd); aim('footL',(sd*0.96+d*0.28)); aim('toeL',sd); sm=_shmid()
        if 'HY' not in C_: C_['HY']=sm.y-0.03
        for sgn,s in ((1,'L'),(-1,'R')): _palms_mat(s,sgn,(sgn*0.19,C_['HY'],0.06),(sgn*0.05,-1,0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('hc_cam',((2.35,Y0+1.65,1.35),(0.05,Y0+0.12,0.38),40))))

@ex
def hamstring_stretch():
    # Hamstring_Stretch: on the back, right leg flat, a strap looped over the ball of the left foot and held in both hands; pull the straight left leg toward the head
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15)
    activate(('long head of biceps femoris left','short head of biceps femoris left','semitendinosus left','semimembranosus left'),('medial head of gastrocnemius left','lateral head of gastrocnemius left')); st=_tube('hsst',0.008,BANDM)
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); hR=PB['thighR'].head.copy(); leg('R',-1,(hR.x-0.02,hR.y-0.82,0.075),(0,0,1),(-0.08,-0.42,0.90))
        a=R(OPT.get('hs_a0',62)+OPT.get('hs_a1',40)*e); aim('thighL',(0.02,-math.cos(a),math.sin(a))); b=a-R(4); aim('shinL',(0,-math.cos(b),math.sin(b))); f=b+R(70+14*e); fo=Vector((0,-math.cos(f),math.sin(f))); aim('footL',fo); aim('toeL',Vector((0,-math.cos(f+R(8)),math.sin(f+R(8)))))
        upd(); so=Vector((0,-math.sin(f),-math.cos(f)))*1.0; so=so if so.dot(PB['shinL'].tail-PB['shinL'].head)>0 else -so; bl=PB['toeL'].head.copy()+so*0.034; sm=_shmid(); T=Vector((0.03,0,0)); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); lk=(bl-sh).normalized(); w=Vector((0.03+sgn*0.085,0,0)); base=sm+(bl-sm).normalized()*(OPT.get('hs_r0',0.47)-OPT.get('hs_r1',0.15)*e); gp=Vector((w.x,base.y,base.z)); dr=(Vector((bl.x+sgn*0.045,bl.y,bl.z))-gp).normalized(); g[s]=arm(s,sgn,gp,(sgn*1.0,-0.1,-0.5),(-sgn,0,0),bar=tuple(dr),sq=0.03)
        return dict(g=g,bl=bl,so=so,fo=fo)
    def update(st_,p):
        g=st_['g']; bl=st_['bl']; so=st_['so']; X=Vector((1,0,0)); P=[]
        eL=bl+X*0.052-so*0.02; eR=bl-X*0.052-so*0.02; dL=(eL-g['L']).normalized(); dR=(eR-g['R']).normalized(); P=[g['L']-dL*OPT.get('btail',0.045),eL,bl+X*0.040+so*0.006,bl-X*0.040+so*0.006,eR,g['R']-dR*OPT.get('btail',0.045)]; _set_tube(st,P,rnd=0.03)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hs_cam',((2.55,YH-1.45,1.35),(0.0,YH-0.02,0.44),36))))

@ex
def runners_stretch():
    # Runners_Stretch: low lunge, right foot flat in front, left leg long behind on the ball of the foot, hands on the floor either side of the front foot; push the hips up
    # until the front leg straightens and its hamstring stretches, sink back down
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.12,1.95)
    activate(('long head of biceps femoris right','short head of biceps femoris right','semitendinosus right','semimembranosus right'),('gastrocnemius&right','medial head of gastrocnemius right','lateral head of gastrocnemius right','iliacus left','rectus femoris left'))
    HY=Y0-OPT.get('rs_hy',0.33); FY=Y0-OPT.get('rs_fy',0.20)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('rs_p0',62)+OPT.get('rs_p1',26)*e),'X'); move('pelvis',(0,Y0+0.08+OPT.get('rs_dy',0.09)*e,OPT.get('rs_z0',0.385)+OPT.get('rs_dz',0.255)*e))
        for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.8),('chest',0.6)): rot(b,R(OPT.get('rs_c',7)*k*e),'X')
        rot('neck',R(-22+24*e),'X'); leg('R',-1,(OPT.get('rs_fx',-0.17),FY,0.081),(OPT.get('rs_px',-0.22),-1,0.4),(-0.12,-0.92,-0.36)); _foot_level('R'); ft=Vector((0.0,-0.30,-0.95)); an=Vector((0.10,Y0+OPT.get('rs_by',0.68),0.180)); leg('L',1,tuple(an),(0.05,-0.4,-1.0),tuple(ft)); aim('toeL',(0,-1,0.12))
        for sgn,s in ((1,'L'),(-1,'R')): _palms_mat(s,sgn,(sgn*0.255 if s=='L' else -0.365,HY,0.06),(sgn*0.05,-1,0),(0.7,0.7,0.4))
        if OPT.get('rsdbg'): print('RS %.2f'%p,'reach',round((PB['handL'].head-PB['upperL'].head).length,3),'handz',round(PB['handL'].head.z,3),'footL',tuple(round(v,3) for v in PB['footL'].head),'footR',tuple(round(v,3) for v in PB['footR'].head))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('rs_cam',((-2.65,Y0-1.35,1.15),(0.0,Y0+0.10,0.40),39))))

@ex
def sit_squats():
    # Sit_Squats: feet shoulder width; sit the hips back into a partial squat, above parallel, and quickly come back up, arms reaching forward for balance
    OPT.setdefault('pronfix',1)
    activate(('rectus femoris','vastus'),('gluteus maximus','gluteus medius','long head of biceps femoris','semitendinosus','adductor magnus'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(2+OPT.get('sq_h',28)*e),'X'); move('pelvis',(0,Y0+0.02+OPT.get('sq_y',0.17)*e,ZH-0.02-OPT.get('sq_z',0.225)*e)); rot('spine3',R(-5*e),'X'); rot('neck',R(-14*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.17,Y0-0.03,0.068),(sgn*0.38,-1,0.1),(sgn*0.24,-0.90,-0.36))
        q=R(OPT.get('sq_q0',8)+OPT.get('sq_q1',78)*e)
        for sgn,s in ((1,'L'),(-1,'R')): sh=PB['upper'+s].head.copy(); f=Vector((sgn*(0.24-0.14*e),-math.sin(q),-math.cos(q))).normalized(); arm(s,sgn,sh+f*0.50,(sgn*0.5,0.8,-0.4),(-sgn,0,0),curl=FLAT,grab=False); _orient(s,f,Vector((-sgn,0,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sq_cam',((-2.35,Y0-2.25,1.35),(0.0,Y0+0.02,0.86),39))))
