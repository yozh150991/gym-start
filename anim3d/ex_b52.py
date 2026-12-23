# batch 53: stretches and leg swings - child's pose, pelvic tilt into bridge, kneeling hip flexor, standing toe touches, standing lateral stretch,
# seated floor hamstring stretch, 90/90 hamstring, front / side leg raises (swings) holding a chair, rear leg raises on all fours. Red = the stretched muscle

def _kneel_shin(s,sgn,x,ky,kz=0.062):
    """thigh to the knee point on the mat, shin back along the floor, foot pointed"""
    aim('thigh'+s,Vector((x,ky,kz))-PB['thigh'+s].head); aim('shin'+s,(0,1,0.03)); aim('foot'+s,(0,0.96,-0.28)); aim('toe'+s,(0,1,0.0))

def _palms_mat(s,sgn,W,hd=(0,-1,0),pole=(0.4,1.0,0.3),mat_=0.012,via=None):
    _flat_palm(s,sgn,Vector(W),Vector(hd).normalized(),Vector((0,0,-1)),lambda q:q.z-mat_-0.022,(sgn*pole[0],pole[1],pole[2]),(0,1,-1),bar=(1,0,0),via=via)

@ex
def childs_pose():
    # Childs_Pose: from hands and knees with the hands well in front, sit the hips back onto the heels, the arms staying long on the floor, the back rounding and
    # the forehead coming down to the mat
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.08,2.0)
    activate(('longissimus','iliocostalis','multifidus'),('latissimus dorsi','gluteus maximus','rhomboid'),through=ERECT)
    KY=Y0+0.28; HY=KY-OPT.get('cp_hy',0.62)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(86+OPT.get('cp_pt',-8)*e),'X'); move('pelvis',(0,KY,0.5))
        for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.8),('chest',0.5)): rot(b,R(OPT.get('cp_c',9.5)*k*e),'X')
        rot('neck',R(-12+OPT.get('cp_n',22)*e),'X'); upd(); L1=PB['thighL'].bone.length; hm=(PB['thighL'].head+PB['thighR'].head)/2
        a=R(OPT.get('cp_a',66)*e); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY+L1*math.sin(a)-hm.y,0.062+L1*math.cos(a)-hm.z))); upd()      # the thighs swing back about the knees until the hips meet the heels
        for sgn,s in ((1,'L'),(-1,'R')): _kneel_shin(s,sgn,sgn*0.12,KY); _palms_mat(s,sgn,(sgn*0.19,HY,0.06),(sgn*0.04,-1,0),(0.8,0.6,0.5),via=tuple(tf('chest').to_3x3()@Vector((0,-1,0))))
        if OPT.get('cpdbg'): print('CP %.2f'%p,'reach %.3f'%(PB['handL'].head-PB['upperL'].head).length,'head z %.3f'%PB['head'].head.z,'hip',tuple(round(v,3) for v in hm))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cp_cam',((2.65,Y0-1.05,1.15),(0.0,Y0+0.05,0.28),38))))

@ex
def pelvic_tilt_into_bridge():
    # Pelvic_Tilt_Into_Bridge: lying on the back with the heels under the knees; first lift only the tailbone (pelvic tilt, stomach in), then peel the whole spine
    # off the floor into a bridge, the neck staying down
    OPT.setdefault('pronfix',1); YS=Y0+0.40; floor_mat(YS-0.25); D_=0.45; PM=R(24)
    activate(('longissimus','iliocostalis','multifidus'),('gluteus maximus','rectus abdominis','long head of biceps femoris','semitendinosus'),through=ERECT)
    def pose(p):
        t_=smooth(min(1.0,p/0.35)); b_=smooth(max(0.0,(p-0.25)/0.75)); ph=PM*b_; h=D_*math.sin(ph)+0.142*math.cos(ph)+0.022*t_*(1-b_)+0.012*t_; yh=YS-D_*math.cos(ph)+0.122*math.sin(ph); tl=R(OPT.get('pt_t',17))*t_*(1-b_)
        reset(); rot('pelvis',R(-90)-ph-tl,'X'); move('pelvis',(0,yh,h)); rot('spine1',tl*0.7,'X'); rot('spine2',tl*0.3,'X'); aim('neck',Vector((0,1,0.25)).lerp(Vector((0,1,0.62)),b_)); aim('head',(0,1,0.25))
        yk=YS-D_*math.cos(PM)+0.122*math.sin(PM)-0.41*math.cos(PM)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.13,yk,0.081),(sgn*0.15,-0.4,1.0))
        for sgn,s in ((1,'L'),(-1,'R')): sh=PB['upper'+s].head.copy(); arm(s,sgn,(sgn*0.25,sh.y-0.50,0.05),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('pt_cam',((2.45,Y0-1.35,1.05),(0.0,Y0+0.15,0.28),44))))

