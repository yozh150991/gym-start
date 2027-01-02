# batch 60: push press from behind the neck, two-kettlebell jerk, power jerk, bent press, spider crawl in place, camel stretch, quad stretches (all fours, side lying,
# rear foot on a bench), side wrist pull

def _keys(K,t):
    """piecewise smooth interpolation through (time, value) keys"""
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return x+(y-x)*smooth((t-a)/(b-a))
    return K[-1][1]

@ex
def push_press_behind_the_neck():
    # Push_Press_-_Behind_the_Neck: bar on the back of the shoulders; short dip of the knees, drive with the legs and press the bar overhead behind the head, lower it back
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); bb=barbell(0.20,1.05,1); GX=OPT.get('bn_gx',0.46); OPT.setdefault('hinge',1)
    activate(('clavicular part of&deltoid','acromial part of&deltoid','triceps brachii'),('rectus femoris','vastus','gluteus maximus','gastrocnemius','descending part of&trapezius','serratus anterior'))
    def pose(p):
        dip=math.sin(math.pi*min(1.0,p/0.45)) if p<0.45 else 0.0; reset(); move('pelvis',(0,Y0+0.01+0.01*dip,ZH-0.004-0.085*dip)); stand_legs(wx=0.15); rot('neck',R(12),'X'); rot('head',R(-6),'X'); k=smooth(max(0.0,min(1.0,(p-0.20)/0.80)))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(sgn*-10*(1-k)),'Z'); rot('clav'+s,R(-sgn*12*k),'Y')
        upd(); Tc=tf('chest'); c0=Tc@Vector((0,0.058,1.392)); sm=_shmid(); dx=GX-0.18; c1=Vector((0,sm.y+0.03,sm.z+math.sqrt(0.565**2-dx*dx))); c=c0.lerp(c1,k)+Vector((0,OPT.get('bn_b',0.115)*math.sin(math.pi*min(1.0,k*1.15)) if k<0.87 else 0.0,0)); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*GX,0,0)),Vector((sgn*1.0,OPT.get('bn_py',0.25),-0.7)).lerp(Vector((sgn*1.0,0.3,-0.5)),k),Vector((0,-1,0.6)).lerp(Vector((0,-0.7,0.7)),k),bar=(1,0,0),sq=0.03)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('bn_cam',((2.35,Y0-2.65,1.55),(0.0,Y0,1.08),34))))

@ex
def double_kettlebell_jerk():
    # Double_Kettlebell_Jerk: two bells in the rack; dip, drive, punch both up while sinking a little under them, stand up, hold, lower to the rack (cycle1, 96 frames)
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); kbs={s:kettlebell(0.075) for s in 'LR'}
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('triceps brachii','rectus femoris','vastus','gastrocnemius','soleus','descending part of&trapezius'))
    DZ=[(0.0,0.0),(0.06,0.0),(0.20,-0.10),(0.32,0.0),(0.42,-0.075),(0.58,0.0),(1.0,0.0)]; AK=[(0.0,0.0),(0.24,0.0),(0.42,1.0),(0.70,1.0),(0.95,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; k=_keys(AK,t); reset(); move('pelvis',(0,Y0+0.01,ZH+_keys(DZ,t))); spine(2)
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.02,0.074),(sgn*0.25,-1.0,0.15),(sgn*0.10,-0.93,-0.36))
        T3=tf('chest').to_3x3(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); w=_kb_rack(sgn,s,sh,T3).lerp(sh+Vector((sgn*0.06,0.02,0.565)),k); pd=(T3@Vector((-sgn,0,0))).lerp(Vector((-sgn*0.2,-1,0)),k); g[s]=arm(s,sgn,w,(T3@Vector((sgn*0.25,-0.3,-1.0))).lerp(Vector((sgn*1.0,0.2,0.0)),k),pd,sq=0.03)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kbs),cam=tuple(OPT.get('dj_cam',((2.40,Y0-2.30,1.45),(0.0,Y0+0.0,1.08),33))))

