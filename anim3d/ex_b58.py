# batch 59: leg-up hamstring stretch, IT band stretch, seated and standing hamstring + calf stretch with a band, peroneals and tibialis posterior stretch, snatch pull,
# crossover reverse lunge, seated overhead stretch, chest and front shoulder stretch with a stick

def _foot_band(st,g,bl,so,X,w=0.045,eo=(0.007,0.007),eh=(0.02,0.02),bx=0):
    """band from the left fist round the ball of the foot (bl, sole normal so, width axis X) to the right fist"""
    eL=bl+X*(w+eo[0])-so*eh[0]; eR=bl-X*(w+eo[1])-so*eh[1]; dL=(eL-g['L']).normalized(); dR=(eR-g['R']).normalized()
    if bx:
        ax={s:(PB['index0'+s].head-PB['little0'+s].head).normalized() for s in 'LR'}; _set_tube(st,[g['L']+ax['L']*0.065,g['L']-ax['L']*0.055,eL,bl+X*(w-0.005)+so*0.006,bl-X*(w-0.005)+so*0.006,eR,g['R']-ax['R']*0.055,g['R']+ax['R']*0.065],rnd=0.03); return
    _set_tube(st,[g['L']-dL*OPT.get('btail',0.045),eL,bl+X*(w-0.005)+so*0.006,bl-X*(w-0.005)+so*0.006,eR,g['R']-dR*OPT.get('btail',0.045)],rnd=0.03)

def _fists_to(bl,r,dx=0.085,pole=(1.0,0.3,-0.4),k=0.6,bx=0):
    """both fists on the way from the shoulders to the foot, r metres from the shoulder line"""
    sm=_shmid(); base=sm+(bl-sm).normalized()*r; g={}
    for sgn,s in ((1,'L'),(-1,'R')):
        gp=Vector((base.x*k+sgn*dx,base.y,base.z)); dr=(Vector((bl.x+sgn*0.045,bl.y,bl.z))-gp).normalized(); g[s]=arm(s,sgn,gp,(sgn*pole[0],pole[1],pole[2]),(-sgn,0,0),bar=tuple(dr) if not bx else (sgn*0.25,-0.35,-1.0),sq=0.03)      # bx: thumb-up fists, the band leaves at the little-finger side; with the band almost in line with the forearm the first form flips
    return g

@ex
def leg_up_hamstring_stretch():
    # Leg-Up_Hamstring_Stretch: on the back, right knee bent with the foot flat; the left leg in the air, both hands behind the thigh: straighten the knee, then pull the leg
    # toward the nose
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15)
    activate(('long head of biceps femoris left','short head of biceps femoris left','semitendinosus left','semimembranosus left'),('gastrocnemius&left','medial head of gastrocnemius left','lateral head of gastrocnemius left','gluteus maximus&left'))
    def pose(p):
        e=smooth(p); supine(0.135,YH); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); hR=PB['thighR'].head.copy(); leg('R',-1,(hR.x-0.02,hR.y-0.42,0.085),(-0.05,-0.2,1),(-0.06,-0.93,-0.30))
        a=R(OPT.get('lu_a0',36)+OPT.get('lu_a1',16)*e); k=R(OPT.get('lu_k0',62)-OPT.get('lu_k1',56)*e); aim('thighL',(0.03,math.sin(a),math.cos(a))); b=a-k; aim('shinL',(0,math.sin(b),math.cos(b))); f=b+R(78); fo=Vector((0,math.sin(f),math.cos(f))); aim('footL',fo)
        _thigh_hands('L',OPT.get('lu_t',0.55),Vector((0,-math.cos(a),math.sin(a)))); return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('lu_cam',((2.45,YH-1.55,1.35),(0.0,YH-0.02,0.42),36))))