@ex
def kneeling_hip_flexor():
    # Kneeling_Hip_Flexor: half kneeling, right foot flat in front, left knee on the mat behind with the top of the foot on the floor, hands on the front thigh;
    # shift the hips forward until the front of the left hip stretches, torso upright
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.12,1.9)
    activate(('iliacus&left','psoas&left','rectus femoris&left','vastus&left'),('sartorius left','tensor fasciae latae left','gluteus maximus&right')); KY=Y0+OPT.get('kh_k',0.24)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(4-8*e),'X'); move('pelvis',(0,Y0,0.6)); rot('neck',R(-2),'X'); upd(); L1=PB['thighL'].bone.length; a=R(OPT.get('kh_a0',10)+OPT.get('kh_a1',34)*e); h=PB['thighL'].head.copy(); P=PB['pelvis'].head.copy()
        dx=h.x-0.09; L=math.sqrt(L1*L1-dx*dx); move('pelvis',P+Vector((0,KY-L*math.sin(a)-h.y,0.062+L*math.cos(a)-h.z))); upd(); _kneel_shin('L',1,0.09,KY)
        leg('R',-1,(-0.13,Y0-OPT.get('kh_f',0.40),0.081),(-0.1,-1,0.4),(-0.06,-0.93,-0.36)); kn=PB['shinR'].head.copy(); hp=PB['thighR'].head.copy(); u=(kn-hp).normalized(); nz=(Vector((0,0,1))-u*u.z).normalized()
        for sgn,s,k in ((1,'L',0.80),(-1,'R',0.56)):
            c=hp.lerp(kn,k)+nz*(0.072 if s=='L' else 0.100)+Vector((sgn*0.025+(0.02 if s=='L' else -0.02),0,0)); hd=(u*0.8+Vector((-sgn*0.45,0,0))).normalized()
            _flat_palm(s,sgn,c-hd*0.06+nz*0.03,hd,-nz,lambda q,c=c:(q-c).dot(nz)-0.022,(sgn*1.0,0.6,-0.3),(0,0.3,-1),bar=tuple(hd.cross(nz)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('kh_cam',((2.55,Y0-1.60,1.20),(0.0,Y0+0.05,0.55),38))))

@ex
def standing_toe_touches():
    # Standing_Toe_Touches: standing with straight legs, bend at the waist and let the upper body, arms and head hang down in front, hands toward the toes
    OPT.setdefault('pronfix',1)
    activate(('long head of biceps femoris','short head of biceps femoris','semitendinosus','semimembranosus'),('gastrocnemius','longissimus','iliocostalis','gluteus maximus'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(2+OPT.get('tt_h',74)*e),'X'); move('pelvis',(0,Y0+0.02+OPT.get('tt_y',0.13)*e,ZH-0.035-OPT.get('tt_z',0.02)*e))
        for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.9),('chest',0.7)): rot(b,R(OPT.get('tt_c',14)*k*e),'X')
        rot('neck',R(10*e),'X'); upd(); hp=PB['thighL'].head.copy(); Lg=(PB['thighL'].bone.length+PB['shinL'].bone.length)*OPT.get('tt_l',0.997); P=PB['pelvis'].head.copy(); hy=Y0-0.02+OPT.get('tt_hy',0.10)*e+0.015
        move('pelvis',P+Vector((0,hy-hp.y,0.068+math.sqrt(Lg*Lg-(hy-Y0+0.02)**2-(hp.x-0.12)**2)-hp.z))); upd(); stand_legs(wx=0.12); hz=OPT.get('tt_hz',0.15)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); d0=Vector((sgn*0.13,-0.02,-1)).normalized(); w0=sh+d0*0.50; f=Vector((sgn*0.02,OPT.get('tt_fy',-0.06),-1)).normalized(); w=sh+(d0.lerp(f,e)).normalized()*0.505
            arm(s,sgn,w,(sgn*0.6,0.8,0.0),(-sgn*1.0,0.5*e,0),curl=FLAT,grab=False); flat_hand(s,((w-sh)+Vector((-sgn*0.03,-0.04,0))).normalized())
        if OPT.get('ttdbg'): print('TT %.2f'%p,'hand z %.3f'%PB['handL'].tail.z,'y %.3f'%(PB['handL'].tail.y-Y0),'reach',round((PB['footL'].head-PB['thighL'].head).length,3))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('tt_cam',((2.75,Y0-1.75,1.35),(0.0,Y0-0.05,0.86),39))))