@ex
def power_jerk():
    # Power_Jerk: bar on the front of the shoulders; dip, drive onto the toes, push the bar up while dropping into a quarter squat under it, stand up, hold, lower (cycle1, 96 frames)
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); bb=barbell(0.225,1.05,1)
    activate(('rectus femoris','vastus'),('gluteus maximus','gastrocnemius','soleus','clavicular part of&deltoid','acromial part of&deltoid','triceps brachii','long head of biceps femoris','rectus abdominis'))
    DZ=[(0.0,0.0),(0.06,0.0),(0.20,-0.105),(0.31,0.045),(0.42,-0.165),(0.47,-0.165),(0.62,0.0),(1.0,0.0)]; AK=[(0.0,0.0),(0.25,0.0),(0.42,1.0),(0.72,1.0),(0.95,0.0),(1.0,0.0)]; TK=[(0.0,0.0),(0.22,0.0),(0.31,1.0),(0.39,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; k=_keys(AK,t); h=_keys(TK,t); dz=_keys(DZ,t); q=max(0.0,-dz-0.06)/0.105 if k>0.3 else 0.0; reset(); rot('pelvis',R(9*q),'X'); move('pelvis',(0,Y0+0.01+0.05*q,ZH-0.006+dz)); rot('spine3',R(-6*q),'X')
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*12*k),'Y')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.16,Y0-0.02-0.022*h,0.070+0.072*h),(sgn*0.38,-1.0,0.15),tuple(Vector((sgn*0.20,-0.92,-0.36)).lerp(Vector((sgn*0.10,-0.62,-0.78)),h)))
        upd(); sm=_shmid(); P0=Vector((0,sm.y-0.17,sm.z+0.10)); P1=Vector((0,sm.y-0.19,sm.z+0.38)); P2=Vector((0,sm.y-0.005,sm.z+0.560)); c=P0*(1-k)**2+P1*2*k*(1-k)+P2*k*k; rot('neck',R(10*math.sin(math.pi*min(1,k*1.4))),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,c+Vector((sgn*0.27,0,0)),Vector((sgn*0.45,-1.0,-0.7)).lerp(Vector((sgn*1.0,0.1,-0.3)),k),(0,-1,0.3),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('pj_cam',((2.35,Y0-2.75,1.45),(0.0,Y0,1.06),33))))

@ex
def bent_press():
    # Bent_Press: bell at the right shoulder; lean away to the left with the eyes on the bell, the free hand going down the left leg, while the right arm straightens upright
    OPT.setdefault('hinge',1); OPT.setdefault('pronfix',1); kb={'R':kettlebell(0.075)}
    activate(('external oblique','rectus abdominis'),('gluteus medius','long head of biceps femoris','quadratus lumborum','acromial part of&deltoid&right','clavicular part of&deltoid&right','triceps brachii&right'),through=ERECT)
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(-0.09*e,Y0+0.02,ZH-0.03-0.06*e)); rot('pelvis',R(34*e),'X'); rot('pelvis',R(16*e),(0,1,0))
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(56*e/4),(0,1,0))
        for b in ('spine3','chest'): rot(b,R(-12*e),(PB[b].tail-PB[b].head).normalized())
        rot('neck',R(-24*e),(0,1,0)); rot('head',R(-14*e),'X'); leg('L',1,(0.24,Y0-0.06,0.076),(0.6,-1,0.1),(0.55,-0.78,-0.32)); leg('R',-1,(-0.22,Y0+0.0,0.068),(-0.25,-1,0.1),(-0.08,-0.93,-0.36)); g={}; sh=PB['upperR'].head.copy(); T3=tf('chest').to_3x3(); k=smooth(max(0.0,(p-0.12)/0.88))
        rk=sh+Vector((OPT.get('bp_rx',-0.03),-0.17,0.05)); w=rk.lerp(sh+Vector((0,0,0.56)),k)+Vector((-0.05*math.sin(math.pi*k),0,0)); g['R']=arm('R',-1,w,Vector((-0.45,-0.2,-1.0)).lerp(Vector((-1.0,0.3,0.0)),k),Vector((1,-0.25,0)).lerp(Vector((0.2,-1,0)),k),sq=0.03)
        thL=PB['thighL']; kn=PB['shinL'].head.copy(); hp=thL.head.lerp(kn,0.45).lerp(kn.lerp(PB['shinL'].tail,0.30),e); arm('L',1,hp+Vector((0.04+0.05*(1-e),-0.15+0.015*e,0.0)),(0.6,0.4,-0.2),(0,1,0),curl=FLAT,grab=False); flat_hand('L',(0.05,-0.15,-1))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=_kb_upd(kb),cam=tuple(OPT.get('bp_cam',((0.85,Y0-3.05,1.30),(0.05,Y0-0.05,0.96),32))))

