# ======================= batch 42 (2026-12-20)
def _bpost(x,y,h=1.55,thin=False):
    """steel post on a base plate, for anchoring bands; thin: a round pole a fist can close round"""
    if thin: cyl('bpole',(x,y,0.06),(x,y,h),0.02,STEEL)
    else: box('bpost',(x,y,h/2),(0.08,0.08,h),STEEL)
    box('bpbase',(x,y,0.03),(0.40,0.40,0.06),STEEL); box('bpring',(x,y,h-0.10),(0.10,0.10,0.03),BOLT)
def _cuff():
    return dict(c=cyl('bcuff',(0,0,0),(0,0,0.06),0.05,PAD),s=cyl('bcs',(0,0,0),(0,0,1),0.007,BANDM))
def _cuff_set(K,s,A):
    """ankle cuff on leg s and a band from the cuff's face toward the anchor A"""
    a=PB['shin'+s].tail.copy(); sd=(PB['shin'+s].tail-PB['shin'+s].head).normalized(); setcyl(K['c'],a-sd*0.075,a-sd*0.015)
    m=a-sd*0.045; m=m+((A-m)-(A-m).dot(sd)*sd).normalized()*0.052; setcyl(K['s'],m,A)

@ex
def band_cross_body_lateral_raise():
    # Band_Cross_Body_Lateral_Raise: the band under the left foot, its end in the right hand hanging diagonally in front of the body; pull
    # the arm out and up along the diagonal to shoulder height with the torso still, left hand on the waist; lower along the same line
    activate(('acromial part of deltoid&right',),('clavicular part of deltoid&right','supraspinatus&right','descending part of trapezius right'))
    H=_trx_handle('cbh')
    def pose(p):
        e=smooth(p); reset(); stand_legs(); spine(2); g={}; sh=PB['upperR'].head.copy()
        d0=Vector((0.16,-0.36,-0.92)).normalized(); d1=Vector((-0.97,-0.22,0.02)).normalized(); d=d0.slerp(d1,e) if hasattr(d0,'slerp') else (d0*(1-e)+d1*e).normalized()
        L=OPT.get('cb2_L',0.55); g['R']=arm('R',-1,sh+d*L,(-0.3,0.6,-0.4+0.5*e),Vector((0.3,1.0,0.0)).lerp(Vector((0,0,-1)),e))
        _waist_hand('L',1)
        return dict(g=g,ka=KA['R'].copy(),ft=_band_feet(True,0.0)['L'])
    def update(st_,p): _trx_set(H,st_['g']['R'],st_['ka'],st_['ft'],0.09)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('cb2_cam',((1.85,Y0-2.85,1.45),(0.0,Y0-0.05,1.0),38))))

def _rot_band(external):
    OPT.setdefault('pronfix',1)
    if external: activate(('infraspinatus&right','teres minor&right'),('scapular spinal part of deltoid&right','transverse part of trapezius right'))
    else: activate(('subscapularis&right','sternocostal head of pectoralis major right'),('clavicular part of deltoid&right','teres major&right','latissimus dorsi&right'))
    sx=1 if external else -1; PX=sx*OPT.get('rb_px',0.95); PY=Y0-0.30; H=_trx_handle('rbh'); C_={}
    _bpost(PX,PY)
    def pose(p):
        e=smooth(p); reset(); stand_legs(wx=0.17); spine(2); g={}; lu,lf=_arm_len(); sh=PB['upperR'].head.copy()
        E_=sh+Vector((-0.02,-0.08,-lu))
        phi=R(40-90*e) if external else R(-75+112*e)
        g['R']=_rotation('R',-1,phi,E_,lf)
        if 'z' not in C_: C_['z']=PB['fore1R'].head.z
        shL=PB['upperL'].head.copy(); arm('L',1,shL+Vector((0.10,0.01,-0.56)),(0.3,1.0,0.0),(-1,0,0),grab=False)
        return dict(g=g,ka=KA['R'].copy())
    def update(st_,p):
        A=Vector((PX-sx*0.045,PY,C_['z'])); _trx_set(H,st_['g']['R'],st_['ka'],A,0.08)      # band choked round the post at elbow height
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rb_cam',((-1.85,Y0+2.55,1.70),(0.0,Y0-0.10,1.05),40) if external else ((1.05,Y0-3.05,1.75),(0.0,Y0-0.15,1.05),40))))

