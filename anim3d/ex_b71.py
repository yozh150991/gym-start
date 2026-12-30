# batch 72: solo stretches and floor work — all fours quad stretch, groiners, hug a ball, pyramid, spinal stretch, on your back quad stretch, stomach vacuum, world's greatest stretch, quad stretch and hip flexor stretch with a belt
QUADS=('rectus femoris&left','vastus&left'); HIPF=('iliacus&left','psoas&left','sartorius left','tensor fasciae latae left')
def _fold_leg(s,sgn,d,back,k):
    """thigh along d, the shin folded by k degrees toward 'back' (the rear side of the thigh), foot pointed; returns the foot direction, the direction to the top of the foot and the ankle"""
    d=Vector(d).normalized(); aim('thigh'+s,d); r=Vector(back); r=(r-d*r.dot(d)).normalized(); a=R(k); sd=d*math.cos(a)+r*math.sin(a); fr=d*math.sin(a)-r*math.cos(a); kn=PB['shin'+s].head.copy(); leg(s,sgn,kn+sd*PB['shin'+s].bone.length*0.9995,tuple(d*1.0-r*0.4),tuple((sd*0.92+fr*0.40).normalized())); aim('toe'+s,tuple((sd*0.92+fr*0.35).normalized())); upd()
    f=(PB['toe'+s].head-PB['foot'+s].head).normalized(); top=(fr-f*fr.dot(f)).normalized(); return f,top,PB['foot'+s].head.copy()
def _hold_foot(s,sgn,f,top,an,pole,l=0.035,side=None,via=None):
    """the hand holds the top of the foot just below the ankle: palm on the instep, fingers across it"""
    X=top.cross(f).normalized(); X=X if side is None or X.dot(Vector(side))>0 else -X; c=an+f*l+top*0.052; hd=X; W=c-hd*0.070; arm(s,sgn,W,pole,tuple(-top),curl=(0.45,0.60,0.40),grab=False,bar=tuple(hd.cross(-top)),via=via); _orient(s,hd,-top); return (W-PB['upper'+s].head).length,(W-PB['hand'+s].head).length

@ex
def all_fours_quad_stretch():
    # All_Fours_Quad_Stretch: on hands and knees, one foot held behind by the hand of the same side with the knee fully bent; push the hips toward the floor so the thigh goes further back
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); floor_mat(Y0+0.10,1.70); C_={}; activate(QUADS,HIPF); AFT=OPT.get('af_t',-6)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('af_p',90)-3*e),'X'); move('pelvis',(0,Y0+0.30,0.52)); [rot(b,R(v),'X') for b,v in (('spine1',-6),('spine2',-9),('spine3',-9),('chest',-6))]; [rot(b,R(AFT),'Y') for b in ('spine2','spine3','chest')]; [rot(b,R(OPT.get('af_z',10)),'Z') for b in ('spine1','spine2','spine3','chest')]; rot('neck',R(4),'X'); rot('neck',R(-AFT*1.5),'Y'); rot('neck',R(-OPT.get('af_z',10)*2),'Z'); upd(); L1=PB['thighR'].bone.length; h=PB['thighR'].head.copy()
        if 'KY' not in C_: C_['KY']=h.y+0.02
        dy=0.05+0.10*e; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0.02,C_['KY']-dy-h.y,0.062+math.sqrt(L1*L1-dy*dy)-h.z))); upd(); K=Vector((-0.10,C_['KY'],0.062)); aim('thighR',K-PB['thighR'].head); aim('shinR',(0,1,0.03)); aim('footR',(0,0.96,-0.28)); aim('toeR',(0,1,0))
        a=R(70.5+6.5*e); f,top,an=_fold_leg('L',1,(0.05,math.sin(a),-math.cos(a)),(0,0.3,1),153+1*e); _clav('L',1,24,2); sm=PB['upperR'].head.copy()
        if 'HY' not in C_: C_['HY']=sm.y+0.02
        _flat_palm('R',-1,Vector((-0.17,C_['HY'],0.06)),Vector((-0.06,-1,0)).normalized(),Vector((0,0,-1)),lambda q:q.z-0.034,(-0.4,1.0,0.3),(0,1,0),bar=(1,0,0)); m=_hold_foot('L',1,f,top,an,(0.6,-0.2,1.0),l=0.125,side=(-1,0,0),via=(0.6,0.3,0.6))
        if OPT.get('gdbg'): print('AF %.2f'%p,'reach %.3f miss %.3f'%m,'R reach %.3f'%(PB['handR'].head-sm).length,'hz %.3f'%PB['handR'].head.z,'shR',tuple(round(v,2) for v in sm))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('af_cam',((2.55,Y0-0.85,1.15),(0.0,Y0+0.08,0.40),39))))