@ex
def spider_crawl():
    # Spider_Crawl: low push-up position on bent arms; one foot leaves the floor, the leg turns out and the knee comes to the elbow, back, then the other leg (cyclic, 'cycle2')
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10,2.0); TY=Y0+0.62; C_={}
    activate(('rectus abdominis','external oblique','iliacus','psoas'),('sternocostal head of pectoralis major','triceps brachii','clavicular part of&deltoid','rectus femoris','serratus anterior'))
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-16),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,0.046-toe.z))); return _shmid().z
    def pose(p):
        q=math.sin(2*math.pi*p); w=smooth(abs(q)); sg=1 if q>=0 else -1
        if 'HY' not in C_: _bisect(body,R(45),R(89),0.56); C_['HY']=_shmid().y+OPT.get('sc_hy',0.0)
        _bisect(body,R(45),R(89),OPT.get('sc_z',0.36)); s='L' if sg>0 else 'R'; piv=PB['chest'].head.copy()
        if w>0:
            fx=(PB['foot'+('R' if sg>0 else 'L')].head.copy()); d0=(PB['thigh'+s].tail-PB['thigh'+s].head).normalized(); d1=Vector((sg*0.93,-0.36,OPT.get('sc_tz',0.02))).normalized(); th=d0.angle(d1); ax=Vector((0,0,1)); a0=math.atan2(d0.x,d0.y); a1=math.atan2(d1.x,d1.y); a=a0+(a1-a0)*w; z=d0.z*(1-w)+d1.z*w+0.10*math.sin(math.pi*w); d=Vector((math.sin(a),math.cos(a),z)).normalized(); aim('thigh'+s,d)
            sh_=Vector((sg*OPT.get('sc_sx',0.15)*w,1,OPT.get('sc_su',0.10)*math.sin(math.pi*w)+0.02*w)).normalized(); sd=(d0.lerp(sh_,smooth(min(1.0,abs(q)*1.4)))).normalized(); hp=PB['thigh'+s].head.copy(); ank=hp+d*PB['thigh'+s].bone.length+sd*PB['shin'+s].bone.length; ft=Vector((0,-0.30,-0.95)).lerp((sd*0.80+Vector((sg*0.45,0,-0.35))).normalized(),min(1.0,w*1.6)).normalized(); leg(s,sg,tuple(ank),tuple(d),tuple(ft)); aim('toe'+s,Vector((0,-1,0.15)).lerp((sd*0.95+Vector((sg*0.20,0,-0.2))),min(1.0,w*1.6)).normalized());
            if OPT.get('scdbg'): print('SC %.2f'%p,s,'knee',tuple(round(v,3) for v in PB['shin'+s].head),'ank',tuple(round(v,3) for v in PB['foot'+s].head),'toe %.3f'%PB['toe'+s].tail.z,'elb',tuple(round(v,3) for v in PB['fore1'+s].head))
        for sgn,s_ in ((1,'L'),(-1,'R')): _flat_palm(s_,sgn,Vector((sgn*OPT.get('sc_hx',0.27),C_['HY'],0.06)),Vector((sgn*0.10,-1,0)).normalized(),Vector((0,0,-1)),lambda r_:r_.z-0.012-0.022,(sgn*0.75,1.0,0.5),(0,1,0),bar=(1,0,0))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sc_cam',((1.95,Y0-2.05,1.35),(0.0,Y0+0.08,0.24),39))))