@ex
def it_band_and_glute_stretch():
    # IT_Band_and_Glute_Stretch: on the back with a band round the left foot; the straight left leg goes across the body to the right side, the foot off the floor, the right
    # hand pulls the band
    OPT.setdefault('pronfix',1); YH=Y0+0.05; floor_mat(YH-0.02,2.15); st=_tube('itst',0.008,BANDM); C_={}
    activate(('tensor fasciae latae left','gluteus medius left','gluteus minimus left'),('gluteus maximus&left','long head of biceps femoris left','vastus lateralis left'))
    def pose(p):
        e=smooth(p); _anchor(C_,lambda:supine(0.135,YH),0.095); supine(0.135,YH); _roll_low(1,e,OPT.get('it_r',34)); _hold(C_,OPT.get('it_z',0.02)*e,-1); aim('neck',(0,1,0.25)); aim('head',(0,1,0.25)); hR=PB['thighR'].head.copy(); d=Vector((C_['R'].x+0.024-hR.x,-0.80,C_['R'].z-hR.z)).normalized(); aim('thighR',d); aim('shinR',d); aim('footR',(-0.05,-0.42,0.90))
        a=R(OPT.get('it_a0',12)+OPT.get('it_a1',40)*e); el=OPT.get('it_z0',0.85)-OPT.get('it_z1',0.20)*e; d=Vector((-math.sin(a),-math.cos(a),el)).normalized(); y_=Vector((0,0.75,0.65)); up=(y_-d*y_.dot(d)).normalized(); fo=(up*0.985-d*0.05-d*0.10*e).normalized(); aim('thighL',d); aim('shinL',d); aim('footL',fo); aim('toeL',fo); upd(); so=(d-fo*d.dot(fo)).normalized(); bl=PB['toeL'].head+so*0.034
        sR=PB['upperR'].head.copy(); v=(bl-sR).normalized(); gp=sR+v*(OPT.get('it_g0',0.46)-OPT.get('it_g1',0.13)*e); g=arm('R',-1,gp,(-0.9,0.3,-0.7),(0.5,0,-0.8),bar=tuple(v),sq=0.03); sL=PB['upperL'].head.copy(); arm('L',1,(sL.x+0.46,sL.y-0.15,0.045),(0.1,0.9,0.4),(0,0,-1),curl=FLAT,grab=False); flat_hand('L',(1.0,-0.3,0.0))
        return dict(g=g,bl=bl,so=so,fo=fo)
    def update(st_,p):
        g=st_['g']; bl=st_['bl']; so=st_['so']; X=so.cross(st_['fo']).normalized(); v=(bl-g).normalized(); s_=0.052; _set_tube(st,[g-v*0.10,g+v*0.02+X*0.004,bl+X*s_-so*0.02,bl+X*0.040+so*0.006,bl-X*0.040+so*0.006,bl-X*s_-so*0.02,g+v*0.02-X*0.004,g-v*0.09-X*0.006],rnd=0.03)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('it_cam',((0.95,YH-2.55,1.85),(-0.06,YH-0.04,0.28),39))))

@ex
def seated_hamstring_and_calf_stretch():
    # Seated_Hamstring_and_Calf_Stretch: sitting with both legs straight, a band round the ball of the right foot; lean forward a little and draw the toes back
    OPT.setdefault('pronfix',1); YH=Y0+0.32; floor_mat(YH-0.40,1.75); st=_tube('shst',0.008,BANDM)
    activate(('long head of biceps femoris right','short head of biceps femoris right','semitendinosus right','semimembranosus right'),('gastrocnemius&right','medial head of gastrocnemius right','lateral head of gastrocnemius right','soleus&right','longissimus'))
    def pose(p):
        e=smooth(p); _sit(YH,OPT.get('sh_l0',2)+OPT.get('sh_l1',22)*e,2+3*e,z=0.137+0.012*e); rot('neck',R(-6*e),'X'); f=R(OPT.get('sh_f0',60)+OPT.get('sh_f1',40)*e)
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); d=Vector((sgn*0.05,-1,(0.097-h.z)/0.80)).normalized(); aim('thigh'+s,d); aim('shin'+s,d)
        aim('footL',(0.06,-0.36,0.93)); fo=Vector((-0.03,-math.cos(f),math.sin(f))).normalized(); aim('footR',fo); aim('toeR',Vector((-0.03,-math.cos(f+R(8)),math.sin(f+R(8))))); upd(); so=Vector((0,-math.sin(f),-math.cos(f))); bl=PB['toeR'].head.copy()+so*0.034
        return dict(g=_fists_to(bl,OPT.get('sh_r0',0.47)-OPT.get('sh_r1',0.06)*e),bl=bl,so=so)
    return dict(F=0.0,pose=pose,update=lambda st_,p:_foot_band(st,st_['g'],st_['bl'],st_['so'],Vector((1,0,0))),cam=tuple(OPT.get('sh_cam',((-2.35,YH-1.45,1.15),(0.0,YH-0.33,0.36),38))))