@ex
def standing_lateral_stretch():
    # Standing_Lateral_Stretch: feet a little wider than the hips, knees soft, right hand on the right hip, left hand behind the head with the elbow up; incline the
    # torso to the right, the weight staying even on both feet
    OPT.setdefault('pronfix',1)
    activate(('external oblique&left','internal oblique&left'),('latissimus dorsi left','quadratus lumborum left','rectus abdominis','serratus anterior left'))
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0.015*e,Y0+0.01,ZH-0.055)); rot('pelvis',R(2),'X'); stand_legs(wx=0.20,foot_out=0.18); a=R(OPT.get('ls_a',36))*e
        for b,k in (('spine1',0.22),('spine2',0.27),('spine3',0.26),('chest',0.20)): rot(b,-a*k,'Y')
        rot('neck',-a*0.25,'Y'); _hand_head('L',1,side=0.05,pole=(0.9,-0.15,0.5)); TP=tf('pelvis'); w=TP@Vector((-0.175,Y0-0.035,0.985)); arm('R',-1,w,(-1.0,0.35,0.1),(1,0,0),curl=FLAT,grab=False); flat_hand('R',(0.10,-1,-0.35))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ls_cam',((1.35,Y0-3.25,1.35),(-0.03,Y0,0.90),40))))

