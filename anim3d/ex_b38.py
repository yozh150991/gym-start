# ======================= batch 39 (2026-12-20)
WOOD=mat('wood',(0.42,0.26,0.13),0.55)
def _torus(name,c,axis,R_,r_,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r_,major_segments=48,minor_segments=12,location=c)
    o=bpy.context.object; o.name=name; o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler(); o.data.materials.append(m)
    for pl in o.data.polygons: pl.use_smooth=True
    return o
def _trx_handle(name):
    """suspension-strap handle: a short grip, two short straps from its ends to an apex, one strap from the apex up to the anchor"""
    return dict(h=cyl(name+'h',(0,0,0),(0,0,0.13),RB,RUB),a=cyl(name+'a',(0,0,0),(0,0,1),0.006,CAB),b=cyl(name+'b',(0,0,0),(0,0,1),0.006,CAB),s=cyl(name+'s',(0,0,0),(0,0,1),0.009,CAB))
def _trx_set(H,c,ax,A,apex=0.20):
    ax=Vector(ax).normalized(); up=(Vector(A)-c).normalized(); ap=c+up*apex
    setcyl(H['h'],c-ax*0.065,c+ax*0.065); setcyl(H['a'],c-ax*0.065,ap); setcyl(H['b'],c+ax*0.065,ap); setcyl(H['s'],ap,A)

@ex
def mixed_grip_chin():
    # Mixed_Grip_Chin: bar grabbed a little wider than the shoulders, left palm forward (overhand), right palm toward the face (underhand);
    # pull up until the chin clears the bar, lower to a dead hang
    BZ=2.30; _pullbar(BZ); GX=OPT.get('mg_gx',0.25)
    activate(('latissimus dorsi','biceps brachii','teres major','brachialis'),('rhomboid','ascending part of&trapezius','brachioradialis','scapular spinal part of deltoid','infraspinatus'))
    place_=_pull_body(BZ,Y0+0.01,0.07,OPT.get('mg_top',0.12),0,-8)
    def pose(p):
        e=smooth(p); place_(e); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*e)),'Y')
            if s=='L': g[s]=arm(s,sgn,(sgn*GX,Y0-0.02,BZ),(sgn*1.0,0.3,-0.5),(0,-1,0),bar=(1,0,0))      # overhand, as pull_up
            else: g[s]=arm(s,sgn,(sgn*GX,Y0-0.02,BZ),(sgn*0.35,-1.0,-0.4),(0,1,0),bar=(1,0,0),via=(0,-1,0.2))      # underhand, as chin_up
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('mg_cam',((2.75,Y0-2.55,1.55),(0.0,Y0,1.45),36))))

@ex
def gironda_sternum_chins():
    # Gironda_Sternum_Chins: shoulder-width underhand grip, chest out and leaning back the whole time; pull with the spine arched and the
    # head back until the lower chest meets the bar, lower to a hang
    BZ=2.30; _pullbar(BZ); GX=OPT.get('gs_gx',0.20)
    activate(('latissimus dorsi','teres major','rhomboid','biceps brachii'),('brachialis','ascending part of&trapezius','transverse part of&trapezius','scapular spinal part of deltoid','infraspinatus'))
    L0,L1=OPT.get('gs_l0',-8),OPT.get('gs_l1',-32)
    def legs(e):
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.03,-0.18-0.22*e,-1)); aim('shin'+s,(0,0.30-0.15*e,-1)); aim('foot'+s,(0,-0.45,-0.9))      # legs swing a little forward as the body leans back
    def pose(p):
        e=smooth(p); lean=L0+(L1-L0)*e; sy=Y0-0.02+OPT.get('gs_y0',0.03)+OPT.get('gs_dy',0.11)*e
        def at(pz):
            reset(); move('pelvis',(0,Y0,pz)); rot('pelvis',R(lean),'X'); rot('spine3',R(-OPT.get('gs_arch',10)*e),'X'); rot('neck',R(-OPT.get('gs_neck',24)*e),'X'); legs(e); return _shmid().z
        z_hang=BZ-0.585; _bisect(at,0.6,2.0,z_hang+(BZ-OPT.get('gs_top',0.08)-z_hang)*e)
        P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,sy-_shmid().y,0))); legs(e); g={}      # shoulders placed behind the bar: the chest comes to it
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(-sgn*(16-12*e)),'Y')
            g[s]=arm(s,sgn,(sgn*GX,Y0-0.02,BZ),(sgn*0.35,-1.0+1.2*e,-0.4-0.6*e),(0,1,0),bar=(1,0,0),via=(0,-1,0.2))      # elbows come down and back beside the ribs
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('gs_cam',((2.95,Y0-1.75,1.60),(0.0,Y0+0.05,1.45),36))))