@ex
def standing_hamstring_and_calf_stretch():
    # Standing_Hamstring_and_Calf_Stretch: a band round the ball of the right foot, that leg straight in front on its heel, the back knee bent; lean forward and pull the
    # toes up with the band
    OPT.setdefault('pronfix',1); st=_tube('ssst',0.008,BANDM); YA=Y0-OPT.get('ss_y',0.36)
    activate(('long head of biceps femoris right','short head of biceps femoris right','semitendinosus right','semimembranosus right'),('gastrocnemius&right','medial head of gastrocnemius right','lateral head of gastrocnemius right','soleus&right'))
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('ss_l0',28)+OPT.get('ss_l1',24)*e),'X'); move('pelvis',(0,Y0,0.8)); rot('spine2',R(3),'X'); rot('neck',R(-10-6*e),'X'); upd(); A=Vector((-0.10,YA,0.088)); hp=PB['thighR'].head.copy(); L=(PB['thighR'].bone.length+PB['shinR'].bone.length)*0.997; hy=Y0+0.03+OPT.get('ss_h',0.08)*e
        P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,hy-hp.y,A.z+math.sqrt(L*L-(hy-A.y)**2-(hp.x-A.x)**2)-hp.z))); upd(); hp=PB['thighR'].head.copy(); d=(A-hp).normalized(); aim('thighR',d); aim('shinR',d); f=R(OPT.get('ss_f0',22)+OPT.get('ss_f1',30)*e); fo=Vector((-0.03,-math.cos(f),math.sin(f))).normalized(); aim('footR',fo); aim('toeR',Vector((-0.03,-math.cos(f+R(8)),math.sin(f+R(8))))); upd()
        leg('L',1,(0.12,Y0+0.10,0.068),(0.15,-1,0.1),(0.08,-0.93,-0.36)); so=Vector((0,-math.sin(f),-math.cos(f))); bl=PB['toeR'].head.copy()+so*0.034
        return dict(g=_fists_to(bl,OPT.get('ss_r0',0.48)-OPT.get('ss_r1',0.10)*e,pole=(1.0,0.0,0.0)),bl=bl,so=so)
    return dict(F=0.0,pose=pose,update=lambda st_,p:_foot_band(st,st_['g'],st_['bl'],st_['so'],Vector((1,0,0))),cam=tuple(OPT.get('ss_cam',((-2.65,Y0-1.55,1.25),(0.0,Y0-0.12,0.68),35))))