@ex
def external_rotation_with_band():
    # External_Rotation_with_Band: band choked round a post at elbow height, left side to it, the end in the right hand, elbow pinned to the
    # side at 90 deg; start with the hand across the front and rotate the forearm out, return
    return _rot_band(True)

@ex
def internal_rotation_with_band():
    # Internal_Rotation_with_Band: band round a post at elbow height, right side to it, the end in the right hand, elbow pinned at the side
    # at 90 deg; start with the forearm pointing toward the post and rotate it in across the abdomen, return
    return _rot_band(False)

def _leg_band(mode):
    """standing on the right leg, band from a low post to a cuff on one ankle: ext = facing the post, straight leg back; flex = back to
    the post, knee up to 90 deg; abd = left side to the post, band on the right ankle, straight leg out to the side"""
    if mode=='ext': activate(('gluteus maximus&left',),('long head of biceps femoris&left','semitendinosus&left','semimembranosus&left'))
    elif mode=='flex': activate(('iliacus&left','psoas&left','rectus femoris left'),('tensor fasciae&left','sartorius&left'))
    else: activate(('gluteus medius&right','gluteus minimus&right','tensor fasciae&right'),('gluteus maximus&right',))
    if mode=='ext': PX,PY=0.0,Y0-OPT.get('lb_py',0.55)
    elif mode=='flex': PX,PY=0.12,Y0+0.62
    else: PX,PY=OPT.get('lb_ax',0.55),Y0-OPT.get('lb_ay',0.25)
    _bpost(PX,PY,thin=True); K=_cuff(); AZ=0.16
    def pose(p):
        e=smooth(p); reset(); g={}
        if mode=='abd':
            spine(2); leg('L',1,(0.13,Y0-0.02,0.068),(0.25,-1,0.15),(0.10,-0.93,-0.36))
            hip=PB['thighR'].head.copy(); a=R(OPT.get('lb_a0',3)+OPT.get('lb_rng',38)*e); L=0.84
            an=hip+Vector((-math.sin(a)*L,0.0,-math.cos(a)*L)); an.z=max(an.z,0.075); leg('R',-1,an,(-0.25,-1,0.15),(-0.10,-0.93,-0.30))
            shL=PB['upperL'].head.copy(); g['L']=arm('L',1,Vector((PX,PY,shL.z-0.30)),(0.4,0.8,-0.6),(0,-1,0),bar=(0,0,1)); _waist_hand('R',-1)
            return dict(g=g,s='R')
        if mode=='ext':
            move('pelvis',(0,Y0+0.02,ZH-0.01)); rot('pelvis',R(OPT.get('lb_lean',10)),'X'); spine(4); rot('neck',R(-6),'X')
        else:
            move('pelvis',(0,Y0,ZH-0.03)); spine(2)
        leg('R',-1,(-0.12,Y0-0.02,0.068),(-0.25,-1,0.15),(-0.10,-0.93,-0.36))
        hip=PB['thighL'].head.copy()
        if mode=='ext': he=R(OPT.get('lb_h0',-4)+OPT.get('lb_rng',34)*e); kf=R(OPT.get('lb_kf',9))
        else: he=R(-(4+86*e)); kf=R(4+86*e)
        ph=he+kf; kn=hip+Vector((0.0,math.sin(he),-math.cos(he)))*0.41; an=kn+Vector((0.0,math.sin(ph),-math.cos(ph)))*0.36; an.x=0.12; an.z=max(an.z,0.075)
        pf=ph*(OPT.get('lb_fk',0.45) if mode=='ext' else 1.0); fd=Vector((0.06,-0.93*math.cos(pf)+0.36*math.sin(pf),-0.93*math.sin(pf)-0.36*math.cos(pf)))      # the foot pitches less than the leg in the kick back: following it the toes dug 32 mm into the floor
        leg('L',1,an,(0.15,-1,-0.25),fd)
        if mode=='ext':
            for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,Vector((PX,PY,OPT.get('lb_hz',1.15)+sgn*0.06)),(sgn*0.8,0.6,-0.6),Vector((-sgn,0,0)),bar=(0,0,1))      # both fists round the pole, one above the other
        else:
            for sgn,s in ((1,'L'),(-1,'R')): _waist_hand(s,sgn)
        return dict(g=g,s='L')
    def update(st_,p): _cuff_set(K,st_['s'],Vector((PX,PY+(0.025 if mode=='ext' else -0.025 if mode=='flex' else 0.0),AZ))+(Vector((-0.025,0,0)) if mode=='abd' else Vector((0,0,0))))
    cam={'ext':((2.95,Y0+0.15,1.25),(0.0,Y0-0.15,0.85),38),'flex':((2.75,Y0-1.85,1.25),(0.0,Y0+0.10,0.80),38),'abd':((0.85,Y0-3.05,1.20),(0.15,Y0-0.10,0.75),40)}[mode]
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('lb_cam',cam)))

