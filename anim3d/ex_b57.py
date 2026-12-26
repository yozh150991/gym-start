# batch 58: wrist circles, ankle circles, iron crosses, gastrocnemius stretch with the heel on a step, dancer's stretch, Olympic squat, two chair stretches,
# kneeling forearm stretch, groin stretch with a band

@ex
def wrist_circles():
    # Wrist_Circles: standing, arms straight out to the sides at shoulder height, palms down; only the hands turn, drawing circles (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1)
    activate(('flexor carpi','flexor digitorum superficialis','palmaris longus','extensor carpi','extensor digitorum'),('brachioradialis','pronator teres','acromial part of&deltoid'))
    def pose(p):
        _tall(wx=0.14); t=2*math.pi*p; a=R(OPT.get('wc_a',34))
        for sgn,s in ((1,'L'),(-1,'R')):
            _clav(s,sgn,-2,4); sh=PB['upper'+s].head.copy(); arm(s,sgn,(sh.x+sgn*0.505,sh.y-0.03,sh.z+0.005),(sgn*0.1,0.9,-0.4),(0,0,-1),curl=FLAT,grab=False)
            hd=Vector((sgn,-math.tan(a)*0.75*math.sin(t),math.tan(a)*math.cos(t))).normalized(); _orient(s,hd,Vector((-sgn*0.0,0,-1)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('wc_cam',((1.05,Y0-2.75,1.65),(0.0,Y0-0.03,1.30),44))))

@ex
def ankle_circles():
    # Ankle_Circles: standing on the right leg holding a chair, the left foot a little off the floor; draw a big circle with the big toe (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); T=_chair(-0.46,Y0-0.10,-1)
    activate(('gastrocnemius&left','medial head of gastrocnemius left','lateral head of gastrocnemius left','soleus left'),('tibialis anterior left','fibularis','extensor digitorum longus left'))
    def pose(p):
        t=2*math.pi*p; reset(); move('pelvis',(-0.055,Y0+0.01,ZH-0.004)); leg('R',-1,(-0.085,Y0-0.02,0.068),(-0.15,-1,0.1),(-0.08,-0.93,-0.36))
        a=R(OPT.get('ak_a',24)); d=Vector((0.06,-math.sin(a),-math.cos(a))).normalized(); aim('thighL',d); sd=Vector((0.06,-math.sin(a*0.75),-math.cos(a*0.75))).normalized(); aim('shinL',sd); fr=(Vector((0,-1,0))-sd*sd.y*-1).normalized(); fr=(Vector((0,-1,0))-sd*Vector((0,-1,0)).dot(sd)).normalized(); X=fr.cross(sd).normalized(); X=X if X.x>0 else -X
        f=R(OPT.get('ak_f0',34)-OPT.get('ak_f',22)*math.cos(t)); b=R(OPT.get('ak_b',22)*math.sin(t)); fo=(fr*math.cos(f)*math.cos(b)+sd*math.sin(f)*math.cos(b)+X*math.sin(b)); aim('footL',fo); aim('toeL',fo)
        c=T+Vector((0,0.02,0)); _flat_palm('R',-1,c+Vector((0.055,0.0,0.03)),Vector((-1,-0.15,-0.05)).normalized(),Vector((0,0,-1)),lambda r:r.z-T.z-0.022,(-0.4,1.0,-0.2),(1,0,-1),bar=(0,1,0)); close_fingers('R',0.55)
        _waist_hand('L',1); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ak_cam',((1.65,Y0-1.75,0.75),(-0.02,Y0-0.10,0.30),40))))

