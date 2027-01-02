# batch 61: muscle snatch, rocky pull-up, one-handed hang, side lying groin stretch, half locust, side lying floor stretch, upper back leg grab, round the world shoulder
# stretch, calf stretch with the elbows on a wall, chest stretch on a ball

@ex
def muscle_snatch():
    # Muscle_Snatch: from the hang at mid thigh with a wide grip; extend the hips and knees, the bar goes up close to the body, the elbows turn under it and press it overhead
    # without rebending the knees
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); OPT.setdefault('hinge',1); GX=OPT.get('ms_gx',0.50); bb=barbell(0.225,1.05,1)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('rectus femoris','vastus','clavicular part of&deltoid','acromial part of&deltoid','triceps brachii','descending part of&trapezius','longissimus'),through=ERECT)
    def pose(p):
        a=smooth(min(1.0,p/0.42)); k=smooth(max(0.0,min(1.0,(p-0.24)/0.76))); h=math.sin(math.pi*min(1.0,max(0.0,(p-0.22)/0.40))); reset(); lean=OPT.get('ms_l',40)*(1-a); rise=0.050*h
        rot('pelvis',R(lean),'X'); move('pelvis',(0,Y0+0.01+0.13*(1-a),0.735+0.080*a+rise)); rot('neck',R(-lean*0.55),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03-0.35*rise,0.068+rise*1.5),(sgn*0.25,-1,0.05),tuple(Vector((sgn*0.12,-0.93,-0.36)).lerp(Vector((sgn*0.05,-0.62,-0.78)),h)))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*(14*math.sin(math.pi*min(1,k*1.2))+12*k)),'Y')
        upd(); sm=_shmid(); dx=GX-0.18; r=math.sqrt(0.580**2-dx*dx); low=_bar_down_legs(sm,r,sm.y-0.03); top=Vector((0,sm.y+0.02,sm.z+r-0.012)); z=low.z+(top.z-low.z)*k; w=(z-low.z)/(top.z-low.z+1e-9)
        y=low.y+(top.y-low.y)*w-OPT.get('ms_f',0.155)*math.sin(math.pi*min(1.0,w*1.02))**0.8 if w>0 else low.y; c=Vector((0,y,z)); u=(z-sm.z)/r; g={}      # u = bar height against the shoulders, -1 hanging, 1 overhead
        for sgn,s in ((1,'L'),(-1,'R')):
            pz=max(-1.0,min(1.0,-u*2.2+0.25)); g[s]=arm(s,sgn,c+Vector((sgn*GX,0,0)),(sgn*1.0,0.65*(1-abs(u))+0.15,pz*0.8),(0,1,0) if u<0.0 else (0,-1,0.2),bar=(1,0,0),sq=0.03)
        if OPT.get('msdbg'): print('MS %.2f'%p,'u %.2f'%u,'bar',tuple(round(v,3) for v in c),'reach %.3f'%(c+Vector((GX,0,0))-PB['upperL'].head).length,'el',tuple(round(v,3) for v in PB['fore1L'].head))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('ms_cam',((2.65,Y0-2.35,1.45),(0.0,Y0,1.05),31))))

@ex
def rocky_pull_ups():
    # Rocky_Pull-Ups_Pulldowns: wide overhand grip, the trunk leaning back about 30 deg with the chest out; pull up until the bar touches the upper chest, lower to straight arms
    BZ=2.30; _pullbar(BZ); GX=OPT.get('rp_gx',0.42); OPT.setdefault('pronfix',1); BY=Y0-0.02
    activate(('latissimus dorsi',),('biceps brachii','brachialis','rhomboid','teres major','scapular spinal part of deltoid','transverse part of&trapezius'))
    def pose(p):
        e=smooth(p); ln=OPT.get('rp_l0',18)+OPT.get('rp_l1',12)*e; dx=GX-0.18; hz=BZ-math.sqrt(0.585**2-dx*dx); tz=hz+(BZ-OPT.get('rp_top',0.035)-hz)*e; ty=BY+OPT.get('rp_y0',0.05)+OPT.get('rp_y1',0.115)*math.sin(math.pi/2*e)
        def at(pz):
            reset(); rot('pelvis',R(-ln),'X'); move('pelvis',(0,Y0,pz)); rot('spine3',R(-8),'X'); rot('neck',R(6-14*e),'X')
            for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.30,-1)); aim('shin'+s,(0,0.42,-1)); aim('foot'+s,(0,-0.40,-0.92)); rot('clav'+s,R(-sgn*(18-16*e)),'Y')
            return _shmid().z
        _bisect(at,0.6,2.2,tz); P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,ty-_shmid().y,0))); upd(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*GX,BY,BZ),(sgn*1.0,0.45,-0.6),(0,-1,0),bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('rp_cam',((-2.35,Y0+2.45,2.15),(0.0,Y0+0.02,1.58),38))))