@ex
def groiners():
    # Groiners: from the push-up position jump both feet forward next to the hands, look ahead, jump back
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); floor_mat(Y0+0.12,2.1,1.00); activate(('adductor magnus','adductor longus','adductor brevis','gracilis','pectineus'),('gluteus maximus','iliacus','psoas','rectus femoris','vastus','rectus abdominis','long head of biceps femoris')); C_={}; TK=[(0.0,0.0),(0.10,0.0),(0.34,1.0),(0.52,1.0),(0.60,1.0),(0.84,0.0),(1.0,0.0)]
    HY=Y0-0.44; AY0=HY+1.41; AY1=HY+0.13
    def pose(p):
        t=p%1.0; e=_keys(TK,t); arc=math.sin(math.pi*e); q=e; hz=0.50+(0.415-0.50)*q+0.135*arc; hy=HY+0.63-0.20*q-0.02*arc
        def torso(a): reset(); rot('pelvis',a,'X'); move('pelvis',(0,hy,hz)); rot('spine2',R(6*q),'X'); rot('spine3',R(6*q),'X'); upd(); return (_shmid()-Vector((0,HY,0.065))).length
        _bisect(torso,R(58),R(112),0.500); rot('neck',R(-20-14*q),'X'); rot('head',R(-6),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')):
            ay=AY0+(AY1-AY0)*q; x=0.10+0.215*q; pit=-64+(64-2)*smooth(min(1.0,q*1.05)); z=0.155*arc; _ball_leg(s,sgn,(sgn*x,ay-0.13+0.13*(1-q)*0.0,0.012+BZ0+0.002+z),pit,x_out=0.06+0.20*q,pole=(0.35+0.75*q,-1.0,0.0+0.5*q),toe=(sgn*(0.06+0.2*q),-1,0.0))
        for sgn,s in ((1,'L'),(-1,'R')): _flat_palm(s,sgn,Vector((sgn*0.185,HY,0.06)),Vector((sgn*0.05,-1,0)).normalized(),Vector((0,0,-1)),lambda r:r.z-0.034,(sgn*0.5,1.0,0.3),(0,1,0),bar=(1,0,0))
        if OPT.get('gdbg'): print('GR %.2f'%p,'e %.2f'%e,'leg',[round((PB['foot'+s].head-PB['thigh'+s].head).length,3) for s in 'LR'],'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length,'knee z %.2f'%PB['shinL'].head.z)
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('gr_cam',((2.60,Y0-1.45,1.25),(0.0,Y0+0.08,0.32),36))))