@ex
def iron_crosses_stretch():
    # Iron_Crosses_(stretch): face down, arms straight out to the sides with the palms on the floor; bend one knee and take the leg across the back of the body to the
    # floor near the opposite hand, return, then the other leg (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); YH=Y0-0.45; floor_mat(YH+0.55,2.2); C_={}
    activate(('rectus femoris','vastus','iliacus','psoas'),('gluteus maximus','external oblique','rectus abdominis','longissimus','pectoralis major'))
    def pose(p):
        q=math.sin(2*math.pi*p); w=smooth(abs(q)); sg=1 if q>=0 else -1; _anchor(C_,lambda:_prone_lie(YH,0,OPT.get('ic_nk',-12)),0.105); _prone_lie(YH,0,OPT.get('ic_nk',-12)); _roll_low(sg,w,OPT.get('ic_r',64)); _hold(C_,OPT.get('ic_z',0.052)*w,1)
        for sgn,s in ((1,'L'),(-1,'R')):
            hp=PB['thigh'+s].head.copy()
            if sgn!=sg: d=Vector((C_[s].x-hp.x,0.80,C_[s].z-hp.z)).normalized(); aim('thigh'+s,d); aim('shin'+s,d); aim('foot'+s,(0,0.97,-0.20)); aim('toe'+s,(0,1,-0.05)); continue
            d0=Vector((sgn*0.05,1,(0.105-hp.z)/0.80)).normalized(); d1=Vector((-sgn*OPT.get('ic_tx',0.52),0.80,OPT.get('ic_tz',0.30))).normalized(); d=d0.lerp(d1,w).normalized(); aim('thigh'+s,d)
            k=R(OPT.get('ic_k',105))*smooth(min(1.0,abs(q)*1.25)); up=Vector((0,0,1)).lerp(Vector((-sgn*0.80,0,-0.40)),w); up=(up-d*up.dot(d)).normalized(); sd=(d*math.cos(k)+up*math.sin(k)).normalized(); aim('shin'+s,sd); bk=(up*math.cos(k)-d*math.sin(k)).normalized(); aim('foot'+s,sd*0.90-bk*0.42); aim('toe'+s,sd)
            if OPT.get('icdbg'): print('IC %.3f'%p,s,'knee',tuple(round(v,3) for v in PB['shin'+s].head),'ank',tuple(round(v,3) for v in PB['foot'+s].head),'toe',tuple(round(v,3) for v in PB['toe'+s].tail))
        for sgn,s in ((1,'L'),(-1,'R')): sh=PB['upper'+s].head.copy(); _palms_mat(s,sgn,(sh.x+sgn*0.49,sh.y-0.02,0.05),(sgn*1.0,-0.15,0),pole=(0.2,0.9,0.3),mat_=0.0)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ic_cam',((1.55,YH+2.85,1.75),(0.0,YH+0.42,0.20),39))))