@ex
def ring_dips():
    # Ring_Dips: a gymnastic ring in each hand, arms locked out above them; bend the elbows to lower until the upper arms pass level,
    # no swinging, press back up to straight arms
    HB=1.12; YB=Y0; RR=0.09
    activate(('triceps brachii','sternocostal head of pectoralis major'),('clavicular part of&deltoid','anconeus','serratus anterior','rectus abdominis'))
    TL=R(OPT.get('rd_tilt',35))
    for sx in (1,-1):
        u=Vector((sx*math.sin(TL),0,math.cos(TL))); G=Vector((sx*0.25,YB,HB))
        _torus('ring',G+u*RR,(math.cos(TL),0,-sx*math.sin(TL)),RR,0.014,WOOD)      # grip at the bottom of the ring, its top tipped out: the forearm rises inside the ring's upper arc and the strap runs outside the arm (upright, the ring cut 13 mm into the forearm and the strap through the arm)
        T=G+u*(2*RR+0.012); box('strap',(T.x,YB,(T.z+3.2)/2),(0.004,0.038,3.2-T.z),CAB,None,0.001)
        box('buckle',(T.x,YB,T.z+0.12),(0.012,0.045,0.03),STEEL,None,0.002)
    def legs():
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,(sgn*0.04,-0.30,-1)); aim('shin'+s,(0,1,-0.55)); aim('foot'+s,(0,0.35,-1))
    def pose(p):
        e=smooth(p); lean=R(18-14*e); tz=HB+0.27+(0.56-0.27)*e; ty=YB-0.05*(1-e)
        def at(pz):
            reset(); rot('pelvis',lean,'X'); move('pelvis',(0,ty,pz)); legs(); return _shmid().z
        _bisect(at,0.3,2.0,tz)
        d=ty-_shmid().y; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,d,0))); legs(); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*0.25,YB,HB),(sgn*0.15,1.0,-0.15),(-sgn,0,0),bar=(0,1,0))
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=tuple(OPT.get('rd_cam',((2.55,Y0-2.35,1.45),(0.0,Y0,1.10),40))))

@ex
def inverted_row_with_straps():
    # Inverted_Row_with_Straps: straps hung from a rack, the ends held overhand, body straight and hanging back from them on the heels with
    # the arms extended; pull the chest up to the hands squeezing the shoulder blades, lower under control
    BZ=OPT.get('is_bz',0.98); AZ=2.20
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','teres major','infraspinatus','rectus abdominis','gluteus maximus'))
    HEEL=Vector((0,Y0-0.55,0.075)); BY=[None]
    for sx in (1,-1): box('upr',(sx*0.62,0,AZ/2+0.08),(0.07,0.07,AZ+0.16),STEEL); box('ubase',(sx*0.62,0,0.03),(0.12,0.70,0.06),STEEL)
    xb=box('xbar',(0,0,AZ+0.04),(1.31,0.07,0.07),STEEL); posts=[o for o in bpy.data.objects if o.name.startswith(('upr','ubase'))][-4:]+[xb]
    H={s:_trx_handle('ish'+s) for s in 'LR'}
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,0.5)); rot('neck',R(10),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('foot'+s,(0,-0.45,0.89))
        upd(); an=(PB['footL'].head+PB['footR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(HEEL-an))
    def pose(p):
        e=smooth(p)
        if BY[0] is None:
            def f(b): body(b); return BZ-_shmid().z
            _bisect(f,R(-89),R(-35),0.14); BY[0]=_shmid().y-0.11
        def g_(b): body(b); return (Vector((0,BY[0],BZ))-_shmid()).length
        _bisect(g_,R(-89),R(-35),0.545+(0.17-0.545)*e)
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*0.28,BY[0],BZ),(sgn*0.6,0.1,-1.0),(0,-1,0),bar=(1,0,0))
        return dict(g=g,by=BY[0])
    def update(st_,p):
        y=st_['by']
        for o in posts: o.location.y=y
        for sgn,s in ((1,'L'),(-1,'R')): _trx_set(H[s],Vector((sgn*0.28,y,BZ)),(1,0,0),Vector((sgn*0.28,y,AZ)),0.16)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('is_cam',((2.75,Y0-1.15,1.45),(0.0,Y0+0.30,0.65),40))))