@ex
def one_handed_hang():
    # One_Handed_Hang: one hand on a bar, the feet stay on the floor; let the knees go soft and the body sink so most of the weight hangs from that arm
    BZ=OPT.get('oh_bz',1.93); _pullbar(BZ); OPT.setdefault('pronfix',1); BY=Y0-0.02; GX=0.10
    activate(('latissimus dorsi left','teres major left'),('long head of triceps brachii left','biceps brachii left','external oblique left','serratus anterior left'))
    def pose(p):
        e=smooth(p); reset(); tl=OPT.get('oh_t',7)*e; tz=BZ-(OPT.get('oh_r0',0.545)+OPT.get('oh_r1',0.040)*e)
        def at(pz):
            reset(); rot('pelvis',R(-5*e),'X'); rot('pelvis',R(-tl),'Y'); move('pelvis',(-0.055*e,Y0+0.03*e,pz)); rot('spine2',R(tl*0.7),'Y'); rot('spine3',R(tl*0.3),'Y'); rot('neck',R(-3*e),'X'); _clav('L',1,0,14+20*e); _clav('R',-1,0,-4*e); upd(); return PB['upperL'].head.z
        _bisect(at,0.6,ZH+0.02,tz); P=PB['pelvis'].head.copy(); sh=PB['upperL'].head.copy(); move('pelvis',P+Vector((GX-0.03*(1-e)-sh.x,BY+0.02-sh.y,0))); upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12-0.03,Y0-0.02,0.068),(sgn*0.2,-1,0.1),(sgn*0.10,-0.93,-0.36))
        g={'L':arm('L',1,(GX,BY,BZ),(1.0,0.35,-0.2),(0,-1,0),bar=(1,0,0))}; sR=PB['upperR'].head.copy(); arm('R',-1,sR+Vector((-0.10,-0.02,-0.50)),(-0.6,1.0,0),(1,0,0),curl=(0.25,0.35,0.25),grab=False); _hook('R',(0.22,0.30,0.20))
        if OPT.get('ohdbg'): print('OH %.2f'%p,'sh',tuple(round(v,3) for v in PB['upperL'].head),'knee',round(math.degrees((PB['thighL'].tail-PB['thighL'].head).angle(PB['shinL'].tail-PB['shinL'].head))))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('oh_cam',((2.55,Y0-2.65,1.45),(0.0,Y0,1.10),32))))