@ex
def standing_gastrocnemius_calf_stretch():
    # Standing_Gastrocnemius_Calf_Stretch: right heel on a step with the knee straight, left knee soft, back flat; the right hand holds the right toes and pulls them toward
    # the knee, the left hand rests on the left thigh
    OPT.setdefault('pronfix',1); SH=OPT.get('sg_sh',0.22); YS=Y0-OPT.get('sg_y',0.46); box('step',(-0.10,YS-0.10,SH/2),(0.55,0.36,SH),mat('wood',(0.42,0.27,0.15),0.6),None,0.008)
    activate(('gastrocnemius&right','medial head of gastrocnemius right','lateral head of gastrocnemius right','soleus&right'),('long head of biceps femoris right','semitendinosus right','semimembranosus right'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('sg_l0',67)+OPT.get('sg_l1',5)*e),'X'); move('pelvis',(0,Y0,0.8)); rot('spine2',R(OPT.get('sg_c',12)),'X'); rot('chest',R(6),'X'); rot('neck',R(-14),'X'); upd(); A=Vector((-0.10,YS,SH+0.068)); hp=PB['thighR'].head.copy(); L=(PB['thighR'].bone.length+PB['shinR'].bone.length)*0.997
        hy=Y0+OPT.get('sg_h',0.13); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,hy-hp.y,A.z+math.sqrt(L*L-(hy-A.y)**2-(hp.x-A.x)**2)-hp.z))); upd(); hp=PB['thighR'].head.copy(); d=(A-hp).normalized(); aim('thighR',d); aim('shinR',d); f=R(OPT.get('sg_f0',72)+OPT.get('sg_f1',26)*e); up=(Vector((0,-1,0))-d*Vector((0,-1,0)).dot(d)).normalized()
        fo=(d*math.cos(f)+up*math.sin(f)).normalized(); fo=Vector((-0.03,-math.cos(R(OPT.get('sg_t0',46)+OPT.get('sg_t1',22)*e)),math.sin(R(OPT.get('sg_t0',46)+OPT.get('sg_t1',22)*e)))).normalized(); aim('footR',fo); aim('toeR',(fo+Vector((0,0.25*e,0.15*e))).normalized()); upd()
        leg('L',1,(0.12,Y0+0.06,0.068),(0.1,-1,0.1),(0.06,-0.93,-0.36)); t=PB['toeR'].head.lerp(PB['toeR'].tail,0.75); sR=PB['upperR'].head.copy(); so=Vector((0,-fo.z,fo.y)); so=so if so.y<0 else -so
        W=t-fo*OPT.get('sg_wx',-0.055)+so*OPT.get('sg_ws',0.005)+Vector((0,OPT.get('sg_wy',0.035),0)); hd=(so*0.9-fo*0.35+Vector((0,0,-0.1))).normalized(); arm('R',-1,W,(-1.0,0.5,0.0),tuple(-fo),curl=(0.55,0.70,0.45),grab=False,bar=(1,0,0)); _orient('R',hd,-fo)
        kn=PB['shinL'].head.copy(); hL=PB['thighL'].head.copy(); u=(kn-hL).normalized(); nz=(Vector((0,-1,0.2))-u*u.dot(Vector((0,-1,0.2)))).normalized(); c=hL.lerp(kn,0.72)+nz*0.082+Vector((0.02,0,0)); hh=(u*0.75+Vector((-0.55,0,0))).normalized(); _flat_palm('L',1,c-hh*0.06+nz*0.03,hh,-nz,lambda q,c=c:(q-c).dot(nz)-0.022,(1.0,0.6,0.2),(0,0.3,-1),bar=tuple(hh.cross(nz)))
        if OPT.get('sgdbg'): print('SG %.2f'%p,'reach %.3f'%(W-sR).length,'miss %.3f'%(W-PB['handR'].head).length,'toe',tuple(round(v,3) for v in t),'sh',tuple(round(v,3) for v in sR))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sg_cam',((-2.65,Y0-1.35,1.15),(0.0,Y0-0.18,0.62),36))))

@ex
def dancers_stretch():
    # Dancers_Stretch: sitting, left leg straight, the bent right leg crossed over it; left hand on the right knee, right hand on the floor behind; turn the trunk to the right
    OPT.setdefault('pronfix',1); YH=Y0+0.28; floor_mat(YH-0.32,1.85)
    activate(('longissimus','iliocostalis','multifidus','quadratus lumborum'),('gluteus maximus&right','gluteus medius right','tensor fasciae latae right','piriformis right','external oblique&left'),through=ERECT)
    def pose(p):
        e=smooth(p); _sit(YH,3-3*e,2); w=OPT.get('dn_w0',6)+OPT.get('dn_w1',36)*e
        for b,k in (('spine1',0.24),('spine2',0.28),('spine3',0.28),('chest',0.20)): rot(b,R(-w*k),'Z')
        rot('neck',R(-w*0.35),'Z'); rot('head',R(-w*0.3),'Z'); hL=PB['thighL'].head.copy(); d=Vector((-0.02,-1,(0.095-hL.z)/0.80)).normalized(); aim('thighL',d); aim('shinL',d); aim('footL',(-0.02,-0.36,0.93))
        hR=PB['thighR'].head.copy(); leg('R',-1,(0.215,hR.y-OPT.get('dn_fy',0.36),0.081),(-0.02,-0.4,1.0),(0.10,-0.93,-0.36)); kn=PB['shinR'].head.copy(); n=Vector((OPT.get('dn_nx',0.45),OPT.get('dn_ny',0.30),-0.80)).normalized(); hd=Vector((-0.80,-0.45,-0.20)); hd=(hd-hd.dot(n)*n).normalized(); W=kn-n*OPT.get('dn_o',0.092)-hd*0.055+Vector((0,0,-0.01))
        arm('L',1,W,(0.6,-0.2,-0.6),tuple(n),curl=(0.18,0.25,0.16),grab=False,bar=tuple(hd.cross(n)),via=(0,-1,0)); _orient('L',hd,n); a=R(w); sR=PB['upperR'].head.copy()
        G=Vector((OPT.get('dn_gx',-0.27),YH+OPT.get('dn_gy',0.20),OPT.get('dn_gz',0.178))); hr=Vector((-0.15,0.22,-1)).normalized(); arm('R',-1,G,(-0.3,1.0,0.2),(0,1,0),curl=(0.20,0.25,0.15),grab=False,bar=(1,0,0)); _orient('R',hr,Vector((0.05,-1,-0.2)))      # fingertips on the floor: with a straight arm the palm does not reach
        if OPT.get('dndbg'): print('DN %.2f'%p,'missL %.3f'%(W-PB['handL'].head).length,'reachR %.3f'%(PB['handR'].head-sR).length,'zR %.3f'%PB['handR'].head.z,'knee',tuple(round(v,3) for v in kn))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('dn_cam',((-1.85,YH-2.05,1.25),(0.0,YH-0.22,0.40),40))))