@ex
def hug_a_ball():
    # Hug_A_Ball: hips low close to the floor, an exercise ball between the legs, feet flat, knees over the ankles; hug the ball with both arms and let the back round over it
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('longissimus','iliocostalis','multifidus'),('gluteus maximus','adductor magnus','rhomboid','transverse part of&trapezius'),through=ERECT); RB_=0.275; bl=_fitball(RB_); B=Vector((0,Y0-0.345,RB_)); floor_mat(Y0-0.05,1.7,1.10)
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(26+4*e),'X'); move('pelvis',(0,Y0+0.20-0.01*e,0.315-0.055*e)); c=7+3*e
        for b,k in (('spine1',1.0),('spine2',1.1),('spine3',1.0),('chest',0.6)): rot(b,R(c*k),'X')
        rot('neck',R(0*e-2),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.375,Y0-0.18,0.080),(sgn*0.55,-0.75,0.9),(sgn*0.42,-0.84,-0.36)); _clav(s,sgn,-14,0)
        upd(); N={s:Vector((sgn*0.70,-0.66,0.28)) for sgn,s in ((1,'L'),(-1,'R'))}; F={s:Vector((-sgn*0.8,-0.25,-0.25)) for sgn,s in ((1,'L'),(-1,'R'))}; _ball_hands(B,RB_,N,F,{s:(sgn*1.0,0.1,0.25) for sgn,s in ((1,'L'),(-1,'R'))})
        if OPT.get('gdbg'): print('HB %.2f'%p,'leg',round((PB['footL'].head-PB['thighL'].head).length,3),'arm %.3f'%(PB['handL'].head-PB['upperL'].head).length,'sh',tuple(round(v,2) for v in PB['upperL'].head),'knee',tuple(round(v,2) for v in PB['shinL'].head))
        return {}
    def update(st_,p): bl.location=B
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hb_cam',((2.30,Y0-1.55,1.15),(0.0,Y0-0.05,0.38),39))))

@ex
def pyramid():
    # Pyramid: roll the trunk forward over an exercise ball until the hips rest on its top and are the highest point; hands and feet on the floor, the back hangs loose
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); activate(('longissimus','iliocostalis','multifidus'),('gluteus maximus','long head of biceps femoris','semitendinosus','latissimus dorsi'),through=ERECT); RB_=0.275; bl=_fitball(RB_); C_={}
    def pose(p):
        e=smooth(p); d=0.11*(1-e); reset(); rot('pelvis',R(98+7*e),'X'); move('pelvis',(0,Y0+d,2*RB_+0.160-0.062*(1-e))); c=4+4*e
        for b,k in (('spine1',0.8),('spine2',1.1),('spine3',1.1),('chest',0.8)): rot(b,R(c*k),'X')
        rot('neck',R(-14+26*e),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): f=-44; _ball_leg(s,sgn,(sgn*0.20,Y0+0.445,BZ0+0.012),f,x_out=0.06,pole=(0.9,-0.3,-0.5),toe=(sgn*0.05,-1,0))
        sm=_shmid(); C_.setdefault('HY',None)
        for sgn,s in ((1,'L'),(-1,'R')): _flat_palm(s,sgn,Vector((sgn*0.21,Y0-0.50,0.05)),Vector((sgn*0.10,-1,0)).normalized(),Vector((0,0,-1)),lambda r:r.z-0.022,(sgn*0.6,1.0,0.6),(0,1,0),bar=(1,0,0))
        if OPT.get('gdbg'): print('PY %.2f'%p,'leg',round((PB['footL'].head-PB['thighL'].head).length,3),'arm',round((PB['handL'].head-PB['upperL'].head).length,3),'sh',tuple(round(v,2) for v in sm),'head z %.2f'%PB['head'].tail.z)
        return dict(d=d)
    def update(st_,p): bl.location=(0,Y0-0.045+st_['d']*0.5,RB_)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('py_cam',((2.75,Y0-1.05,1.15),(0.0,Y0-0.10,0.42),35))))