@ex
def looking_at_ceiling():
    # Looking_At_Ceiling: kneeling with the hands on the heels; lift the hips up and forward, arch the back and take the head back to look at the ceiling
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.20,1.45); KY=Y0+0.02
    activate(('rectus femoris','vastus'),('iliacus','psoas','rectus abdominis','pectoralis major','clavicular part of&deltoid'))
    def pose(p):
        e=smooth(p); a=R(OPT.get('lc_a0',36)-OPT.get('lc_a1',28)*e)
        def trunk(b):      # pelvis tilt; the hands stay on the heels, so the shoulder-heel distance is the same in every frame
            reset(); rot('pelvis',b,'X'); move('pelvis',(0,KY,0.5))
            for b,k in (('spine1',0.8),('spine2',1.0),('spine3',1.2),('chest',0.9)): rot(b,R(OPT.get('lc_c0',3)-OPT.get('lc_c1',15)*e)*k,'X')
            rot('neck',R(-4-26*e),'X'); rot('head',R(-2-18*e),'X'); upd(); L1=PB['thighL'].bone.length; hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY+L1*math.sin(a)-hm.y,0.062+L1*math.cos(a)-hm.z))); upd()
            for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,Vector((sgn*0.11,KY,0.062))-PB['thigh'+s].head); aim('shin'+s,(0,1,OPT.get('lc_sh',0.345))); aim('foot'+s,(0,-0.12,-1)); aim('toe'+s,(0,-1,0.0)); _clav(s,sgn,16,-4)
            upd(); return (PB['upperR'].head-PB['footR'].head-Vector((-0.030,OPT.get('lc_wy',0.0),OPT.get('lc_wz',0.095)))).length
        _bisect(trunk,R(-75),R(30),OPT.get('lc_L',0.492)); upd()
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['foot'+s].head.copy(); W=h+Vector((sgn*0.030,OPT.get('lc_wy',0.0),OPT.get('lc_wz',0.095))); arm(s,sgn,W,(sgn*0.7,1.0,0.2),(0,0.1,-1),curl=(0.35,0.55,0.35),grab=False,via=(sgn*0.4,0.6,-0.6)); _orient(s,Vector((sgn*0.05,0.75,-0.60)).normalized(),Vector((0,-0.5,-0.85)))
        if OPT.get('lcdbg'): print('LC %.2f'%p,'pel %.0f'%math.degrees(math.asin(max(-1,min(1,(PB['pelvis'].tail-PB['pelvis'].head).normalized().y)))),'reach %.3f'%(W-PB['upperR'].head).length,'miss %.3f'%(W-PB['handR'].head).length,'sh',tuple(round(v,3) for v in PB['upperR'].head),'heel',tuple(round(v,3) for v in h),'toe',tuple(round(v,3) for v in PB['toeR'].tail))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lc_cam',((2.55,Y0-1.05,0.95),(0.0,Y0+0.20,0.52),35))))

@ex
def chair_upper_body_stretch():
    # Chair_Upper_Body_Stretch: sitting on the edge of a chair, the hands holding the back rest behind; arms straight, back flat, lean the trunk forward
    OPT.setdefault('pronfix',1); YH=Y0+0.02; YB=YH+OPT.get('cu_yb',0.40); _seat_chair(YB); H=0.90
    activate(('clavicular part of&deltoid','acromial part of&deltoid'),('biceps brachii','pectoralis major','coracobrachialis','brachialis'))
    def pose(p):
        e=smooth(p); _sit_chair(YH,OPT.get('cu_l0',-6)+OPT.get('cu_l1',24)*e,1-3*e); rot('neck',R(-10*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.14,h.y-0.42,0.076),(sgn*0.15,-1,0.6),(sgn*0.08,-0.93,-0.36)); _clav(s,sgn,8+16*e,0)
        for sgn,s in ((1,'L'),(-1,'R')): W=Vector((sgn*0.232,YB-0.01,OPT.get('cu_z',0.745)+0.02)); dr=(W-PB['upper'+s].head).normalized(); hd=(dr+Vector((0,0.3,-0.35))).normalized(); W=W-hd*0.06; arm(s,sgn,W,(sgn*0.7,0.2,0.9),(-sgn,0,0),curl=(0.55,0.75,0.5),grab=False); _orient(s,hd,Vector((-sgn,0,0)))
        if OPT.get('cudbg'): print('CU %.2f'%p,'reach %.3f miss %.3f'%((W-PB['upperR'].head).length,(W-PB['handR'].head).length))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cu_cam',((2.55,YH-1.45,1.45),(0.0,YH-0.05,0.72),35))))