@ex
def olympic_squat():
    # Olympic_Squat: bar high on the traps, hip-width stance; the knees travel forward and the trunk stays upright, down as deep as it goes, then up
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','soleus','long head of biceps femoris','longissimus','iliocostalis'),through=ERECT); bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.02+OPT.get('os_dy',0.13)*e,0.82-OPT.get('os_dz',0.43)*e)); rot('pelvis',R(3+OPT.get('os_l',21)*e),'X'); rot('neck',R(-9*e),'X'); rot('head',R(-4*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): an_=(sgn*0.16,Y0-0.04,0.068); leg(s,sgn,an_,knee_over_toes(s,sgn,an_,24),(sgn*0.34,-0.87,-0.36))
        Tc=tf('chest'); c=Tc@Vector((0,0.040,1.415)); g={}; ax=(Tc.to_3x3()@Vector((1,0,0))).normalized()
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(sgn*-10),'Z'); g[s]=arm(s,sgn,c+ax*sgn*0.40,Tc.to_3x3()@Vector((sgn*0.6,0.5,-1.0)),Tc.to_3x3()@Vector((0,-1,0.6)),sq=0.0,bar=ax,curl=CURL_RING,roll=OPT.get('sqroll',-35))
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('os_cam',((2.65,Y0-1.75,1.25),(0.0,Y0+0.02,0.86),35))))

SEAT=0.445
def _seat_chair(yb):
    """plain chair under the athlete, facing -Y, the back rest at y=yb"""
    W=mat('wood',(0.42,0.27,0.15),0.6); H=0.90
    for x in (-0.20,0.20): box('chb',(x,yb,H/2),(0.035,0.035,H),W); box('chf',(x,yb-0.40,(SEAT-0.03)/2),(0.035,0.035,SEAT-0.03),W)
    box('chs',(0,yb-0.20,SEAT-0.015),(0.44,0.45,0.03),W); box('cht',(0,yb,H-0.05),(0.368,0.022,0.10),W); box('chm',(0,yb,0.68),(0.368,0.018,0.06),W)

def _sit_chair(YH,lean,c):
    _sit(YH,lean,c,z=SEAT+0.155)