@ex
def side_lying_groin_stretch():
    # Side_Lying_Groin_Stretch: on the right side, right knee bent in front, head on the right arm; the left hand holds the left leg behind the knee and draws it up toward the
    # left shoulder
    OPT.setdefault('pronfix',1); YH=Y0+0.05; PZ=OPT.get('sg_z',0.205); floor_mat(YH-0.02,2.1)
    activate(('adductor longus left','adductor magnus left','adductor brevis left','gracilis left','pectineus left'),('semitendinosus left','semimembranosus left','long head of biceps femoris left'))
    def pose(p):
        e=smooth(p); _on_side(YH,PZ); rot('spine2',R(6),'X'); rot('spine3',R(6),'X'); rot('neck',R(-8),'X'); hR=PB['thighR'].head.copy(); d=Vector((-0.80,-0.58,(0.092-hR.z)/0.42)).normalized(); aim('thighR',d); aim('shinR',Vector((0.42,-0.90,-0.02))); aim('footR',Vector((-0.75,-0.62,0.0)))
        a=R(OPT.get('sg_a0',106)+OPT.get('sg_a1',16)*e); d=Vector((-0.42+0.05*e,-math.cos(a),math.sin(a))).normalized(); hL=PB['thighL'].head.copy(); r=(Vector((0.25,-1.0,0.10))-d*Vector((0.25,-1.0,0.10)).dot(d)).normalized(); k=R(OPT.get('sg_k0',58)-OPT.get('sg_k1',10)*e); sd=(d*math.cos(k)+r*math.sin(k)).normalized()
        ank=hL+d*PB['thighL'].bone.length+sd*PB['shinL'].bone.length; f=(d*math.sin(k)-r*math.cos(k)); leg('L',1,tuple(ank),tuple(-r),tuple((f*0.90+sd*0.42).normalized())); upd(); _clav('L',1,-6,0)
        hp=PB['thighL'].head.copy(); kn=PB['shinL'].head.copy(); u=(kn-hp).normalized(); b=(r-u*r.dot(u)).normalized(); c=hp.lerp(kn,OPT.get('sg_t',0.50)); sd_=u.cross(b).normalized(); sd_=sd_ if sd_.x<0 else -sd_; n=(-b*OPT.get('sg_nb',0.30)-sd_*0.95).normalized(); hd=(b*1.0-u*OPT.get('sg_hu',0.25)); hd=(hd-n*hd.dot(n)).normalized(); W=c-n*OPT.get('sg_o',0.105)-hd*0.065
        arm('L',1,W,(-1.0,0.1,OPT.get('sg_pz',0.8)),tuple(n),grab=False,bar=tuple(hd.cross(n)),via=(-0.8,-0.4,0.3),hinge=OPT.get('sg_hi',0)); _orient('L',hd,n); _hook('L',(0.45,0.55,0.35))
        if OPT.get('sgdbg'): print('SG %.2f miss %.3f reach %.3f'%(p,(W-PB['handL'].head).length,(W-PB['upperL'].head).length),'knee',tuple(round(v,3) for v in kn),'ank',tuple(round(v,3) for v in PB['footL'].head))
        sR=PB['upperR'].head.copy(); arm('R',-1,(sR.x-0.05,sR.y+0.50,0.045),(-1.0,0.2,0.1),(0,0,-1),curl=FLAT,grab=False,via=(-0.5,0.8,0)); flat_hand('R',(-0.2,1.0,0)); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sg_cam',((-2.05,YH-1.95,1.35),(0.0,YH+0.05,0.38),38))))

@ex
def one_half_locust():
    # One_Half_Locust: face down, left hand under the left hip bone; the right hand holds the right foot behind; lift the foot and the shoulders together
    OPT.setdefault('pronfix',1); YH=Y0-0.45; floor_mat(YH+0.45,2.0)
    activate(('rectus femoris&right','vastus&right'),('iliacus&right','psoas&right','rectus abdominis','pectoralis major','clavicular part of&deltoid right','biceps brachii right'))
    def pose(p):
        e=smooth(p); _prone_lie(YH,OPT.get('lo_l0',14)+OPT.get('lo_l1',14)*e,-10-12*e); hp=PB['thighR'].head.copy(); a=R(OPT.get('lo_a0',24)+OPT.get('lo_a1',9)*e); d=Vector((-0.10,math.cos(a),math.sin(a))).normalized(); k=R(OPT.get('lo_k0',152)-OPT.get('lo_k1',6)*e); up=(Vector((0,0,1))-d*d.z).normalized(); sd=d*math.cos(k)+up*math.sin(k)
        ank=hp+d*PB['thighR'].bone.length+sd*PB['shinR'].bone.length; fr=(d*math.sin(k)-up*math.cos(k)); aim('thighR',d); aim('shinR',sd); aim('footR',(sd*0.95+fr*0.30).normalized()); aim('toeR',(sd*0.95+fr*0.25).normalized()); upd(); _clav('R',-1,24,6); f=(PB['toeR'].head-PB['footR'].head).normalized(); top=(PB['footR'].head-PB['shinR'].head).normalized(); top=fr*1.0; top=(top-f*top.dot(f)).normalized()
        c=PB['footR'].head.lerp(PB['toeR'].head,OPT.get('lo_l',0.42))-top*-0.050; n=-top; hd=Vector((1.0,0.0,0.0)); hd=(hd-n*hd.dot(n)-f*hd.dot(f)*0.6).normalized(); W=c-hd*0.075; arm('R',-1,W,(-0.7,-0.1,0.7),tuple(n),grab=False,bar=tuple(hd.cross(n)),via=(-0.6,0.7,0.2),hinge=1); _orient('R',hd,n); _hook('R',(0.80,0.95,0.60))
        if OPT.get('lodbg'): print('LO %.2f miss %.3f reach %.3f'%(p,(W-PB['handR'].head).length,(W-PB['upperR'].head).length),'W',tuple(round(v,3) for v in W),'sh',tuple(round(v,3) for v in PB['upperR'].head),'ank',tuple(round(v,3) for v in ank))
        sL=PB['upperL'].head.copy(); hL=PB['thighL'].head.copy(); arm('L',1,(hL.x+0.075,hL.y-0.10,0.050),(1.0,0.0,0.35),(0,0,-1),grab=False,curl=FLAT,via=(0.5,0.6,-0.2),hinge=1); flat_hand('L',(-0.45,1.0,0.0)); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lo_cam',((-2.35,YH-1.05,1.25),(0.0,YH+0.42,0.24),38))))