def _band_ankle(inv):
    """sitting, left knee bent, right leg straight with the heel off the floor, a band round the forefoot; the foot turns about its own long axis (inv=1: the sole looks inward)"""
    OPT.setdefault('pronfix',1); YH=Y0+0.32; floor_mat(YH-0.40,1.75); st=_tube('bast',0.008,BANDM)
    def pose(p):
        e=smooth(p); _sit(YH,1,3); rot('neck',R(4),'X'); hR=PB['thighR'].head.copy(); hL=PB['thighL'].head.copy(); leg('L',1,(0.24,hL.y-0.44,0.081),(0.62,-0.3,1.0),(0.08,-0.93,-0.36))
        d=Vector((-0.03,-1,OPT.get('ba_z',0.06))).normalized(); aim('thighR',d); aim('shinR',d); f=R(OPT.get('ba_f',66)); fo=Vector((-0.02,-math.cos(f),math.sin(f))).normalized(); aim('footR',fo); aim('toeR',fo); upd(); q=R(OPT.get('ba_q0',2)+OPT.get('ba_q1',40)*e)*(1 if inv else -1)
        Y=fo; rot('footR',q*OPT.get('ba_sg',1),Y); sw=(Vector((1,0,0)) if inv else Vector((-1,0,0)))*math.sin(abs(q))*0.62; f2=(fo+sw).normalized(); upd(); ax=fo.cross(f2)
        if ax.length>1e-5: rot('footR',fo.angle(f2),ax.normalized()); upd()
        so0=Vector((0,-math.sin(f),-math.cos(f))); X0=Vector((1,0,0)); Q=Matrix.Rotation(q*OPT.get('ba_sg',1),3,Y); so=(Q@so0).normalized(); X=(Q@X0).normalized(); f3=(PB['footR'].tail-PB['footR'].head).normalized(); f3=(f3-so*f3.dot(so)).normalized(); bl=PB['toeR'].head.copy()+so*0.036-f3*OPT.get('ba_bk',0.022); g=_fists_to(bl,OPT.get('ba_r0',0.46)-OPT.get('ba_r1',0.03)*e,dx=OPT.get('ba_dx',0.115),k=0.9,bx=1)      # the band lies behind the toes, on the ball of the foot, and the fists are wider than the foot: at the toe joints the turned foot pushed the little toe through it (user)
        if OPT.get('badbg'): print('BA %.2f'%p,'sole',tuple(round(v,2) for v in so),'bl',tuple(round(v,3) for v in bl))
        return dict(g=g,bl=bl,so=so,X=X)
    return dict(F=0.0,pose=pose,update=lambda st_,p:_foot_band(st,st_['g'],st_['bl'],st_['so'],st_['X'],w=OPT.get('ba_w',0.050),eo=(0.001,0.007) if inv else (0.007,0.001),eh=(0.008,0.02) if inv else (0.02,0.008),bx=1),cam=tuple(OPT.get('ba_cam',((-0.95,YH-2.55,1.00),(0.0,YH-0.36,0.36),42) if inv else ((0.55,YH-2.70,0.95),(0.02,YH-0.36,0.36),42))))

@ex
def peroneals_stretch():
    # Peroneals_Stretch: the band turns the foot inward (inversion): the sole looks at the other leg, the outer side of the shin stretches
    r=_band_ankle(1); activate(('fibularis longus right','fibularis brevis right','fibularis tertius right'),('extensor digitorum longus right','lateral head of gastrocnemius right','soleus&right')); return r

@ex
def posterior_tibialis_stretch():
    # Posterior_Tibialis_Stretch: the band turns the foot outward (eversion), the inner side of the shin stretches
    r=_band_ankle(0); activate(('tibialis posterior right','flexor digitorum longus right','flexor hallucis longus right'),('soleus&right','medial head of gastrocnemius right','gastrocnemius&right'),through=('tibialis posterior right','flexor digitorum longus right')); return r