@ex
def hip_extension_with_bands():
    # Hip_Extension_with_Bands: band from the bottom of a post to one ankle, facing the post holding it; head and chest up, move the banded
    # leg back as far as possible with the knee straight, return
    return _leg_band('ext')

@ex
def hip_flexion_with_band():
    # Hip_Flexion_with_Band: band from the bottom of a post to one ankle, facing away from the post; head and chest up, raise the knee to
    # 90 deg, pause, return
    return _leg_band('flex')

@ex
def band_hip_adductions():
    # Band_Hip_Adductions: band round a post, left side to it, the right foot through the band at the ankle, holding the post; keeping the
    # knee straight raise the right leg out to the side as far as possible, return
    return _leg_band('abd')

@ex
def seated_band_hamstring_curl():
    # Seated_Band_Hamstring_Curl: band anchored low in front, sitting on a bench a couple of feet away with the band behind the ankles, legs
    # straight; bend the knees to bring the feet back toward the bench, leaning back a little, pause, return
    activate(('long head of biceps femoris','short head of biceps femoris','semitendinosus','semimembranosus'),('gastrocnemius','gracilis','sartorius','popliteus'))
    BT=0.44; YH=Y0+0.02; flat_bench(YH+0.42,BT); C_={}
    st={k:cyl('shs'+k,(0,0,0),(0,0,1),0.007,BANDM) for k in ('L','R','x','bL','bR')}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,YH,BT+0.12)); spine(-OPT.get('sh_lean',4)); rot('neck',R(4),'X'); g={}
        kf=R(OPT.get('sh_k0',6)+OPT.get('sh_rng',84)*e); ta=R(OPT.get('sh_ta0',2)-OPT.get('sh_ta1',12)*e)      # knees rise a little as they bend (leaning back keeps the feet off the floor)
        for sgn,s in ((1,'L'),(-1,'R')):
            hip=PB['thigh'+s].head.copy(); kn=hip+Vector((sgn*0.02,-math.cos(ta),-math.sin(ta)))*0.41; sd=Vector((0,-math.cos(ta+kf),-math.sin(ta+kf)))
            ant=Vector((0,sd.z,-sd.y)); an=kn+sd*0.39; leg(s,sgn,an,(sgn*0.05,-0.3,1.0),(ant*0.92+sd*0.38).normalized())      # foot square to the shin, toes up when the leg is straight (it pointed down along the shin; user)
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*OPT.get('sh_dep',8)),'Y'); hip=PB['thigh'+s].head.copy(); arm(s,sgn,Vector((sgn*OPT.get('sh_hx',0.162),hip.y+OPT.get('sh_hy',0.16),BT+OPT.get('sh_hz',0.03))),(sgn*1.0,0.4,0.0),(-sgn,0,-0.3),bar=(0,1,0))      # fists round the side edges of the bench beside the hips, palms toward the bench (pdir straight down lay along the forearm: the twist fell to -81, past full supination)
        if 'A' not in C_: C_['A']=Vector((0,PB['shinL'].tail.y-OPT.get('sh_ad',0.85),0.22)); _bpost(0,C_['A'].y-0.05,0.40)
        an={s:PB['shin'+s].tail.copy() for s in 'LR'}; bk={s:(PB['shin'+s].tail-PB['shin'+s].head).normalized() for s in 'LR'}; ft={s:(PB['foot'+s].tail-PB['foot'+s].head).normalized() for s in 'LR'}
        return dict(an=an,bk=bk,ft=ft)
    def update(st_,p):
        A=C_['A']; side={}; back={}
        for sgn,s in ((1,'L'),(-1,'R')):
            a=st_['an'][s]-st_['bk'][s]*0.05; sd=st_['bk'][s]; pst=Vector((0,-sd.z,sd.y)).normalized()      # back of the ankle, the calf side of the shin (from the foot it flipped to the front of the ankle; user)
            side[s]=a+Vector((sgn*0.06,0,0)); back[s]=a+pst*0.06
            setcyl(st[s],A,side[s]); setcyl(st['b'+s],side[s],back[s])
        setcyl(st['x'],back['L'],back['R'])      # the loop runs round the outside of each ankle and across behind both
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sh_cam',((2.55,Y0-1.65,1.15),(0.0,Y0-0.30,0.45),40))))