@ex
def side_lying_floor_stretch():
    # Side-Lying_Floor_Stretch: on the right side, right knee bent in front, the left leg straight with the foot on the floor behind; the left arm goes over the head and the right
    # hand gently pulls its wrist
    OPT.setdefault('pronfix',1); YH=Y0-0.10; PZ=OPT.get('sf_z',0.195); floor_mat(YH+0.10,2.4)
    activate(('latissimus dorsi left','teres major left'),('external oblique left','quadratus lumborum left','serratus anterior left','gluteus medius left'),through=('quadratus lumborum left',))
    def pose(p):
        e=smooth(p); _on_side(YH,PZ); b=OPT.get('sf_b',10)*(1-e); rot('spine2',R(6+b),'X'); rot('spine3',R(6),'X'); rot('neck',R(OPT.get('sf_n',-14)),'X'); hR=PB['thighR'].head.copy(); d=Vector((-0.86,-0.48,(0.092-hR.z)/0.42)).normalized(); aim('thighR',d); aim('shinR',Vector((0.35,-0.93,-0.02))); aim('footR',Vector((-0.75,-0.62,0.0)))
        hL=PB['thighL'].head.copy(); leg('L',1,(OPT.get('sf_fx',0.20),hL.y-0.775,0.085),(-1,0,0.3),(-0.70,-0.70,-0.05)); upd(); _clav('L',1,0,10+18*e); sL=PB['upperL'].head.copy(); q=R(OPT.get('sf_q0',-10)-OPT.get('sf_q1',20)*e); u=Vector((-0.20,math.cos(q),math.sin(q))).normalized(); W=sL+u*(OPT.get('sf_r0',0.43)+OPT.get('sf_r1',0.060)*e); arm('L',1,W,(-0.5,-0.1,1.0),(-0.5,0,-1),grab=False,via=(-0.4,0.2,1.0),hinge=1); fd=(PB['handL'].head-PB['fore1L'].head).normalized(); _orient('L',fd,Vector((-0.5,0,-1))); _hook('L',(0.20,0.28,0.20))
        c=PB['handL'].head-fd*OPT.get('sf_g',0.13); n=Vector((0.35,0.0,1.0)); n=(n-fd*n.dot(fd)).normalized(); hd=fd.cross(n).normalized(); hd=hd if hd.x>0 else -hd; V=c-n*0.052-hd*0.070; arm('R',-1,V,(-1.0,0.0,-0.7),tuple(n),grab=False,bar=tuple(hd.cross(n)),via=(-0.7,0.6,0)); _orient('R',hd,n); _hook('R',(0.95,1.05,0.60))
        if OPT.get('sfdbg'): print('SF %.2f missL %.3f missR %.3f'%(p,(W-PB['handL'].head).length,(V-PB['handR'].head).length),'W',tuple(round(v,3) for v in W),'V',tuple(round(v,3) for v in V),'elR',tuple(round(v,3) for v in PB['fore1R'].head))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('sf_cam',((-1.75,YH-1.95,1.65),(0.0,YH+0.18,0.22),35))))