@ex
def spinal_stretch():
    # Spinal_Stretch: sitting on a chair, hands behind the head, elbows out, chin down; twist to one side a few times, then lean forward and take the elbow down inside the knee, return
    OPT.setdefault('pronfix',1); YH=Y0+0.08; _seat_chair(YH+0.24); activate(('longissimus','iliocostalis','multifidus','rhomboid','latissimus dorsi'),('external oblique','internal oblique','transverse part of&trapezius'),through=ERECT)
    TW=[(0.0,0.0),(0.10,1.0),(0.17,0.45),(0.24,1.0),(0.31,0.45),(0.38,1.0),(0.60,1.10),(0.70,1.10),(0.92,0.0),(1.0,0.0)]; LN=[(0.0,0.0),(0.38,0.0),(0.60,1.0),(0.71,1.0),(0.90,0.0),(1.0,0.0)]
    def pose(p):
        t=p%1.0; w=_keys(TW,t); l=_keys(LN,t); _sit_chair(YH,2+50*l,2+20*l); a=R(-46)*w
        for b,k in (('spine1',0.18),('spine2',0.28),('spine3',0.28),('chest',0.26)): rot(b,a*k,(PB[b].tail-PB[b].head).normalized())
        rot('neck',R(12),'X'); upd()
        for sgn,s in ((1,'L'),(-1,'R')): h=PB['thigh'+s].head.copy(); leg(s,sgn,(sgn*0.27,h.y-0.44,0.076),(sgn*0.35,-1,0.6),(sgn*0.25,-0.90,-0.36))
        _hand_head('L',1,pole=(1.0,-0.35+0.1*l,0.1-0.5*l)); _hand_head('R',-1,pole=(1.0,-0.35-0.5*l,0.1-0.8*l))
        if OPT.get('gdbg'): print('SS %.2f'%t,'elbow R',tuple(round(v,2) for v in PB['fore1R'].head),'L',tuple(round(v,2) for v in PB['fore1L'].head),'knee L',tuple(round(v,2) for v in PB['shinL'].head),'chest y dir',tuple(round(v,2) for v in tf('chest').to_3x3()@Vector((0,-1,0))))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ss_cam',((1.75,YH-2.65,1.45),(0.0,YH-0.12,0.72),35))))

@ex
def on_your_back_quad_stretch():
    # On-Your-Back_Quad_Stretch: on the back at the edge of a flat bench, one leg and one arm over the side, the hand holds the top of the foot with the knee bent; press the foot into the hand, the thigh sinks lower
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); BT=0.44; YH=Y0; flat_bench(YH+0.30,BT,1.25,0.30,x=-0.085); activate(QUADS,HIPF)
    def pose(p):
        e=smooth(p); supine(BT+0.122,YH); rot('neck',R(6),'X'); upd(); h=PB['thighR'].head.copy(); leg('R',-1,(-0.13,YH-0.27,BT+0.080),(-0.1,-0.5,1),(-0.04,-0.93,-0.36))
        a=R(36+16*e); d=Vector((0.24,-math.cos(a),-math.sin(a))); f,top,an=_fold_leg('L',1,d,(0.10,0.3,-1),138+7*e); _clav('L',1,16,-6); m=_hold_foot('L',1,f,top,an,(0.9,0.3,-0.2),side=(-1,0,0),via=(0.9,0,-0.3))
        sR=PB['upperR'].head.copy(); hp=PB['thighR'].head.copy(); arm('R',-1,hp+Vector((0.02,0.10,0.125)),(-1,0.1,0.2),(0,0,-1),curl=FLAT,grab=False); _orient('R',Vector((0.75,-0.6,-0.1)),Vector((0.05,-0.1,-1)))
        if OPT.get('gdbg'): print('OB %.2f'%p,'reach %.3f miss %.3f'%m,'an',tuple(round(v,2) for v in an),'knee',tuple(round(v,2) for v in PB['shinL'].head),'sh',tuple(round(v,2) for v in PB['upperL'].head))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('ob_cam',((2.45,YH-1.15,1.25),(0.05,YH+0.12,0.42),38))))

def _vacuum_group():
    """rest-pose weights of the belly wall (skin, muscles and the filler under them): 1 at the navel, 0 at the ribs, the hip bones and the spine"""
    n=len(body.data.vertices); co=np.empty(n*3,np.float32); body.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); x,y,z=co[:,0],co[:,1],co[:,2]
    sm_=lambda v:v*v*(3-2*v); wz=sm_(np.clip((z-0.90)/0.13,0,1))*sm_(np.clip((1.23-z)/0.13,0,1)); wx=sm_(np.clip((0.165-np.abs(x))/0.10,0,1)); wy=np.clip((Y0+0.055-y)/0.115,0,1); w=wz*wx*wy; pi_=np.zeros(n,np.int32); body.data.attributes['pid'].data.foreach_get('value',pi_); bad=np.array([any(k in m for k in ('arm','hand','finger','forearm','radial','ulnar','shorts')) for m in meta['parts']])[pi_]; w[bad&(np.abs(x)>0.13)]=0
    vg=body.vertex_groups.new(name='vac'); q=np.round(w*40).astype(int)
    for k in range(1,41): vg.add(np.nonzero(q==k)[0].tolist(),k/40,'REPLACE')
    m=body.modifiers.new('vac','DISPLACE'); m.direction='Y'; m.space='LOCAL'; m.vertex_group='vac'; m.mid_level=0.0; m.strength=0.0
    while body.modifiers.find('vac')>0: bpy.context.view_layer.objects.active=body; body.modifiers.move(body.modifiers.find('vac'),0)
    return m