@ex
def chair_lower_back_stretch():
    # Chair_Lower_Back_Stretch: sitting on a chair, the left arm over the head, the right hand holding the seat; bend to the right side
    OPT.setdefault('pronfix',1); YH=Y0+0.10; _seat_chair(YH+0.21)
    activate(('latissimus dorsi left',),('quadratus lumborum left','external oblique&left','iliocostalis','teres major left','intercostal'))
    def pose(p):
        e=smooth(p); _sit_chair(YH,-2,2); b=R(OPT.get('cl_b',34))*e
        for bn,k in (('spine1',0.26),('spine2',0.30),('spine3',0.26),('chest',0.18)): rot(bn,-b*k,'Y')
        rot('neck',-b*0.25,'Y'); _clav('L',1,0,22); _clav('R',-1,0,-6*(1-e))
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.15,h.y-0.44,0.076),(sgn*0.15,-1,0.6),(sgn*0.08,-0.93,-0.36))
        Tc=tf('chest').to_3x3(); sL=PB['upperL'].head.copy(); u=(Tc@Vector((-0.16-0.16*e,-0.10,1.0))).normalized(); W=sL+u*0.485; n=(Tc@Vector((-0.75,-0.15,-0.5))).normalized(); arm('L',1,W,tuple(Tc@Vector((1.0,-0.25,0.2))),tuple(Tc@Vector((-1,0,0))),curl=FLAT,grab=False,via=tuple(Tc@Vector((0.6,-1,0)))); hd=(u+Tc@Vector((-0.45*e-0.1,0,0))).normalized(); _orient('L',hd,Tc@Vector((-1,-0.1,-0.2)))
        G=Vector((-0.232,YH-0.06,SEAT-0.012)); W2=G+Vector((-0.020,0.0,0.115)); arm('R',-1,W2,(-1.0,0.7,0.2),(1,0,0),curl=(0.35,0.75,0.55),grab=False); _orient('R',Vector((0.12,-0.05,-1)).normalized(),Vector((1,0,0)))
        if OPT.get('cldbg'): print('CL %.2f'%p,'missL %.3f'%(W-PB['handL'].head).length,'missR %.3f'%(W2-PB['handR'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cl_cam',((1.15,YH-3.05,1.45),(-0.04,YH-0.12,0.80),33))))

@ex
def chair_leg_extended_stretch():
    # Chair_Leg_Extended_Stretch: sitting tall on a chair holding the sides of the seat, the left leg straight in front with the toes pulled up; move it outward as far as it
    # goes and back
    OPT.setdefault('pronfix',1); YH=Y0+0.24; _seat_chair(YH+0.21)
    activate(('long head of biceps femoris left','semitendinosus left','semimembranosus left'),('adductor longus left','adductor magnus&left','gracilis left','gluteus medius left','rectus femoris&left'))
    def pose(p):
        e=smooth(p); _sit_chair(YH,-3,2); hR=PB['thighR'].head.copy(); leg('R',-1,(-0.13,hR.y-0.44,0.076),(-0.15,-1,0.6),(-0.08,-0.93,-0.36)); a=R(OPT.get('ce_a0',2)+OPT.get('ce_a1',46)*e); d=Vector((math.sin(a),-math.cos(a),OPT.get('ce_z',-0.02))).normalized(); aim('thighL',d); aim('shinL',d); aim('footL',Vector((0,0,1))*0.96+d*0.20)
        for sgn,s in ((1,'L'),(-1,'R')): W=Vector((sgn*0.252,YH-0.02+(0.05 if s=='L' else 0.0),SEAT+0.103)); arm(s,sgn,W,(sgn*0.6,1.0,0.1),(-sgn,0,0),curl=(0.35,0.75,0.55),grab=False); _orient(s,Vector((-sgn*0.12,-0.05,-1)).normalized(),Vector((-sgn,0,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ce_cam',((1.55,YH-2.95,1.45),(0.10,YH-0.28,0.66),38))))

@ex
def kneeling_forearm_stretch():
    # Kneeling_Forearm_Stretch: kneeling, palms flat on the mat with the fingers pointing back to the knees; lean back with the palms flat until the forearms stretch
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10,1.60); KY=Y0+0.24
    activate(('flexor carpi','flexor digitorum superficialis','palmaris longus','flexor digitorum profundus'),('pronator teres','biceps brachii','brachialis')); HY=KY-OPT.get('kf_h',0.36)
    def pose(p):
        e=smooth(p); reset(); a=R(OPT.get('kf_a0',4)+OPT.get('kf_a1',26)*e); L1=PB['thighL'].bone.length; W=Vector((0.17,HY+OPT.get('kf_wy',0.0),OPT.get('kf_wz',0.06)))
        def trunk(b):      # torso pitch; the shoulder-wrist distance falls as the torso leans further down
            reset(); rot('pelvis',b,'X'); move('pelvis',(0,KY,0.5)); rot('neck',R(-16),'X'); upd(); hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY+L1*math.sin(a)-hm.y,0.062+L1*math.cos(a)-hm.z))); upd(); return (PB['upperL'].head-W).length
        _bisect(trunk,R(55),R(108),OPT.get('kf_L',0.503)); upd()
        for sgn,s in ((1,'L'),(-1,'R')): _kneel_shin(s,sgn,sgn*0.11,KY)
        for sgn,s in ((1,'L'),(-1,'R')): _palms_mat(s,sgn,(sgn*0.17,HY,0.06),(sgn*0.10,1,0),pole=(0.5,0.9,0.1)) if not OPT.get('kf_alt') else None
        if OPT.get('kfdbg'): print('KF %.2f'%p,'reach %.3f'%(PB['handL'].head-PB['upperL'].head).length,'z %.3f'%PB['handL'].head.z,'y %.3f'%(PB['handL'].head.y-HY),'sh',tuple(round(v,3) for v in PB['upperL'].head))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('kf_cam',((2.45,Y0-1.25,0.95),(0.0,Y0+0.08,0.38),37))))