@ex
def upper_back_leg_grab():
    # Upper_Back-Leg_Grab: sitting, both arms hug the thighs from underneath; bring the chest to the knees and slide the legs out straight, the back rounded
    OPT.setdefault('pronfix',1); YH=Y0+0.30; floor_mat(YH-0.35,1.75)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus'),('longissimus','iliocostalis','multifidus','rhomboid','transverse part of&trapezius'),through=ERECT)
    def pose(p):
        e=smooth(p); _sit(YH,OPT.get('ub_l0',14)+OPT.get('ub_l1',26)*e,OPT.get('ub_c0',7)+OPT.get('ub_c1',7)*e,z=0.137+0.022*e); rot('neck',R(12+12*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.070,h.y-(OPT.get('ub_f0',0.60)+OPT.get('ub_f1',0.155)*e),0.085),(sgn*0.05,-0.2,1.0),tuple(Vector((sgn*0.04,-0.85,0.30)).lerp(Vector((sgn*0.04,-0.45,0.90)),e)))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            hp=PB['thigh'+s].head.copy(); kn=PB['shin'+s].head.copy(); u=(kn-hp).normalized(); b=Vector((0,0,-1)); b=(b-u*b.dot(u)).normalized(); c=hp.lerp(kn,OPT.get('ub_t',0.72)+(0.05 if s=='R' else 0.0)); n=-b; hd=Vector((-sgn*0.95,-0.30 if s=='L' else -0.30,0)); hd=(hd-n*hd.dot(n)).normalized(); W=c+b*(OPT.get('ub_o',0.102)+(0.022 if s=='R' else 0.0))-hd*OPT.get('ub_h',0.045)
            arm(s,sgn,W,(sgn*1.0,0.35,-0.10),tuple(n),grab=False,bar=tuple(hd.cross(n)),via=(sgn*0.3,-1,-0.2),hinge=1); _orient(s,hd,n); _hook(s,(0.15,0.20,0.15))
            if OPT.get('ubdbg'): print('UB %.2f %s miss %.3f z %.3f reach %.3f'%(p,s,(W-PB['hand'+s].head).length,PB['hand'+s].head.z,(W-PB['upper'+s].head).length))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ub_cam',((2.45,YH-1.35,1.05),(0.0,YH-0.28,0.36),39))))

@ex
def round_the_world_shoulder_stretch():
    # Round_The_World_Shoulder_Stretch: standing with the feet together, a stick behind the hips in a wide grip; lift the straight arms up behind the back
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); GX=OPT.get('rw_gx',0.46); W_=mat('wood',(0.42,0.27,0.15),0.6); bb=group('stick'); attach(cyl('stk',(-0.70,0,0),(0.70,0,0),RB,W_),bb)
    activate(('clavicular part of&deltoid',),('pectoralis major','biceps brachii','coracobrachialis','acromial part of&deltoid'))
    def pose(p):
        e=smooth(p); reset(); ln=OPT.get('rw_l',14)*e; rot('pelvis',R(ln),'X'); move('pelvis',(0,Y0+0.01+0.03*e,ZH-0.015)); stand_legs(wx=0.09,foot_out=0.06); rot('spine3',R(-5*e),'X'); rot('neck',R(-ln*0.7),'X'); _clav('L',1,8+16*e,2+6*e); _clav('R',-1,8+16*e,2+6*e); upd()
        sm=_shmid(); q=R(OPT.get('rw_q0',17)+OPT.get('rw_q1',38)*e)-R(ln)*0.0; f=Vector((0,math.sin(q),-math.cos(q))); dx=GX-abs(PB['upperL'].head.x); r=math.sqrt(0.575**2-dx*dx); c=sm+f*r; n=Vector((0,math.cos(q),math.sin(q))); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*GX,c.y,c.z)),(sgn*0.9,0.5,0.4),tuple(n),sq=0.04,bar=(1,0,0))
        if OPT.get('rwdbg'): print('RW %.2f'%p,'bar',tuple(round(v,3) for v in c),'reach %.3f'%(Vector((GX,c.y,c.z))-PB['upperL'].head).length)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('rw_cam',((2.55,Y0-1.95,1.45),(0.0,Y0+0.06,0.92),32))))