@ex
def stomach_vacuum():
    # Stomach_Vacuum: standing, hands on the hips; breathe out fully and draw the navel in toward the spine, hold, breathe in
    OPT.setdefault('pronfix',1); activate(('transversus abdominis','rectus abdominis'),('external oblique','internal oblique')); md=_vacuum_group(); VK=[(0.0,-0.28),(0.10,-0.28),(0.34,1.0),(0.78,1.0),(0.94,-0.28),(1.0,-0.28)]
    def pose(p):
        v=_keys(VK,p%1.0); _tall(dz=0.015,wx=0.15); rot('spine2',R(-1.5-1.5*max(0,-v)*3+1.0*max(0,v)),'X'); rot('neck',R(-2),'X'); upd(); _waist_hand('L',1); _waist_hand('R',-1); return dict(v=v)
    def update(st_,p): md.strength=0.085*st_['v']
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sv_cam',((2.15,Y0-1.15,1.22),(0.0,Y0+0.0,1.08),42))))

@ex
def worlds_greatest_stretch():
    # Worlds_Greatest_Stretch: a deep lunge with the trunk upright; then the forearm of the same side to the floor next to the front foot, the other palm on the floor; then both palms beside the foot, the front leg straightens with the toes up
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); floor_mat(Y0+0.05,2.0,0.90); activate(('long head of biceps femoris&left','semitendinosus&left','semimembranosus&left'),('gluteus maximus&left','iliacus&right','psoas&right','rectus femoris&right','adductor magnus&left','gastrocnemius&left')); FA=(0.13,Y0-0.33); RT=(-0.12,Y0+0.49)
    KA=[(0.0,1.0),(0.20,1.0),(0.36,0.0),(0.86,0.0),(1.0,1.0)]; KC=[(0.0,0.0),(0.54,0.0),(0.70,1.0),(1.0,1.0)]
    def mix(a,b,c,t):      # a = upright lunge, b = forearm on the floor, c = front leg straight
        ka=_keys(KA,t); kc=_keys(KC,t)*(1-ka); kb=1-ka-kc; return [x*ka+y*kb+z*kc for x,y,z in zip(a,b,c)]
    def pose(p):
        t=p%1.0; py,pz,ln,cv,nk,fp,lz=mix((0.075,0.455,4,0,-2,0,0.080),tuple(OPT.get('wg_b',(0.06,0.425,86,5,-20,0,0.080))),tuple(OPT.get('wg_c',(0.20,0.64,100,5,-4,26,0.095))),t); reset(); rot('pelvis',R(ln),'X'); fo=1-_keys(KA,t); fc=_keys(KC,t)*fo; move('pelvis',(OPT.get('wg_x',-0.06)*fo,Y0+py,pz)); rot('pelvis',R(OPT.get('wg_z',-24.0)*(fo-fc)+OPT.get('wg_zc',-8.0)*fc),'Z')      # the trunk goes down on the inner side of the front thigh, never through it
        for b in ('spine1','spine2','spine3','chest'): rot(b,R(cv),'X')
        rot('neck',R(nk),'X'); upd(); _ball_leg('R',-1,(RT[0],RT[1],0.012+BZ0+0.002),-58,x_out=0.04,pole=(0.05,-1,-0.5),toe=(-0.03,-1,0)); fv=_foot_vec(1,fp,0.05); leg('L',1,(FA[0],FA[1]+0.02*fp/26,lz),(0.15+OPT.get('wg_k',1.2)*fo,-1,0.45),tuple(fv)); aim('toeL',tuple(Vector(fv)+Vector((0,0,0.30))))
        upd()
        for sgn,s in ((1,'L'),(-1,'R')):      # the left hand goes over the knee to the inner side of the front foot, then over the toes to its outer side
            hp=PB['thigh'+s].head.copy(); A=(hp+Vector((sgn*0.125,0.02,0.185)),Vector((sgn*1.0,0.35,0.1)),Vector((-sgn*0.10,-1,-0.35)),Vector((-sgn,0,0)))
            if s=='L': B=(Vector((-0.06,FA[1]-0.20,0.060)),Vector((0.45,1.0,-0.6)),Vector((-0.25,-1,-0.02)),Vector((0,0,-1))); C=(Vector((0.265,FA[1]-0.10,0.055)),Vector((0.6,0.8,0.5)),Vector((0.15,-1,0)),Vector((0,0,-1)))
            else: B=(Vector((-0.27,FA[1]-0.12,0.055)),Vector((-0.6,0.8,0.5)),Vector((-0.10,-1,0)),Vector((0,0,-1))); C=(Vector((-0.10,FA[1]-0.06,0.055)),Vector((-0.6,0.8,0.5)),Vector((-0.05,-1,0)),Vector((0,0,-1)))
            ka=_keys(KA,t); kc=_keys(KC,t)*(1-ka); kb=1-ka-kc; W,po,hd,pn=[a*ka+b*kb+c*kc for a,b,c in zip(A,B,C)]; b1=4*ka*(1-ka); b2=4*kb*kc; W+=(Vector((0.02,-0.30,0.17))*b1 if t<0.5 else Vector((0.14,-0.04,0.06))*b1)+Vector((0.0,-0.13,0.15))*b2 if s=='L' else Vector((-0.10,-0.10,0.0))*b1+Vector((0,0,0.05))*b2; arm(s,sgn,W,tuple(po),tuple(pn),curl=FLAT,grab=False,via=(sgn*0.6,-0.5,-0.3) if ka>0.5 else None); _orient(s,hd.normalized(),pn.normalized())
        if OPT.get('gdbg'): C_,nt_=_caps(); A_,B_=_v(PB['thighL'].head.lerp(PB['shinL'].head,0.45))[None],_v(PB['shinL'].head)[None]; print('WGT %.2f'%t,'front thigh in the trunk %.0f mm'%(1000*_pen(A_,B_,C_[:nt_-1],0.068)[0]),'shin %.0f'%(1000*_pen(_v(PB['shinL'].head)[None],_v(PB['footL'].head)[None],C_[:nt_-1],0.05)[0]))
        if OPT.get('gdbg'): print('WG %.2f'%t,'leg',[round((PB['foot'+s].head-PB['thigh'+s].head).length,3) for s in 'LR'],'kneeR z %.2f'%PB['shinR'].head.z,'sh',tuple(round(v,2) for v in PB['upperL'].head),'arm',[round((PB['hand'+s].head-PB['upper'+s].head).length,3) for s in 'LR'],'elL',tuple(round(v,2) for v in PB['fore1L'].head))
        return {}
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('wg_cam',((2.70,Y0-1.30,1.25),(0.0,Y0+0.0,0.48),34))))