@ex
def on_your_side_quad_stretch():
    # On_Your_Side_Quad_Stretch: lying on the right side, the right knee bent in front, the left foot held behind by the left hand; push the left hip forward and the foot into the hand
    OPT.setdefault('pronfix',1); YH=Y0+0.05; PZ=OPT.get('oq_z',0.185); floor_mat(YH-0.02,2.1)
    activate(('rectus femoris&left','vastus&left'),('iliacus&left','psoas&left','sartorius left','tensor fasciae latae left'))
    def pose(p):
        e=smooth(p); _on_side(YH,PZ); rot('spine2',R(OPT.get('oq_s',6)),'X'); rot('spine3',R(OPT.get('oq_s',6)),'X'); rot('neck',R(-8),'X'); hR=PB['thighR'].head.copy(); d=Vector((-0.96,-0.26,(0.092-hR.z)/0.42)).normalized(); aim('thighR',d); aim('shinR',Vector((0.10,-1.0,-0.02))); aim('footR',Vector((-0.80,-0.55,0.0)))
        a=R(OPT.get('oq_a0',14)+OPT.get('oq_a1',20)*e); d=Vector((math.sin(a),-math.cos(a),0.02)).normalized(); aim('thighL',d); k=R(OPT.get('oq_k',146)); r=(Vector((1,0,0))-d*d.x).normalized(); sd=(d*math.cos(k)+r*math.sin(k)); aim('shinL',sd); fr=(d*math.sin(k)-r*math.cos(k)); aim('footL',(sd*0.92+fr*0.40).normalized()); aim('toeL',(sd*0.92+fr*0.35).normalized()); upd(); _clav('L',1,16,0)
        f=(PB['toeL'].head-PB['footL'].head).normalized(); top=(PB['footL'].head-PB['shinL'].head).normalized(); top=(top-f*top.dot(f)).normalized(); c=PB['footL'].head.lerp(PB['toeL'].head,OPT.get('oq_l',0.12))+top*0.055; n=-top; hd=Vector((0,0,-1)); hd=(hd-n*hd.dot(n)+f*0.1).normalized(); W=c-hd*0.075; arm('L',1,W,(0.6,-0.1,0.9),tuple(n),curl=(0.45,0.60,0.40),grab=False,bar=tuple(hd.cross(n)),via=(0.6,-0.4,0.8)); _orient('L',hd,n)
        if OPT.get('hfdbg'): print('OQ %.2f miss %.3f reach %.3f'%(p,(W-PB['handL'].head).length,(W-PB['upperL'].head).length),'W',tuple(round(v,3) for v in W),'sh',tuple(round(v,3) for v in PB['upperL'].head))
        sR=PB['upperR'].head.copy(); arm('R',-1,(sR.x-0.34,sR.y+0.22,0.045),(-0.3,-1.0,0.1),(0,0,-1),curl=FLAT,grab=False); flat_hand('R',(-0.8,0.5,0)); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('oq_cam',((-1.55,YH-2.15,1.55),(0.0,YH-0.02,0.20),39))))