@ex
def suspended_row():
    # Suspended_Row: straps hung from a high anchor, a handle in each hand, lean back with the body straight and the arms extended toward
    # the anchor; row the chest up to the handles, pause, lower back under control
    A=Vector((0,Y0-OPT.get('sr_ad',1.30),OPT.get('sr_az',2.35))); HEEL=Vector((0,Y0+0.05,OPT.get('sr_hz',0.078)))      # 6.8 cm left the leaned-back feet 15 mm under the floor
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','scapular spinal part of deltoid'),('biceps brachii','brachialis','teres major','infraspinatus','rectus abdominis','gluteus maximus'))
    for sx in (1,-1): box('upr',(sx*0.60,A.y,A.z/2+0.06),(0.07,0.07,A.z+0.12),STEEL); box('ubase',(sx*0.60,A.y,0.03),(0.12,0.90,0.06),STEEL)
    box('xbar',(0,A.y,A.z+0.05),(1.27,0.07,0.07),STEEL); box('anch',(0,A.y,A.z+0.0),(0.04,0.04,0.06),BOLT)
    H={s:_trx_handle('srh'+s) for s in 'LR'}; C_={}
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-OPT.get('sr_neck',8)),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head+Vector((sgn*0.03,0,0))); aim('foot'+s,(sgn*0.10,-0.93,-0.36))
        upd(); an=(PB['footL'].head+PB['footR'].head)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+(HEEL-an))
        return (_shmid()-A).length
    def pose(p):
        e=smooth(p); r0=OPT.get('sr_r0',0.545); r1=OPT.get('sr_r1',0.21)
        if 'LS' not in C_: C_['LS']=body(R(-OPT.get('sr_b0',38)))-r0      # strap length set by the start lean
        _bisect(body,R(-70),R(5),C_['LS']+r0+(r1-r0)*e); g={}; ax={}
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); d=(sh-A).normalized(); gp=A+d*C_['LS']+Vector((-sgn*0.02,0,0))      # shoulder, hand and anchor in line: the strap pulls along the arm
            g[s]=arm(s,sgn,gp,(sgn*0.30,1.0,-0.8),(-sgn,0,0)); ax[s]=KA[s].copy()      # neutral grip, palms facing; no bar axis: near the top it ran along the forearm and the twist flipped (-171); the handle follows the knuckle line
        return dict(g=g,ax=ax)
    def update(st_,p):
        for s in 'LR': _trx_set(H[s],st_['g'][s],st_['ax'][s],A)
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sr_cam',((2.85,Y0-0.95,1.45),(0.0,Y0+0.05,1.05),32))))