@ex
def intermediate_groin_stretch():
    # Intermediate_Groin_Stretch: on the back with a band round the left foot, the straight leg swung out to the side; pull gently on the band to take it further
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15); st=_tube('igst',0.008,BANDM)
    activate(('adductor longus left','adductor magnus&left','adductor brevis left','gracilis left','pectineus left'),('semitendinosus left','semimembranosus left','long head of biceps femoris left'))
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); hR=PB['thighR'].head.copy(); d=Vector((-0.10,-1,(0.095-hR.z)/0.80)).normalized(); aim('thighR',d); aim('shinR',d); aim('footR',(-0.10,-0.42,0.90))
        a=R(OPT.get('ig_a0',28)+OPT.get('ig_a1',38)*e); el=OPT.get('ig_z0',0.42)+OPT.get('ig_z1',0.06)*e; d=Vector((math.sin(a),-math.cos(a),el)).normalized(); up=(Vector((0,0.25,1))-d*Vector((0,0.25,1)).dot(d)).normalized(); fo=(up*0.97+d*0.10).normalized(); aim('thighL',d); aim('shinL',d); aim('footL',fo); aim('toeL',fo); upd(); bl=PB['toeL'].head+d*0.034
        sL=PB['upperL'].head.copy(); v=(bl-sL).normalized(); gp=sL+v*(OPT.get('ig_r0',0.44)-OPT.get('ig_r1',0.14)*e)+Vector((0.0,0,0.03)); g=arm('L',1,gp,(0.9,0.3,-0.8),(0,0,-1),bar=tuple(v),sq=0.03); sR=PB['upperR'].head.copy(); arm('R',-1,(sR.x-0.20,sR.y-0.44,0.045),(-0.6,0.3,0.6),(0,0,-1),curl=FLAT,grab=False); flat_hand('R',(-0.25,-1,0))
        return dict(g=g,bl=bl,d=d,fo=fo)
    def update(st_,p):
        g=st_['g']; bl=st_['bl']; d=st_['d']; fo=st_['fo']; X=d.cross(fo).normalized(); v=(bl-g).normalized(); s_=0.052; _set_tube(st,[g-v*0.10,g+v*0.02+X*0.004,bl+X*s_-d*0.02,bl+X*0.040+d*0.006,bl-X*0.040+d*0.006,bl-X*s_-d*0.02,g+v*0.02-X*0.004,g-v*0.09-X*0.006],rnd=0.03)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('ig_cam',((-0.75,YH-2.35,2.05),(0.16,YH-0.02,0.20),40))))