@ex
def standing_elevated_quad_stretch():
    # Standing_Elevated_Quad_Stretch: standing with the back to a bench, the top of the left foot on it, the supporting knee soft; tuck the hips and sink until the front of
    # the left thigh stretches
    OPT.setdefault('pronfix',1); BH=0.42; BY=Y0+OPT.get('eq_by',0.62); box('bseat',(0.05,BY,BH-0.035),(0.95,0.30,0.07),PAD,None,0.012)
    for x in (-0.33,0.43): box('bleg',(x,BY,(BH-0.07)/2),(0.05,0.22,BH-0.07),STEEL)
    activate(('rectus femoris&left','vastus&left'),('iliacus&left','psoas&left','sartorius left','tensor fasciae latae left'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(4-9*e),'X'); rot('spine2',R(4*e-3),'X'); move('pelvis',(0,Y0+0.015+OPT.get('eq_y',0.05)*e,ZH-0.045-OPT.get('eq_z',0.13)*e)); upd(); leg('R',-1,(-0.095,Y0-0.03,0.068),(-0.12,-1,0.1),(-0.08,-0.93,-0.36)); A=Vector((0.115,BY-0.10,BH+OPT.get('eq_a',0.075))); leg('L',1,tuple(A),(0.05,-1,-0.6),(0.0,0.95,-0.30)); aim('toeL',(0,1,-0.08))
        _waist_hand('L',1); _waist_hand('R',-1); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('eq_cam',((2.85,Y0-1.35,1.25),(0.03,Y0+0.18,0.82),36))))

@ex
def side_wrist_pull():
    # Side_Wrist_Pull: the left arm crosses the body, the right hand holds its wrist at hip height; straighten, pull and lift it to shoulder height
    OPT.setdefault('pronfix',1)
    activate(('scapular spinal part of deltoid left','acromial part of&deltoid left'),('extensor digitorum left','extensor carpi','latissimus dorsi left','teres major left','infraspinatus left','rhomboid','transverse part of&trapezius left'))
    def pose(p):
        e=smooth(p); _tall(dz=0.02); tw=R(-10*e); rot('spine2',tw*0.5,'Z'); rot('spine3',tw*0.5,'Z'); _clav('L',1,-6-12*e,2*e); upd(); sL=PB['upperL'].head.copy(); sR=PB['upperR'].head.copy(); el=R(OPT.get('sw_z0',-44)+OPT.get('sw_z1',38)*e); az=R(OPT.get('sw_a0',34)+OPT.get('sw_a1',20)*e); u=Vector((-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); W=sL+u*(OPT.get('sw_r0',0.52)+OPT.get('sw_r1',-0.01)*e)
        arm('L',1,W,(0.9,-0.1,-0.6),(0,0.4,-1),curl=(0.25,0.35,0.25),grab=False,via=(0,-1,0)); fd=(PB['handL'].head-PB['fore1L'].head).normalized(); _orient('L',fd,Vector((-0.1,0.5,-1))); c=PB['handL'].head-fd*0.045
        hd=Vector((0.25,-0.9,0.1)); pr=Vector((-1.0,0.25,-0.8))      # the right hand comes from below and behind and holds the wrist from underneath: it stays in line with its own forearm (two passes), the fingers close over the front of the wrist
        for _ in range(3):
            hd=(hd-fd*hd.dot(fd)).normalized(); n=fd.cross(hd).normalized(); V=c-n*OPT.get('sw_gr',0.047)-hd*OPT.get('sw_gb',0.072); arm('R',-1,V,tuple(pr),tuple(n),curl=(0.6,0.7,0.4),grab=False,bar=tuple(fd)); upd(); hd=(PB['handR'].head-PB['fore1R'].head).normalized()
        hd=(hd-fd*hd.dot(fd)).normalized(); n=fd.cross(hd).normalized(); _orient('R',hd,n); _hook('R',tuple(OPT.get('sw_h',(0.55,0.75,0.55)))); _hook('L',(0.25,0.35,0.25))
        if OPT.get('swdbg'): print('SW %.2f'%p,'missL %.3f missR %.3f'%((W-PB['handL'].head).length,(V-PB['handR'].head).length),'W',tuple(round(v,3) for v in W))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sw_cam',((0.95,Y0-2.55,1.55),(0.0,Y0-0.10,1.16),41))))