@ex
def suspended_push_up():
    # Suspended_Push-Up: straps anchored high above, a handle in each hand, body in a rigid plank close to parallel to the floor with the
    # arms extended; bend the elbows to lower the chest between the handles, press back up
    OPT.setdefault('pronfix',1); floor_mat(Y0+0.10)
    activate(('pectoralis major','triceps brachii'),('clavicular part of&deltoid','anconeus','serratus anterior','rectus abdominis','transversus abdominis'))
    HZ=OPT.get('sp_hz',0.32); HX=OPT.get('sp_hx',0.30); TY=Y0+0.62; C_={}; H={s:_trx_handle('sph'+s) for s in 'LR'}
    def body(beta):
        reset(); rot('pelvis',beta,'X'); move('pelvis',(0,Y0,ZH)); rot('neck',R(-14),'X'); rot('head',R(-6),'X')
        for sgn,s in ((1,'L'),(-1,'R')): aim('thigh'+s,PB['thigh'+s].tail-PB['thigh'+s].head); aim('foot'+s,(0,-0.30,-0.95)); aim('toe'+s,(0,-1,0.15))
        upd(); toe=(PB['toeL'].tail+PB['toeR'].tail)/2; P=PB['pelvis'].head.copy(); move('pelvis',P+Vector((0,TY-toe.y,OPT.get('toe_z',0.046)-toe.z)))
        return _shmid().z
    hi=HZ+OPT.get('sp_hi',0.50); lo=HZ+OPT.get('sp_lo',0.18)
    def pose(p):
        e=smooth(p)
        if 'HY' not in C_: _bisect(body,R(30),R(89),hi); C_['HY']=_shmid().y-0.02
        _bisect(body,R(30),R(89),hi+(lo-hi)*e); g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,(sgn*HX,C_['HY'],HZ),(sgn*0.55,1.0,0.35),(0,1,0),bar=(1,0,0))      # palm toward the feet: pdir off the vertical forearm
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')): c=Vector((sgn*HX,C_['HY'],HZ)); _trx_set(H[s],c,(1,0,0),c+Vector((sgn*OPT.get('sp_ax',0.25),-OPT.get('sp_af',1.10),2.5)),0.10)      # anchor ahead of the head: straight up, the straps ran through the shoulders
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sp_cam',((2.55,Y0-1.85,1.15),(0.0,Y0+0.10,0.45),46))))

@ex
def weighted_bench_dip():
    # Weighted_Bench_Dip: one bench behind for the hands (edge, shoulder width, arms straight), the heels up on a second bench in front so
    # the legs are about level, a plate on the thighs; bend the elbows to lower slowly, press back up
    BT=0.45; OPT.setdefault('bd_az',BT+0.075); OPT.setdefault('bd_lk',OPT.get('wb_lk',0.985)); OPT.setdefault('bd_ae',1.0); C2={}      # user: the front bench moved: with the legs set straight at the top the dropping hips pulled the heels off their mark; now straight at the bottom, the heel point fixed
    r=bench_dips(); pose0=r['pose']
    b2=[box('bench2',(0,0,BT-0.04),(1.10,0.40,0.08),PAD)]+[box('b2leg',(sx*0.45,0,(BT-0.08)/2),(0.06,0.30,BT-0.08),STEEL) for sx in (1,-1)]
    plate=cyl('wplate',(0,0,0),(0,0,0.03),OPT.get('wb_r',0.14),IRON); hub=cyl('whub',(0,0,0),(0,0,0.034),0.045,BOLT)
    def pose(p):
        st_=pose0(p); t=(PB['thighL'].tail-PB['thighL'].head+PB['thighR'].tail-PB['thighR'].head).normalized()
        m=(PB['thighL'].head+PB['thighL'].tail+PB['thighR'].head+PB['thighR'].tail)/4+t*OPT.get('wb_t',0.14)
        up=Vector((0,0,1)); up=(up-up.dot(t)*t).normalized(); co=_skin_co(); rel=co-np.array(m[:],dtype=np.float32); u_=np.array(up[:],dtype=np.float32)
        h=rel@u_; rad=np.linalg.norm(rel-np.outer(h,u_),axis=1); sel=(rad<OPT.get('wb_r',0.14))&(h>-0.05)&(h<OPT.get('wb_hmax',0.13))
        hz=float(h[sel].max()) if sel.any() else OPT.get('wb_pz',0.15)-0.015
        st_['pl']=(m+up*(hz+0.016),up)      # plate lies on the highest skin under its disc, every frame (a fixed offset left it floating above the thighs; user)
        if 'ank' not in C2: C2['ank']=(PB['footL'].head.y+PB['footR'].head.y)/2
        st_['ank']=C2['ank']; return st_
    def update(st_,p):
        c,u=st_['pl']; setcyl(plate,c-u*0.015,c+u*0.015); setcyl(hub,c-u*0.017,c+u*0.017)
        for o in b2: o.location.y=st_['ank']+OPT.get('wb_by',-0.17)
    r.update(pose=pose,update=update,cam=tuple(OPT.get('wb_cam',((2.85,Y0-1.05,1.30),(0.0,Y0-0.40,0.50),34)))); return r