@ex
def snatch_pull():
    # Snatch_Pull: from the floor with a wide snatch grip; push with the legs, the bar slides up the shins and thighs, then full extension on the toes with a hard shrug,
    # arms straight; lower the bar back
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50)
    activate(('long head of biceps femoris','semitendinosus','semimembranosus','gluteus maximus'),('rectus femoris','vastus','gastrocnemius','soleus','descending part of&trapezius','longissimus','iliocostalis'),through=ERECT); GX=OPT.get('sp_gx',0.52); bb=barbell(0.225,1.05,1)
    def pose(p):
        e=smooth(min(1.0,p/0.74)); h=smooth(max(0.0,(p-0.60)/0.40)); reset(); rise=0.060*h; dx=GX-0.18; SD=math.sqrt(max(0.05,OPT.get('sp_L',0.583)**2-dx*dx-0.03**2)); zb=0.225*(1-e)+(1.33-SD)*e; pz=0.47*(1-e)+0.815*e+0.012*h+rise; py=Y0+0.17*(1-e)
        rot('pelvis',math.acos(max(-1.0,min(1.0,(zb+SD-(pz-rise-0.012*h))/0.507)))*(1-h)-R(3)*h,'X'); move('pelvis',(0,py,pz)); rot('neck',R(-24*(1-e)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.15,Y0-0.03-0.35*rise,0.068+rise*1.25),(sgn*0.25,-1,0.05),tuple(Vector((sgn*0.12,-0.93,-0.36)).lerp(Vector((sgn*0.05,-0.62,-0.78)),h)))
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*22*h),'Y')
        upd(); c=_bar_down_legs(_shmid(),math.sqrt(SD*SD+0.0009),_shmid().y-0.03); c.z=max(c.z,0.225); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*GX,c.y,c.z)),(sgn*0.8,1.0,0.0),(0,1,0),sq=0.05,bar=(1,0,0))
        if OPT.get('spdbg'): print('SP %.2f'%p,'elbow %.0f'%(180-math.degrees((PB['upperL'].tail-PB['upperL'].head).angle(PB['fore1L'].tail-PB['fore1L'].head))),'bar',tuple(round(v,3) for v in c),'miss %.3f'%(Vector((GX,c.y,c.z))-g['L']).length)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('sp_cam',((2.75,Y0-1.95,1.30),(0.0,Y0+0.05,0.76),31))))

@ex
def crossover_reverse_lunge():
    # Crossover_Reverse_Lunge: step back with the left foot into a lunge and turn the trunk over the front (right) leg, arms in front of the chest; return
    OPT.setdefault('pronfix',1)
    activate(('longissimus','iliocostalis','multifidus','quadratus lumborum'),('gluteus maximus','gluteus medius','rectus femoris','vastus','external oblique','long head of biceps femoris'),through=ERECT)
    def pose(p):
        e=smooth(p); lf=math.sin(math.pi*min(1.0,e))*0.09; reset(); move('pelvis',(-0.01*e,Y0+0.01+OPT.get('cr_y',0.20)*e,ZH-0.012-OPT.get('cr_z',0.335)*e)); rot('pelvis',R(2+6*e),'X'); w=OPT.get('cr_w',48)*smooth(max(0.0,(p-0.25)/0.75))
        for b,k in (('spine1',0.24),('spine2',0.28),('spine3',0.28),('chest',0.20)): rot(b,R(-w*k),'Z')
        rot('neck',R(-w*0.1),'Z'); leg('R',-1,(-0.12,Y0-0.02,0.068),(-0.10,-1,0.1),(-0.08,-0.93,-0.36)); h=e; A=Vector((0.12-0.01*e,Y0-0.02+OPT.get('cr_b',0.66)*e,0.068+0.078*h+lf*(1-e)*1.6)); leg('L',1,tuple(A),(0.08,-1,-0.2),tuple(Vector((0.08,-0.93,-0.36)).lerp(Vector((0.04,-0.62,-0.78)),h))); aim('toeL',Vector((0.03,-0.99,-0.12)))
        Tc=tf('chest').to_3x3(); sm=_shmid()
        for sgn,s in ((1,'L'),(-1,'R')): W=sm+Tc@Vector((sgn*0.055,-0.335,-0.06)); arm(s,sgn,W,tuple(Tc@Vector((sgn*1.0,0.1,-0.5))),tuple(Tc@Vector((-sgn,0,0))),curl=FLAT,grab=False); _orient(s,Tc@Vector((-sgn*0.32,-0.75,0.60)),Tc@Vector((-sgn,-0.2,0)))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('cr_cam',((-2.05,Y0-2.45,1.30),(0.0,Y0+0.15,0.80),36))))