@ex
def seated_floor_hamstring_stretch():
    # Seated_Floor_Hamstring_Stretch: sitting on a mat, right leg straight in front, left leg bent with the sole against the right inner thigh; lean forward from
    # the hips and reach both hands to the right ankle
    OPT.setdefault('pronfix',1); YH=Y0+0.35; floor_mat(YH-0.42,1.75)
    activate(('long head of biceps femoris right','short head of biceps femoris right','semitendinosus right','semimembranosus right'),('gastrocnemius&right','longissimus','iliocostalis'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(-4+OPT.get('sf_h',34)*e),'X'); move('pelvis',(0,YH,0.135))
        for b,k in (('spine1',1.0),('spine2',1.0),('spine3',0.9),('chest',0.6)): rot(b,R(2+OPT.get('sf_c',11)*k*e),'X')
        tw=R(OPT.get('sf_tw',14))*e
        for b in ('spine2','spine3','chest'): rot(b,-tw/3,(PB[b].tail-PB[b].head).normalized())      # chest turns to the straight leg
        rot('neck',R(-4+4*e),'X'); hR=PB['thighR'].head.copy(); hL=PB['thighL'].head.copy(); leg('R',-1,(hR.x-0.02,hR.y-0.815,0.075),(0,0,1),(-0.03,-0.30,0.95))
        aL=Vector((hR.x+OPT.get('sf_ax',0.135),hR.y-OPT.get('sf_ay',0.30),0.090)); leg('L',1,aL,(1.0,-0.45,OPT.get('sf_kz',0.10)),(-0.55,-0.80,0.10)); aim('toeL',(-0.4,-0.9,0.1))
        an=PB['footR'].head.copy(); kn=PB['shinR'].head.copy(); u=(an-kn).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w0=kn.lerp(PB['thighR' if s=='R' else 'thighR'].head,0.25)+Vector((sgn*0.075,0,0.075)); w1=an-u*OPT.get('sf_g',0.10)+Vector((sgn*OPT.get('sf_gx',0.062),0,OPT.get('sf_gz',0.045)))
            w=w0.lerp(w1,e); hd=(u+Vector((0,0,-0.10))).normalized(); n=Vector((-sgn,0,-0.35)).normalized(); arm(s,sgn,w,(sgn*1.0,0.3,0.1),tuple(n),curl=(0.12,0.16,0.10),grab=False,bar=tuple(hd.cross(n))); _orient(s,hd,n)
        if OPT.get('sfdbg'): print('SF %.2f'%p,'reach',[round((PB['hand'+s].head-PB['upper'+s].head).length,3) for s in 'LR'])
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sf_cam',((-2.35,YH-1.75,1.35),(0.0,YH-0.36,0.32),39))))

@ex
def hamstring_90_90():
    # 90_90_Hamstring: lying on the back, right leg straight on the floor, left hip and knee at 90 deg, hands bracing the back of the left thigh; straighten the knee
    # so the leg points at the ceiling, pause, bend again
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15)
    activate(('long head of biceps femoris left','short head of biceps femoris left','semitendinosus left','semimembranosus left'),('gastrocnemius&left',))
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); hR=PB['thighR'].head.copy(); leg('R',-1,(hR.x-0.02,hR.y-0.82,0.075),(0,0,1),(-0.08,-0.42,0.90))
        aim('thighL',(0.03,OPT.get('hn_t',-0.06),1)); k=R(90+OPT.get('hn_k',-82)*e); aim('shinL',(0,-math.sin(k),math.cos(k))); f=k-R(80); aim('footL',(0,-math.sin(f),math.cos(f)))      # toes toward the head the whole way (the old formula turned the foot backward at the top)
        hp=PB['thighL'].head.copy(); kn=PB['shinL'].head.copy(); u=(kn-hp).normalized()
        for sgn,s in ((1,'L'),(-1,'R')):
            c=hp.lerp(kn,OPT.get('hn_c',0.70)); w=c+Vector((sgn*(OPT.get('hn_x',0.128) if s=='L' else 0.148),OPT.get('hn_y',0.075),0)); hd=Vector((-sgn*0.35,-0.90,0.10)).normalized(); n=Vector((-sgn*0.90,-0.35,0)).normalized()
            arm(s,sgn,w,(sgn*1.0,0.3,-0.4),tuple(n),curl=(0.30,0.35,0.25),grab=False,bar=(0,0,1)); _orient(s,hd,n)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('hn_cam',((2.55,YH-1.35,1.35),(0.0,YH-0.02,0.42),38))))

def _chair(x,y,face=1):
    """plain chair standing beside the athlete, its back toward him; returns the top of the back rest"""
    W=mat('wood',(0.42,0.27,0.15),0.6); H=0.92; sx=face*0.40
    for dx in (0.0,sx):
        for dy in (-0.19,0.19): box('chl',(x+dx,y+dy,(H if dx==0 else 0.44)/2),(0.035,0.035,H if dx==0 else 0.44),W)
    box('chs',(x+sx/2,y,0.455),(0.44,0.42,0.03),W); box('cht',(x,y,H-0.018),(0.042,0.424,0.064),W); box('chm',(x,y,0.70),(0.02,0.35,0.08),W); return Vector((x,y,H+0.01))