@ex
def standing_leg_curl():
    # Standing_Leg_Curl: standing at the machine, torso bent forward 30-45 deg, hands on the handles, front of the right thigh against the
    # thigh pad and the roller just above the heel; curl the right heel up toward the glute, lower slowly; the left leg supports
    activate(('biceps femoris&right','semitendinosus&right','semimembranosus&right'),('gastrocnemius&right','gracilis&right','sartorius&right','popliteus&right'))
    C_={}; st=Stack(Y0-0.85,0.0,1.55,x0=0.10)
    lv=beam('slv',(0,0,0),(0,0,1),0.04,STEEL); roll=cyl('sroll',(0,0,0),(0,0,0.22),0.05,PAD); piv=cyl('spiv',(0,0,0),(0,0,0.06),0.03,BOLT)
    tp=box('stpad',(0,0,0),(0.20,0.06,0.20),PAD); tb=beam('stpb',(0,0,0),(0,0,1),0.04,STEEL); post=beam('spost',(0,0,0),(0,0,1),0.07,STEEL)
    hp={s:cyl('shp'+s,(0,0,0),(0,0,0.13),RB,RUB) for s in 'LR'}; hb=beam('shb',(0,0,0),(0,0,1),0.04,STEEL); hpost=beam('shpost',(0,0,0),(0,0,1),0.06,STEEL)
    base=box('sbase',(0,0,0.03),(0.7,1.0,0.06),STEEL)
    FP=OPT.get('sc_fp',0.15); box('sfplat',(0.12,Y0+0.0,FP/2),(0.24,0.36,FP),PAD,None,0.004)      # support foot on a raised step: level with the floor, the hanging right foot dug into the base
    def body():
        reset(); move('pelvis',(0,Y0,ZH+FP-OPT.get('sc_dz',0.03))); rot('pelvis',R(OPT.get('sc_pt',14)),'X'); spine(OPT.get('sc_lean',24)); rot('neck',R(-22),'X')
        leg('L',1,(0.11,Y0+0.02,FP+0.068),(0.25,-1,0.2),(0.12,-0.93,-0.36))
    def pose(p):
        e=smooth(p); body(); ph=R(OPT.get('sc_k0',6)+OPT.get('sc_rng',100)*e)
        sd=Vector((0,math.sin(ph),-math.cos(ph))); n=Vector((0,math.cos(ph),math.sin(ph)))
        aim('thighR',(-0.03,0.02,-1)); aim('shinR',sd+Vector((-0.03,0,0))); aim('footR',0.85*(-n)+0.45*sd)
        kn=PB['shinR'].head.copy(); an=PB['shinR'].tail.copy()
        if 'H' not in C_:
            sh=_shmid(); C_['H']=Vector((0,sh.y-OPT.get('sc_hy',0.34),sh.z-OPT.get('sc_hz',0.34))); C_['K']=kn.copy()
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,C_['H']+Vector((sgn*0.21,0,0)),(sgn*0.8,0.4,-0.5),(-sgn,0,0),bar=(0,0,1))      # upright handles, palms in
        Q=an-sd*OPT.get('sc_ru',0.08)+n*OPT.get('sc_rn',0.075)
        return dict(g=g,Q=Q,ph=ph,kn=kn)
    def update(st_,p):
        K=C_['K']; Q=st_['Q']; X=-0.17
        PV=Vector((K.x+X+0.06,K.y,K.z)); setcyl(piv,PV+Vector((-0.03,0,0)),PV+Vector((0.03,0,0)))
        setbeam(lv,PV+Vector((-0.03,0,0)),Vector((PV.x-0.03,Q.y,Q.z)),up=(1,0,0)); setcyl(roll,Vector((PV.x-0.03,Q.y,Q.z)),Vector((Q.x+0.09,Q.y,Q.z)))
        T=Vector((K.x,K.y-OPT.get('sc_tp',0.105),K.z+0.13)); tp.location=T; setbeam(tb,Vector((T.x,T.y-0.03,T.z)),Vector((T.x,K.y-0.55,T.z)),up=(1,0,0))
        setbeam(post,Vector((PV.x-0.06,K.y,0.05)),Vector((PV.x-0.06,K.y,K.z+0.05)),up=(1,0,0))
        Hc=C_['H']; setbeam(hb,Hc+Vector((-0.30,0,-0.08)),Hc+Vector((0.30,0,-0.08)),up=(0,1,0)); setbeam(hpost,Vector((0,Hc.y,0.05)),Hc+Vector((0,0,-0.08)),up=(1,0,0))
        for sgn,s in ((1,'L'),(-1,'R')): setcyl(hp[s],Hc+Vector((sgn*0.21,0,-0.08)),Hc+Vector((sgn*0.21,0,0.07)))
        base.location=Vector((0.0,(K.y+Hc.y)/2,0.03)); st.set(0.30*(st_['ph']-R(6))/R(100))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('sc_cam',((-2.85,Y0+0.85,1.35),(0.0,Y0-0.10,0.85),36))))