@ex
def seated_overhead_stretch():
    # Seated_Overhead_Stretch: sitting tall, soles together; right hand on the floor beside, left hand behind the head; lift the left elbow to the ceiling and lean to the right
    OPT.setdefault('pronfix',1); YH=Y0+0.16; floor_mat(YH-0.14,1.45)
    activate(('external oblique&left','rectus abdominis'),('latissimus dorsi left','quadratus lumborum left','intercostal','long head of triceps brachii left','adductor longus','gracilis'))
    def pose(p):
        e=smooth(p); _sit(YH,0,2,z=0.143); b=R(OPT.get('so_b0',4)+OPT.get('so_b1',32)*e)
        for bn,k in (('spine1',0.26),('spine2',0.30),('spine3',0.26),('chest',0.18)): rot(bn,-b*k,'Y')
        rot('neck',-b*0.15,'Y'); _clav('L',1,0,10+10*e)
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.052,h.y-0.40,0.084),(sgn*1.0,-0.25,0.42),(-sgn*0.05,-0.92,0.05)); aim('toe'+s,(-sgn*0.03,-0.99,0.05))
        Th=tf('head'); R3=Th.to_3x3(); M=(_rest('head')+_rest('head','tail'))/2; out=(R3@Vector((0.10,1,0.05))).normalized(); hd=R3@Vector((-0.88,0.0,-0.10)); hd=(hd-hd.dot(out)*out).normalized(); c=Th@(M+Vector((0.035,0.122,-0.005))); W=c+out*0.026-hd*0.065; arm('L',1,W,tuple(R3@Vector((0.75,-0.25,0.35+0.75*e))),tuple(-out),curl=(0.14,0.20,0.12),grab=False,bar=tuple(hd.cross(out)),via=(0.4,-1,0.2)); _orient('L',hd,-out)
        G=Vector((-0.36-0.10*e,YH+0.02,0.178-0.118*e)); hr=Vector((-0.45-0.45*e,-0.10,-1+0.98*e)).normalized(); arm('R',-1,G,(-0.6,1.0,0.3),(0,1,0) if e<0 else (0.3,0.2,-1),curl=(0.20,0.25,0.15),grab=False); _orient('R',hr,Vector((0.9*(1-e)+0.1,-0.1,-1.0*e-0.05)))
        if OPT.get('sodbg'): print('SO %.2f'%p,'missL %.3f'%(W-PB['handL'].head).length,'missR %.3f'%(G-PB['handR'].head).length)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('so_cam',((0.95,YH-2.55,1.05),(-0.08,YH-0.12,0.46),37))))

@ex
def chest_and_front_of_shoulder_stretch():
    # Chest_And_Front_Of_Shoulder_Stretch: standing, a stick in a wide overhand grip in front of the hips; lift it with straight arms over and behind the head
    OPT.setdefault('pronfix',1); OPT.setdefault('devmax',50); GX=OPT.get('cf_gx',0.50); W_=mat('wood',(0.42,0.27,0.15),0.6); bb=group('stick'); attach(cyl('stk',(-0.72,0,0),(0.72,0,0),RB,W_),bb)
    activate(('pectoralis major',),('clavicular part of&deltoid','acromial part of&deltoid','biceps brachii','serratus anterior','latissimus dorsi'))
    def pose(p):
        e=smooth(p); _tall(wx=0.10); q=R(OPT.get('cf_q0',25)+OPT.get('cf_q1',171)*e); rot('spine3',R(-5*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): rot('clav'+s,R(-sgn*14*smooth(max(0.0,(e-0.3)/0.7))),'Y')
        upd(); sm=_shmid(); f=Vector((0,-math.sin(q),-math.cos(q))); dx=GX-abs(PB['upperL'].head.x); r=math.sqrt(0.55**2-dx*dx); c=sm+f*r; n=Vector((0,-math.cos(q),math.sin(q)))*-1; g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((sgn*GX,c.y,c.z)),tuple(Vector((sgn*0.9,0,0))+n*0.5),tuple(n),sq=0.05,bar=(1,0,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_bar(bb),cam=tuple(OPT.get('cf_cam',((1.95,Y0-2.55,1.55),(0.0,Y0-0.02,1.18),36))))