@ex
def hip_lift_with_band():
    # Hip_Lift_with_Band: lying on the back in a rack with a band pegged down on both sides and lying across the hips, knees bent and feet
    # flat; drive the hips up against the band, squeeze, lower
    r=glute_bridge(); pose0=r['pose']; C_={}
    seg=[cyl('hlb%d'%i,(0,0,0),(0,0,1),0.009,BANDM) for i in range(3)]
    def pose(p):
        st_=pose0(p); hp=(PB['thighL'].head+PB['thighR'].head)/2; co=_skin_co()
        m=(np.abs(co[:,0])<0.17)&(np.abs(co[:,1]-hp.y)<0.04); top=float(co[m,2].max()) if m.any() else hp.z+0.12
        st_['hp']=Vector((0,hp.y,top+0.01)); return st_
    def update(st_,p):
        H=st_['hp']
        if 'peg' not in C_:
            C_['y']=H.y
            for sx in (1,-1): box('hlpeg',(sx*0.55,H.y,0.06),(0.06,0.06,0.12),STEEL); box('hlrb',(sx*0.55,H.y,0.015),(0.10,0.60,0.03),STEEL)
            C_['peg']=1
        y=C_['y']; a=Vector((0.55,y,0.10)); b=Vector((-0.55,y,0.10)); l=Vector((0.17,H.y,H.z-0.03)); r_=Vector((-0.17,H.y,H.z-0.03))
        setcyl(seg[0],a,l); setcyl(seg[1],l,r_); setcyl(seg[2],r_,b)
    r.update(pose=pose,update=update); return r