@ex
def reverse_hyperextension():
    # Reverse_Hyperextension: lying face down on the top pad with the hips off its back edge, hands on the handles, feet between the ankle
    # pads; swing the straight legs back and up until level with the body (no over-extension), lower back to hanging
    activate(('gluteus maximus',),('long head of biceps femoris','semitendinosus','semimembranosus','longissimus','iliocostalis','multifidus'),through=ERECT)
    PT=OPT.get('rh_pt',1.02); rz=PT+0.115; C_={}
    pad=box('rpad',(0,0,PT-0.04),(0.40,0.80,0.08),PAD); fr=[beam('rfr%d'%i,(0,0,0),(0,0,1),0.06,STEEL) for i in range(2)]; base=box('rbase',(0,0,0.03),(0.60,1.20,0.06),STEEL)
    lv={s:beam('rlv'+s,(0,0,0),(0,0,1),0.04,STEEL) for s in 'LR'}; rb=cyl('rrb',(0,0,0),(0,0,0.40),0.045,PAD); rf=cyl('rrf',(0,0,0),(0,0,0.40),0.045,PAD)
    pv={s:cyl('rpv'+s,(0,0,0),(0,0,0.05),0.035,BOLT) for s in 'LR'}; br={s:beam('rbr'+s,(0,0,0),(0,0,1),0.05,STEEL) for s in 'LR'}
    hd={s:cyl('rhd'+s,(0,0,0),(0,0,0.13),RB,RUB) for s in 'LR'}; hbr={s:beam('rhb'+s,(0,0,0),(0,0,1),0.035,STEEL) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(90),'X'); move('pelvis',(0,Y0,rz)); rot('neck',R(-OPT.get('rh_neck',14)),'X'); rot('head',R(-6),'X')
        a=R(OPT.get('rh_a0',6)+OPT.get('rh_rng',82)*e); k=R(OPT.get('rh_k',8)); b=a+k
        for sgn,s in ((1,'L'),(-1,'R')):
            aim('thigh'+s,(sgn*0.03,math.sin(a),-math.cos(a))); aim('shin'+s,(sgn*0.02,math.sin(b),-math.cos(b)))
            aim('foot'+s,Vector((0,-math.cos(b),-math.sin(b)))*0.6+Vector((0,math.sin(b),-math.cos(b)))*0.8)
        if 'E' not in C_:
            C_['E']=(PB['thighL'].head.y+PB['thighR'].head.y)/2-OPT.get('rh_edge',0.07); C_['HP']=(PB['thighL'].head+PB['thighR'].head)/2; sh=_shmid()
            C_['H']=Vector((0,sh.y-OPT.get('rh_hy',0.22),PT-OPT.get('rh_hz',0.16)))
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): g[s]=arm(s,sgn,C_['H']+Vector((sgn*0.25,0,0)),(sgn*0.25,0.8,0.6),(-sgn,0,0),bar=(0,1,0))      # handles along the pad, palms in; elbows toward the feet (pointing out they forced the forearm to -31 supination)
        an=(PB['shinL'].tail+PB['shinR'].tail)/2; post=Vector((0,math.cos(b),math.sin(b))); sd=Vector((0,math.sin(b),-math.cos(b)))
        return dict(g=g,Qb=an+post*OPT.get('rh_rp',0.075)-sd*0.02,Qf=an-post*OPT.get('rh_rp',0.075)-sd*0.02)
    def update(st_,p):
        E=C_['E']; HP=C_['HP']; pad.location=Vector((0,E-0.40,PT-0.04))
        setbeam(fr[0],Vector((0,E-0.40,0.05)),Vector((0,E-0.40,PT-0.08)),up=(1,0,0)); base.location=Vector((0,E-0.30,0.03))
        for sgn,s in ((1,'L'),(-1,'R')):
            P_=Vector((sgn*0.26,HP.y,HP.z)); setcyl(pv[s],P_-Vector((sgn*0.025,0,0)),P_+Vector((sgn*0.025,0,0)))
            setbeam(br[s],Vector((sgn*0.26,E-0.05,PT-0.06)),P_,up=(1,0,0)); setbeam(lv[s],P_,Vector((sgn*0.22,st_['Qb'].y,st_['Qb'].z)),up=(1,0,0))
            setbeam(hbr[s],C_['H']+Vector((sgn*0.25,0.07,0)),Vector((sgn*0.18,C_['H'].y+0.07,PT-0.07)),up=(1,0,0))
            setcyl(hd[s],C_['H']+Vector((sgn*0.25,-0.065,0)),C_['H']+Vector((sgn*0.25,0.065,0)))
        for o,q in ((rb,st_['Qb']),(rf,st_['Qf'])): setcyl(o,Vector((-0.20,q.y,q.z)),Vector((0.20,q.y,q.z)))
        setbeam(fr[1],Vector((0,E-0.40,PT-0.10)),Vector((0,E-0.05,PT-0.10)),up=(1,0,0))
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('rh_cam',((2.95,Y0+1.35,1.55),(0.0,Y0-0.05,0.85),34))))