BELT=mat('beltc',(0.62,0.30,0.06),0.7) if False else mat('strapc',(0.62,0.30,0.06),0.7)
def _belt_foot(o,s,f,top,an,G,mid=None):
    """a belt round the instep of the foot; both tails run to the fists G (list of points)"""
    X=top.cross(f).normalized(); c=an+f*0.075; r=0.040; P=[c+X*r+top*0.010,c+top*0.052+X*0.020,c+top*0.052-X*0.020,c-X*r+top*0.010]
    if (G[0]-c).dot(X)<(G[1]-c).dot(X): P=P[::-1]
    _set_tube(o,[G[0]+(G[0]-P[0]).normalized()*0.06]+([mid[0]] if mid else [])+P+([mid[1]] if mid else [])+[G[1]+(G[1]-P[-1]).normalized()*0.06],rnd=0.03)

@ex
def quad_stretch_belt():
    # Quad_Stretch: on the side with a belt round the top foot; knee bent, the belt runs over the shoulder, both hands pull it past the head so the foot comes to the buttock and the hip extends
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); YH=Y0-0.03; floor_mat(YH+0.04,2.2,0.80); activate(QUADS,HIPF); st=_tube('beltq',0.0075,BELT)
    def pose(p):
        e=smooth(p); _on_side(YH,0.190); rot('spine2',R(5),'X'); rot('spine3',R(6),'X'); rot('neck',R(-2),'X'); hR=PB['thighR'].head.copy(); d=Vector((-0.80,-0.58,(0.092-hR.z)/0.42)).normalized(); aim('thighR',d); aim('shinR',Vector((0.25,-0.97,-0.02))); aim('footR',Vector((-0.80,-0.55,0.0)))
        a=R(6+22*e); d=Vector((math.sin(a),-math.cos(a),0.03)).normalized(); f,top,an=_fold_leg('L',1,d,(1,0.2,0),112+28*e); upd(); G={}
        for sgn,s,c,po in ((1,'L',Vector((-0.03+0.02*e,YH+0.77+0.05*e,0.47)),(-0.8,0.1,0.6)),(-1,'R',Vector((-0.11+0.02*e,YH+0.82+0.05*e,0.36)),(-1.0,0.05,0.05))): G[s]=arm(s,sgn,c,po,(0,0,-1),bar=(c-an).normalized(),curl=(0.9,1.1,0.8))
        if OPT.get('gdbg'): print('QB %.2f'%p,'an',tuple(round(v,2) for v in an),'sh',tuple(round(v,2) for v in PB['upperL'].head),tuple(round(v,2) for v in PB['upperR'].head),'G',tuple(round(v,2) for v in G['L']),tuple(round(v,2) for v in G['R']))
        return dict(f=f,top=top,an=an,G=[G['L'],G['R']])
    def update(st_,p): _belt_foot(st,'L',st_['f'],st_['top'],st_['an'],st_['G'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('qb_cam',((1.75,YH-1.75,1.65),(0.0,YH+0.12,0.22),38))))