@ex
def band_skull_crusher():
    # Band_Skull_Crusher: lying on a bench with a band fixed low behind the head, holding it with the upper arms vertical and the elbows bent;
    # extend the elbows to straighten the arms with the upper arms still, pause, return
    OPT.setdefault('sk_fixpole',1); OPT.setdefault('sk_thmin',9); n0={o.name for o in bpy.data.objects}; r=skull_crusher()
    for o in [o for o in bpy.data.objects if o.name not in n0 and o.name.split('.')[0] in ('barbell','sleeve','collar','plate','hub','clip','ezgL','ezgR','ezmid','ezoL','ezoR','bar')]: bpy.data.objects.remove(o,do_unlink=True)
    st={s:cyl('bsk'+s,(0,0,0),(0,0,1),0.008,BANDM) for s in 'LR'}; C_={}
    def update(st_,p):
        g=st_['g']
        if 'A' not in C_:
            C_['A']=Vector((0,Y0+OPT.get('bk_ay',1.05),0.08)); _bpost(0,C_['A'].y+0.05,0.30)
        for s in 'LR': setcyl(st[s],g[s],C_['A'])      # each end of the band from a fist down to the low anchor behind the head
    r.update(update=update); return r

@ex
def band_single_leg_glute_bridge():
    # Band_Single_Leg_Glute_Bridge: on the back, left foot planted by the hips, right leg raised straight up with a band over its foot, the
    # ends pressed to the floor by the hands beside the hips; drive the hips up through the left heel to a straight line, pause, lower
    r=single_leg_glute_bridge(); pose0=r['pose']; up0=r['update']
    st={k:cyl('sgb'+k,(0,0,0),(0,0,1),0.008,BANDM) for k in ('L','R','x')}
    def pose(p):
        st_=pose0(p); Tp=tf('pelvis').to_3x3(); up_=(Tp@Vector((0,0,1))).normalized(); fw_=(Tp@Vector((0,-1,0))).normalized()
        ld=(fw_*OPT.get('sgb_lf',0.97)+up_*OPT.get('sgb_lu',0.24)+Vector((0.02,0,0))).normalized()
        aim('thighR',ld); aim('shinR',ld); aim('footR',(up_*0.95-ld*0.30).normalized())      # right leg straight up, sole to the ceiling (the bent knee of the plain bridge put the band through the leg)
        hip=PB['thighL'].head.copy()
        for sgn,s in ((1,'L'),(-1,'R')):
            arm(s,sgn,Vector((sgn*OPT.get('sgb_hx',0.30),hip.y+OPT.get('sgb_hy',0.06),0.055)),(sgn*1.0,0.2,0.5),(0,0,-1),curl=FLAT,grab=False); flat_hand(s,(sgn*0.05,-1,0.0))      # hands pressing the band ends to the floor beside the hips
        upd(); st_['hd']={s:PB['hand'+s].head.lerp(PB['middle1'+s].head,0.5).copy() for s in 'LR'}
        a=PB['footR'].head.copy(); b=PB['toeR'].head.copy(); kn=PB['shinR'].head.copy()
        n=(a-kn); fd=(b-a).normalized(); n=(n-n.dot(fd)*fd).normalized()      # sole normal: along the shin (knee -> ankle), square to the foot; the old cross-product normal flipped sides as the foot turned
        st_['so']=(a.lerp(b,0.50)+n*0.035,a.lerp(b,0.50)); return st_
    def update(st_,p):
        up0(st_,p); top,mid=st_['so']; hd=st_['hd']
        l=top+Vector((0.06,0,0)); r_=top+Vector((-0.06,0,0))
        setcyl(st['L'],hd['L'],l); setcyl(st['R'],hd['R'],r_); setcyl(st['x'],l,r_)      # band over the sole of the raised foot, ends under the hands
        if OPT.get('sgbdbg'):
            co=_skin_co()
            for k,(A,B) in (('L',(hd['L'],l)),('R',(hd['R'],r_))):
                pts=np.array([tuple(A.lerp(B,u)) for u in np.linspace(0.08,0.92,24)]); d=np.sqrt(((co[None,:,:]-pts[:,None,:])**2).sum(-1)).min(1); print('SGB',k,'min dist %.3f'%float(d.min()),'at u %.2f'%float(np.linspace(0.08,0.92,24)[int(d.argmin())]))
    r.update(pose=pose,update=update); return r