@ex
def wrist_roller():
    # Wrist_Roller: standing, a wrist roller held overhand with the arms straight out in front, parallel to the floor, the rope unwound;
    # roll the weight up by turning the wrists, then lower it back by unrolling, only the forearms moving
    OPT.setdefault('pronfix',1)
    activate(('flexor carpi','extensor carpi radialis','extensor carpi ulnaris','flexor digitorum superficialis'),('brachioradialis','palmaris longus','extensor digitorum right','extensor digitorum left','clavicular part of&deltoid'))
    rl=cyl('wroll',(0,0,0),(0.5,0,0),RB,KNURL); coil=cyl('wcoil',(0,0,0),(0.06,0,0),0.02,CAB); rope=cable((0,0,0),(0,0,1),0.004)
    wp=cyl('wpl',(0,0,0),(0,0,0.03),0.115,IRON); wh=cyl('whub',(0,0,0),(0,0,0.034),0.03,BOLT); C_={}
    def pose(p):
        e=smooth(p); reset(); spine(3); stand_legs(); g={}; lu,lf=_arm_len()
        w=R(OPT.get('wr_amp',30))*math.sin(2*math.pi*OPT.get('wr_n',2)*e)      # both wrists turn the roller together, out and back
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); f=Vector((-sgn*OPT.get('wr_in',0.0),-1,-0.03)).normalized(); E_=sh+f*lu
            _pin_arm(s,sgn,E_,f,lf,(0,0,-1),sq=0.0,bar=(1,0,0),curl=CURL_RING,bend=(0,0,-1))
            ka=(PB['index0'+s].head-PB['little0'+s].head).normalized(); rot('hand'+s,-w,ka*sgn); upd(); g[s]=grip(s)
        return dict(g=g,e=e)
    def update(st_,p):
        g=st_['g']; c=(g['L']+g['R'])/2; ax=(g['L']-g['R']).normalized(); setcyl(rl,c-ax*0.25,c+ax*0.25)
        rr=0.02+0.012*st_['e']; setcyl(coil,c-ax*0.03,c+ax*0.03); coil.scale=(rr/0.02,rr/0.02,coil.scale[2])
        if 'L0' not in C_: C_['L0']=c.z-OPT.get('wr_z0',0.12)
        L=C_['L0']-OPT.get('wr_up',0.70)*st_['e']; top=c+Vector((0,-rr,0)); bot=Vector((top.x,top.y,c.z-L))
        setcyl(rope,top,bot); setcyl(wp,bot+Vector((0,-0.015,0)),bot+Vector((0,0.015,0))); setcyl(wh,bot+Vector((0,-0.017,0)),bot+Vector((0,0.017,0)))      # plate hangs on edge from the rope through its hub
    return dict(F=0.0,pose=pose,update=update,cam=tuple(OPT.get('wr_cam',((2.45,Y0-2.25,1.35),(0.0,Y0-0.30,0.95),40))))