@ex
def calf_stretch_elbows_against_wall():
    # Calf_Stretch_Elbows_Against_Wall: feet about two feet from the wall, forearms on it, the body straight and leaning in; from soft knees straighten the legs and press the heels down
    OPT.setdefault('pronfix',1); TH=R(OPT.get('ce_t',21)); YA=Y0+0.40; C_={}
    activate(('gastrocnemius','medial head of gastrocnemius','lateral head of gastrocnemius','soleus'),('long head of biceps femoris','semitendinosus')); L=(PB['thighL'].bone.length+PB['shinL'].bone.length)*0.997; YW=YA-(0.80+0.515)*math.sin(TH)-OPT.get('ce_d',0.287); box('wall',(0,YW-0.05,1.05),(1.5,0.10,2.10),mat('wallm',(0.62,0.62,0.60),0.8))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',TH,'X'); move('pelvis',(0,Y0,0.8)); rot('neck',R(-12),'X'); upd(); hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,YA-L*math.sin(TH)-hm.y,0.070+L*math.cos(TH)-hm.z))); upd(); w=1-e
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.095,YA-0.050*w,0.070+0.072*w),(sgn*0.05,-1,0.1),tuple(Vector((sgn*0.04,-0.93,-0.36)).lerp(Vector((sgn*0.04,-0.62,-0.78)),w)))
        sm=_shmid()
        if 'Z' not in C_: C_['Z']=sm.z+OPT.get('ce_z',0.135)
        for sgn,s in ((1,'L'),(-1,'R')): _flat_palm(s,sgn,Vector((sgn*0.17,YW+0.05,C_['Z'])),Vector((-sgn*0.05,0,1)).normalized(),Vector((0,-1,0)),lambda q:q.y-YW-0.022,(sgn*0.10,-0.60,-0.85),(0,-1,0.0),bar=(1,0,0))
        if OPT.get('cedbg'): print('CE %.2f'%p,'elbow gap %.3f'%(PB['fore1L'].head.y-YW),'sh',tuple(round(v,3) for v in PB['upperL'].head),'wr',tuple(round(v,3) for v in PB['handL'].head))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ce_cam',((2.75,Y0+1.25,1.25),(0.0,Y0+0.0,0.86),35))))

@ex
def chest_stretch_on_stability_ball():
    # Chest_Stretch_on_Stability_Ball: on the hands and knees next to a ball, one elbow on top of it out to the side; lower the trunk toward the floor
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.05,1.70); KY=Y0+0.36; BR=OPT.get('cb_r',0.235); BC=Vector((OPT.get('cb_x',0.52),KY-0.50,BR)); ball_=_mball(BR) if OPT.get('cb_mb') else None; C_={}
    if ball_ is None: b_=cyl('sbdummy',(9,9,9),(9.01,9,9),0.001,STEEL); bpy.ops.mesh.primitive_uv_sphere_add(radius=BR,segments=64,ring_count=32,location=tuple(BC)); o=bpy.context.object; o.name='ball'; o.data.materials.append(mat('ballm',(0.13,0.34,0.72),0.35)); bpy.ops.object.shade_smooth()
    activate(('pectoralis major left',),('clavicular part of&deltoid left','biceps brachii left','pectoralis minor left'))
    def pose(p):
        e=smooth(p); tz=OPT.get('cb_z0',0.545)-OPT.get('cb_z1',0.125)*e
        def trunk(b):
            reset(); rot('pelvis',b,'X'); move('pelvis',(0,KY,0.5)); rot('neck',R(-14),'X'); upd(); L1=PB['thighL'].bone.length; hm=(PB['thighL'].head+PB['thighR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,KY+0.03*e-hm.y,0.062+L1*0.995-hm.z))); upd(); return _shmid().z
        _bisect(trunk,R(60),R(118),tz); upd()
        for sgn,s in ((1,'L'),(-1,'R')): _kneel_shin(s,sgn,sgn*0.11,KY)
        _clav('L',1,10+14*e,4); sL=PB['upperL'].head.copy(); lu,lf=_arm_len(); E_=Vector((sL.x+0.26,BC.y+0.015,0)); E_.z=BC.z+math.sqrt(max(0.0001,(BR+OPT.get('cb_e',0.066))**2-(E_.x-BC.x)**2-(E_.y-BC.y)**2)); w=E_+Vector((0.10,-0.225,-0.075)); w=BC+(w-BC).normalized()*(BR+OPT.get('cb_w',0.062)); arm('L',1,w,tuple((E_-(sL+w)/2)*4),(-0.1,-0.2,-1),grab=False,curl=FLAT,via=(1,-0.2,0),hinge=1); hd=(w-E_).normalized()+Vector((0.05,-0.1,-0.35)); _orient('L',hd.normalized(),Vector(BC-w).normalized()); _hook('L',(0.12,0.18,0.12))
        sR=PB['upperR'].head.copy()
        if 'H' not in C_: C_['H']=(sR.x-0.05,sR.y-0.02,0.05)
        _palms_mat('R',-1,C_['H'],(-0.12,-1,0),pole=(0.7,0.9,0.1),mat_=0.0)
        if OPT.get('cbdbg'): print('CB %.2f'%p,'sh',tuple(round(v,3) for v in sL),'el',tuple(round(v,3) for v in PB['fore1L'].head),'want',tuple(round(v,3) for v in E_))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cb_cam',((1.55,Y0-2.35,1.45),(0.12,Y0+0.08,0.32),38))))