@ex
def hip_flexor_quad_belt():
    # Intermediate_Hip_Flexor_and_Quad_Stretch: face down, a belt round one foot; knee bent, both hands pull the belt over the shoulders so the knee and the hip come off the floor
    OPT.setdefault('pronfix',1); OPT.setdefault('hinge',1); YH=Y0-0.45; floor_mat(Y0+0.05,2.2,0.80); activate(QUADS,HIPF); st=_tube('belth',0.0075,BELT)
    def pose(p):
        e=smooth(p); _prone_lie(YH,8+4*e,-14); upd(); a=R(4+20*e); f,top,an=_fold_leg('L',1,(0.03,math.cos(a),math.sin(a)-0.02),(0,0,1),92+28*e); G={}
        for sgn,s in ((1,'L'),(-1,'R')): sh=PB['upper'+s].head.copy(); c=Vector((sgn*0.135+0.02,sh.y-0.24-0.02*e,sh.z+0.20+0.015*e)); G[s]=arm(s,sgn,c,(sgn*0.8,-0.6,0.25),(0,0.3,-1),bar=(c-an).normalized(),curl=(0.9,1.1,0.8))
        if OPT.get('gdbg'): print('HF %.2f'%p,'an',tuple(round(v,2) for v in an),'G',tuple(round(v,2) for v in G['L']),'sh',tuple(round(v,2) for v in PB['upperL'].head),'knee',tuple(round(v,2) for v in PB['shinL'].head),'head top',tuple(round(v,2) for v in PB['head'].tail))
        return dict(f=f,top=top,an=an,G=[G['L'],G['R']])
    def update(st_,p): _belt_foot(st,'L',st_['f'],st_['top'],st_['an'],st_['G'])
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('hf_cam',((2.55,Y0-1.35,1.30),(0.0,Y0+0.0,0.26),36))))