def _leg_swing(side):
    OPT.setdefault('pronfix',1); T=_chair(-0.46,Y0-OPT.get('lw_cy',0.10),-1)
    if side: activate(('adductor longus left','adductor magnus&left','adductor brevis left','gracilis left','pectineus left'),('gluteus medius left','tensor fasciae latae left'))
    else: activate(('long head of biceps femoris left','semitendinosus left','semimembranosus left','short head of biceps femoris left'),('gluteus maximus&left','rectus femoris&left','iliacus&left'))
    def pose(p):
        e=smooth(p); reset(); q=(OPT.get('lw_s0',-14)+(OPT.get('lw_s1',52)-OPT.get('lw_s0',-14))*e) if side else (OPT.get('lw_f0',-28)+(OPT.get('lw_f1',72)-OPT.get('lw_f0',-28))*e); a=R(q)
        if side: rot('pelvis',R(-q*0.12),'Y'); rot('spine2',R(q*0.05),'Y')
        else: rot('pelvis',R(-q*0.10 if q>0 else -q*0.45),'X'); rot('spine2',R(q*0.10 if q>0 else q*0.35),'X')
        move('pelvis',(-0.055,Y0+0.01,ZH-0.004)); leg('R',-1,(-0.085,Y0-0.02,0.068),(-0.15,-1,0.1),(-0.08,-0.93,-0.36)); y0=OPT.get('lw_y',-0.13)*(1-e) if side else 0.0
        if side: d=Vector((math.sin(a),y0,-math.cos(a))).normalized(); fo=Vector((math.sin(a)*0.40,-0.92,-math.cos(a)*(0.18+0.22*min(1.0,e*3))))
        else: d=Vector((0.02,-math.sin(a),-math.cos(a))).normalized(); fr=Vector((0,-math.cos(a),math.sin(a))); fo=fr*0.92+d*(0.38 if q>0 else 0.38+q*0.008)
        aim('thighL',d); aim('shinL',d); aim('footL',fo)
        c=T+Vector((0,0.02,0)); _flat_palm('R',-1,c+Vector((0.055,0.0,0.03)),Vector((-1,-0.15,-0.05)).normalized(),Vector((0,0,-1)),lambda r:r.z-T.z-0.022,(-0.4,1.0,-0.2),(1,0,-1),bar=(0,1,0)); close_fingers('R',0.55)
        _waist_hand('L',1); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lw_cam',((1.55,Y0-3.10,1.35),(-0.05,Y0-0.02,0.86),39) if side else ((2.95,Y0-1.65,1.35),(-0.05,Y0-0.10,0.86),38))))

@ex
def front_leg_raises():
    # Front_Leg_Raises: standing beside a chair with one hand on its back, swing the straight left leg forward and up, then down and back as far as it goes
    return _leg_swing(False)

@ex
def side_leg_raises():
    # Side_Leg_Raises: standing on the right leg beside a chair, swing the straight left leg out to the side as far as possible, then down across the other leg
    return _leg_swing(True)

@ex
def rear_leg_raises():
    # Rear_Leg_Raises: on hands and knees looking forward; extend the left leg up and back, hip and knee straightening together, return to the knee
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.22,2.0); C_={}
    activate(('rectus femoris&left','vastus&left'),('gluteus maximus&left','iliacus&left','long head of biceps femoris left'))
    KY=Y0+0.28
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(84),'X'); move('pelvis',(0,KY,0.5)); rot('neck',R(-20),'X'); upd(); L1=PB['thighL'].bone.length; hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY+0.01-hm.y,0.062+L1-hm.z))); upd(); _kneel_shin('R',-1,-0.11,KY)
        a=R(OPT.get('rl_a',104)*e); k=R(OPT.get('rl_k',92)*(1-e)); up=0.028*math.sin(math.pi*min(1.0,e*1.6))
        d=Vector((0.02,math.sin(a),-math.cos(a))); aim('thighL',d); b=a+k; sd=Vector((0,math.sin(b),-math.cos(b))); aim('shinL',sd); f=b-R(16*(1-e)+20*e)+R(0); aim('footL',(0,math.sin(f),-math.cos(f))); aim('toeL',(0,math.sin(b),-math.cos(b)))
        sm=_shmid()
        if 'HY' not in C_: C_['HY']=sm.y-0.03
        for sgn,s in ((1,'L'),(-1,'R')): _palms_mat(s,sgn,(sgn*0.19,C_['HY'],0.06),(sgn*0.05,-1,0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('rl_cam',((2.65,Y0-1.35,1.25),(0.0,Y0+0.25,0.45),37))))
