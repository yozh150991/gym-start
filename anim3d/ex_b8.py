# ex_b8.py — batch 8 (exec'd by ex_an.py after ex_b7.py; shares its globals)
# World: body faces -Y in rest; Y0/ZH = hip-root y/z. Rules: RULES.md (twcheck, jdbg foot contact, hgcheck, check, close-ups).

def _rope_ends(rp,g,kn,tail=0.04):
    """rope halves from each fist to the knot; a short tail sticks out below the fist"""
    for s in 'LR': setcyl(rp[s],g[s]+(g[s]-kn).normalized()*tail,kn)

@ex
def rope_pushdown():
    # Triceps_Pushdown_-_Rope_Attachment: high pulley in front, neutral grip, elbows pinned; the rope ends spread at the bottom
    OPT.setdefault('pronfix',1)
    F=-0.005; ty=Y0-0.95; st=Stack(ty,F,2.25); pp=Vector((0,Y0-0.50,2.02)); pulley(pp); beam('arm',(0,ty,2.14),(0,pp.y+0.1,2.14),0.07,STEEL)
    activate(('long head of triceps brachii','lateral head of triceps brachii','medial head of triceps brachii','anconeus'),('extensor carpi ulnaris','spinal part of&deltoid'))
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); spine(OPT.get('rp_lean',14)); rot('neck',R(-9),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.14,Y0+0.03,0.068),(sgn*0.2,-1,0.2),(sgn*0.08,-0.93,-0.36))
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.03,0.0,-PB['upper'+s].bone.length)); th=R(OPT.get('rp_t0',110)-OPT.get('rp_rng',104)*e)
            f=Vector((0,-math.sin(th),-math.cos(th))); spread=OPT.get('rp_x0',-0.05)+OPT.get('rp_dx',0.10)*e      # hands together at the top, apart at the bottom
            pd=Vector((-sgn,0.35*e,0))      # neutral grip, turning slightly toward palms-back as the rope splits
            g[s]=arm(s,sgn,E_+f*0.297+Vector((sgn*spread,0,0)),(sgn*0.1,1,-0.5),pd,sq=0.04,bar=(0,math.cos(th),-math.sin(th)))      # knuckle line square to the forearm (a fixed vertical line went parallel to the forearm at the bottom and the wrist spun)
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(pp-m).normalized()*OPT.get('rp_kn',0.15)
        _rope_ends(rp,g,kn); setcyl(c1,kn,pp); L=(pp-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=F,pose=pose,update=update,cam=((3.10,Y0+1.15,1.55),(0.0,Y0-0.30,1.05),40))      # back three-quarter: triceps and the rope both visible

@ex
def rope_hammer_curl():
    # Cable_Hammer_Curls_-_Rope_Attachment: low pulley in front, neutral (palms-in) grip, elbows pinned to the sides
    F=-0.005; ty=Y0-1.05; st=Stack(ty,F,1.9); pp=Vector((0,ty+0.16,0.13)); pulley(pp); box('lowarm',(0,ty+0.08,0.06),(0.06,0.26,0.05),STEEL)
    activate(('brachioradialis','brachialis','biceps brachii'),('extensor carpi radialis','flexor carpi','clavicular part of&deltoid'))
    rp=_rope(); c1=cable((0,0,0),(0,0,1)); L0=[None]
    def pose(p):
        e=smooth(p); reset(); spine(4); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            leg(s,sgn,(sgn*0.14,Y0-0.02,0.068),(sgn*0.2,-1,0.2),(sgn*0.08,-0.93,-0.36))
            sh=PB['upper'+s].head.copy(); E_=sh+Vector((sgn*0.022,-0.025,-PB['upper'+s].bone.length)); th=R(OPT.get('hc_t0',22)+OPT.get('hc_rng',112)*e)
            f=Vector((0,-math.sin(th),-math.cos(th)))
            g[s]=arm(s,sgn,E_+f*0.30+Vector((-sgn*OPT.get('hc_in',0.05),0,0)),(sgn*0.1,1,-0.6),Vector((-sgn,0,0)),sq=0.05*e,bar=(0,math.cos(th),-math.sin(th)))
        return dict(g=g)
    def update(st_,p):
        g=st_['g']; m=(g['L']+g['R'])/2; kn=m+(pp-m).normalized()*OPT.get('hc_kn',0.15)
        _rope_ends(rp,g,kn); setcyl(c1,kn,pp); L=(pp-kn).length
        if L0[0] is None: L0[0]=L
        st.set(max(0.0,L-L0[0]))
    return dict(F=F,pose=pose,update=update,cam=((-3.3,Y0-1.75,1.6),(0.0,Y0-0.38,0.98),47))

@ex
def low_cable_crossover():
    # Low_Cable_Crossover: low pulleys at the sides, slightly bent arms sweep from low and wide up to the front of the upper chest
    activate(('clavicular head of pectoralis major','sternocostal head of pectoralis major'),('clavicular part of&deltoid','short head of biceps brachii','serratus anterior'))
    TX=1.05; ty=Y0+0.15
    stw={sx:Stack(ty,0.0,2.30,x0=sx*TX) for sx in (1,-1)}
    PT={sx:Vector((sx*(TX-0.14),ty-0.12,OPT.get('lx_pz',0.20))) for sx in (1,-1)}
    for sx in (1,-1): pulley(tuple(PT[sx])); beam('pbr',(sx*(TX-0.14),ty-0.02,PT[sx].z-0.075),PT[sx]+Vector((0,0,-0.075)),0.03,STEEL)
    hd={s:cyl('h'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; cb={s:cable((0,0,0),(0,0,1)) for s in 'LR'}
    def pose(p):
        e=smooth(p); reset(); move('pelvis',(0,Y0+0.0,ZH-0.04)); spine(OPT.get('lx_lean',8)); rot('neck',R(-6),'X')
        leg('L',1,(0.13,Y0-0.24,0.068),(0.1,-1,0.2),(0.06,-0.93,-0.36)); leg('R',-1,(-0.13,Y0+0.24,0.068),(0,-1,0.15),(-0.06,-0.93,-0.36))
        g={}; th=R(OPT.get('lx_a0',62)-OPT.get('lx_rng',56)*e); Rr=OPT.get('lx_r',0.53)
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); el=R(OPT.get('lx_e0',-62)+OPT.get('lx_de',58)*e)      # arm elevation: from well below the shoulder to just below it
            w=sh+Vector((sgn*math.sin(th)*math.cos(el)*Rr,-math.cos(th)*math.cos(el)*Rr,math.sin(el)*Rr))
            pd=Vector((0,-1,0.1)).lerp(Vector((-sgn,0,0.7)),e)      # palms forward at the bottom, up and in at the top
            g[s]=arm(s,sgn,w,(sgn*0.6,0.6,-0.7),pd,sq=0.04)
        return dict(g=g)
    def update(st_,p):
        for sgn,s in ((1,'L'),(-1,'R')):
            gp=st_['g'][s]; ka=KA[s]; ka=ka if ka.z>0 else -ka; setcyl(hd[s],gp-ka*0.06,gp+ka*0.06); setcyl(cb[s],gp,PT[sgn])
            stw[sgn].set(0.22*smooth(p))
    return dict(F=0.0,pose=pose,update=update,cam=((2.15,Y0-3.05,1.45),(0.0,Y0-0.05,1.00),36))

@ex
def one_arm_pulldown():
    # One_Arm_Lat_Pulldown: lat-pulldown seat and thigh pads, one D-handle; the left (camera-side) arm pulls the elbow down to the ribs
    OPT.setdefault('pronfix',1)
    F=ZH-0.445; ty=Y0-1.05; H=2.25
    activate(('latissimus dorsi','teres major'),('rhomboid','ascending part of&trapezius','biceps brachii','brachialis','brachioradialis','spinal part of&deltoid'))
    box('seat',(0,Y0+0.03,F+0.31),(0.36,0.40,0.07),PAD); box('seatpost',(0,Y0+0.03,F+0.16),(0.07,0.07,0.26),STEEL)
    box('rail',(0,Y0-0.50,F+0.04),(0.08,1.30,0.06),STEEL)
    for y in (0.20,-1.05): box('foot',(0,Y0+y,F+0.025),(0.62,0.07,0.05),STEEL); [box('cap',(sx*0.31,Y0+y,F+0.025),(0.045,0.08,0.056),RUB) for sx in (1,-1)]
    for sx in (1,-1): cyl('roll',(sx*0.05,Y0-0.27,ZH+0.115),(sx*0.26,Y0-0.27,ZH+0.115),0.055,PAD)
    cyl('rollbar',(-0.26,Y0-0.27,ZH+0.115),(0.26,Y0-0.27,ZH+0.115),0.014,STEEL); box('rollpost',(0,Y0-0.27,(F+0.07+ZH+0.115)/2),(0.05,0.05,ZH+0.115-F-0.07),STEEL)
    st=Stack(ty,F,H); px=OPT.get('oa_px',0.14); py=Y0-0.06; pz=F+H-0.11
    beam('arm',(0,ty,F+H),(px,py+0.10,F+H),0.07,STEEL); pulley((px,py,pz)); cable((px,py+0.055,pz+0.055),(0,ty,pz+0.055))
    hdl=cyl('dh',(0,0,0),(0.12,0,0),RB,PAD); c1=cable((0,0,0),(0,0,1)); z0=[None]
    def pose(p):
        e=smooth(p); reset(); spine(-(4+8*e)); rot('chest',R(-4*e),'X'); rot('neck',R(6),'X'); rot('head',R(-6*(1-e)+2),'X')
        g={}
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.12,Y0-0.40,F+0.065),(sgn*0.1,-0.3,1))
        rot('clavL',R(-(14-24*e)),'Y'); sh=PB['upperL'].head.copy()
        top=Vector((px+0.02,Y0-0.05,sh.z+0.52)); bot=Vector((sh.x+0.12,sh.y-0.16,sh.z-0.04))
        w=top.lerp(bot,e)+Vector((0,-0.05*math.sin(math.pi*e),0))
        g['L']=arm('L',1,w,(1.0,0.3,-0.4-0.4*e),Vector((0,-1,0)).lerp(Vector((-0.5,-0.6,0)),e),sq=0.03,bar=(1,0,0))
        thR=PB['thighR']; knee=thR.tail.copy(); wr=thR.head.lerp(knee,OPT.get('oa_rk',0.42))+Vector((-0.02,0,OPT.get('oa_rz',0.18)))      # free hand resting on the right thigh, behind the thigh pad (at 0.72 it went 5 cm into the thigh and the pad)
        g['R']=arm('R',-1,wr,(-1.0,0.6,0.2),Vector((0,0,-1)),grab=False)
        return dict(g=g)
    def update(st_,p):
        gp=st_['g']['L']; ka=KA['L']; setcyl(hdl,gp-ka*0.06,gp+ka*0.06); setcyl(c1,gp,(px,py,pz))
        if z0[0] is None: z0[0]=gp.z
        st.set(max(0.0,z0[0]-gp.z))
    return dict(F=F,pose=pose,update=update,cam=((2.45,Y0+2.55,F+1.75),(0.0,Y0-0.30,F+1.02),49))

@ex
def db_rear_lunge():
    # Dumbbell_Rear_Lunge: the right foot steps back ~0.9 m and the body lowers until the rear knee is just off the floor; front shin near vertical
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','long head of biceps femoris','semitendinosus','gastrocnemius','soleus'))
    dbs={s:dumbbell(0.05,0.06,0.07) for s in 'LR'}
    def ss(a,b,x): t=max(0.0,min(1.0,(x-a)/(b-a))); return t*t*(3-2*t)
    def pose(p):
        e=smooth(p); reset()
        ky=ss(0.10,1.0,e); kz=ss(0.25,1.0,e); kf=ss(0.0,0.62,e)
        move('pelvis',(0,Y0+0.01+OPT.get('rl_dy',0.38)*ky,0.825-OPT.get('rl_dz',0.375)*kz)); rot('pelvis',R(-3*kz),'X'); g={}
        leg('L',1,(0.12,Y0-0.02,0.068),(0.15,-1,0.2),(0.07,-0.93,-0.36))
        a0=Vector((-0.12,Y0-0.02,0.068)); a1=Vector((-0.12,Y0+OPT.get('rl_back',0.93),OPT.get('rl_az',0.14))); a=a0.lerp(a1,kf)+Vector((0,0,0.07*math.sin(math.pi*kf)))
        fd=Vector((-0.07,-0.93,-0.36)).lerp(Vector((0,-OPT.get('rl_fy',0.75),-0.83)),ss(0.3,0.75,e))      # flat foot -> heel up on the ball of the foot
        leg('R',-1,tuple(a),(0,-1,-0.6*kz+0.2*(1-kz)),tuple(fd)); aim('toeR',Vector((0,-1,-0.3)).lerp(Vector((0,-1,0.02)),ss(0.4,0.8,e)))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*0.25,sh.y+0.0,_hang_z(sh,sgn*0.25,sh.y)),(sgn*0.3,1,0),(-sgn,0,0),sq=0.04)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((3.0,Y0-1.05,1.30),(0.0,Y0+0.35,0.78),35))

@ex
def front_squat():
    # Front_Squat_Clean_Grip: bar on the front delts against the throat, elbows high, torso upright; squat to parallel
    OPT.setdefault("devmax",50)
    activate(('rectus femoris','vastus','gluteus maximus'),('adductor magnus','rectus abdominis','longissimus','iliocostalis','soleus'),through=ERECT)
    bb=barbell(0.225,1.05,1)      # no rack: its base plate read as a bench behind the legs
    def pose(p):
        e=smooth(p); reset(); pz=0.82-OPT.get('fs_dz',0.34)*e; py=Y0+0.02+OPT.get('fs_dy',0.12)*e
        rot('pelvis',R(3+OPT.get('fs_hip',24)*e),'X'); move('pelvis',(0,py,pz)); rot('spine3',R(-OPT.get('fs_up',8)*e),'X'); rot('chest',R(-4*e),'X'); rot('neck',R(-6*e),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.20,Y0-0.04,0.068),(sgn*0.45,-1,0.1),(sgn*0.30,-0.88,-0.36))
        Tc=tf('chest'); T3=Tc.to_3x3(); c=Tc@Vector((0,-OPT.get('fs_y',0.17),OPT.get('fs_z',1.37))); ax=(T3@Vector((1,0,0))).normalized(); g={}
        def dbar(q):
            v=q-c; return (v-v.dot(ax)*ax).length-0.0145
        hd=(T3@Vector((0,1.0,OPT.get('fs_hu',0.25)))).normalized(); pn=(T3@Vector((0,-OPT.get('fs_hu',0.25),1.0))).normalized()      # fingers back toward the shoulder, palm up
        for sgn,s in ((1,'L'),(-1,'R')):      # clean grip: the bar lies across the fingers (not the palm), the palm sits in front of and below it,
            # the elbows point forward. v1 put the bar in the palm, so the fingers curled up over the top of the bar and the elbows went out sideways.
            rot('clav'+s,R(-sgn*OPT.get('fs_clav',8)),'Y')      # shoulders shrug up and forward: the delts form the shelf
            B=c+ax*sgn*OPT.get('fs_x',0.235); W=B-hd*OPT.get('fs_hl',0.105)-pn*0.026
            for _ in range(6):
                arm(s,sgn,W,T3@Vector((sgn*OPT.get('fs_px',0.12),OPT.get('fs_py',-1.0),OPT.get('fs_pz',-0.12))),pn,grab=False,roll=OPT.get('fs_roll',-40))
                aim('hand'+s,hd); upd()
                ka_,u_,w_=hand_frame(s); bd=(PB['hand'+s].tail-PB['hand'+s].head).normalized()
                w2=(w_-w_.dot(bd)*bd).normalized(); wp=(pn-pn.dot(bd)*bd).normalized(); rot('hand'+s,math.atan2(bd.dot(w2.cross(wp)),w2.dot(wp)),bd); upd()
                mb=PB['middle0'+s]; g_=dbar(mb.head.lerp(mb.tail,0.5))-0.010      # bar resting on the middle finger's first phalanx
                if abs(g_)<0.0015: break
                W=W+pn*g_
            for f_ in FING:      # fingers nearly straight under the bar, tips hooking slightly round it
                for k_,a_ in ((1,0.25),(2,0.35)): rot('%s%d%s'%(f_,k_,s),-sgn*a_,(PB['index0'+s].head-PB['little0'+s].head).normalized())
            g[s]=B
        return dict(g=g,c=c,ax=ax)
    def update(st_,p): place(bb,st_['c'],st_['ax'])
    return dict(F=0.0,pose=pose,update=update,cam=((2.30,Y0-2.10,1.40),(0.0,Y0+0.05,0.85),38))

def _place_axes(e,c,xd,zd):
    """orient a group so its local X runs along xd and local Z along zd (made square), origin at c"""
    zd=Vector(zd).normalized(); xd=Vector(xd); xd=(xd-xd.dot(zd)*zd).normalized(); yd=zd.cross(xd)
    e.location=c; e.rotation_euler=Matrix((xd,yd,zd)).transposed().to_euler()

def kettlebell(r=0.085):
    """kettlebell group: ball centred at the origin, handle along local X, local Z = ball -> handle"""
    e=group('kettlebell'); bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=32,ring_count=16); b=bpy.context.object; b.name='kbball'; b.data.materials.append(DBH); bpy.ops.object.shade_smooth(); attach(b,e)
    h=r*1.6; attach(cyl('kbh',(-0.078,0,h),(0.078,0,h),0.013,DBH),e)      # handle wide enough for the whole hand (0.11 put the side posts into the fingers)
    for sx in (1,-1): attach(cyl('kbpost',(sx*0.060,0,r*0.62),(sx*0.074,0,h+0.004),0.014,DBH),e)
    return e

@ex
def kb_swing():
    # One-Arm_Kettlebell_Swings: hip hinge with a straight arm; the bell swings from between the thighs to chest height; free arm relaxed
    floor_mat(Y0-0.05); OPT.setdefault('hingemax',45); OPT.setdefault('pronfix',1)
    activate(('gluteus maximus','long head of biceps femoris','semitendinosus','semimembranosus'),('longissimus','iliocostalis','adductor magnus','clavicular part of&deltoid','descending part of&trapezius'),through=ERECT)
    kb=kettlebell()
    def pose(p):
        e=smooth(p); reset(); h=1-e
        rot('pelvis',R(OPT.get('ks_hinge',70)*h),'X'); move('pelvis',(0,Y0+OPT.get('ks_dy',0.16)*h,0.815-OPT.get('ks_dz',0.11)*h)); rot('neck',R(-28*h),'X'); rot('head',R(-6*h),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.22,Y0-0.03,0.068),(sgn*0.4,-1,0.1),(sgn*0.20,-0.90,-0.36))
        g={}; th=R(OPT.get('ks_t0',-38)+OPT.get('ks_rng',128)*e); a=Vector((0,-math.sin(th),-math.cos(th)))
        sh=PB['upperL'].head.copy(); w=sh+a*OPT.get('ks_al',0.57); w.x=OPT.get('ks_x0',0.02)+OPT.get('ks_dx',0.08)*e
        g['L']=arm('L',1,w,(0.6,0.8,0.0),Vector((0,math.cos(th),-math.sin(th))),sq=0.03,bar=(1,0,0))
        tf_=R(-8+40*e); af=Vector((0,-math.sin(tf_),-math.cos(tf_))); shR=PB['upperR'].head.copy()
        g['R']=arm('R',-1,shR+af*0.55+Vector((-0.03,0,0)),(-0.3,1,0),Vector((1,0,0)),grab=False)
        return dict(g=g,a=a)
    def update(st_,p):
        gp=st_['g']['L']; a=st_['a']; _place_axes(kb,gp+a*0.136,(1,0,0),-a)
    return dict(F=0.0,pose=pose,update=update,cam=((3.10,Y0-0.70,1.05),(0.0,Y0+0.0,0.72),36))

@ex
def tbar_row():
    # T-Bar_Row_with_Handle: landmine bar pivoting on the floor behind; the lifter straddles it, hinged ~50 deg, and rows a V-handle to the chest
    OPT.setdefault('hingemax',40)
    YH=Y0+0.12; PZ=0.74; P=Vector((0,Y0+OPT.get('tb_py',1.30),0.05))      # long lever: the bar stays under the crotch at the top (pivot at 1.05 sent it through the abdomen)
    activate(('latissimus dorsi','rhomboid','transverse part of&trapezius','teres major','scapular spinal part of deltoid'),('biceps brachii','brachialis','brachioradialis','ascending part of&trapezius','longissimus','iliocostalis'))
    box('lmbase',(0,P.y+0.06,0.025),(0.30,0.30,0.05),STEEL); cyl('lmpin',(0,P.y,0.03),(0,P.y,0.09),0.03,STEEL)
    bar=cyl('tbar',(0,0,0),(0,0,1),0.0145,KNURL); slv=cyl('tslv',(0,0,0),(0,0,1),0.025,STEEL)
    plates=[cyl('tpl',(0,0,0),(0,0,0.03),OPT.get('tb_pr',0.17),IRON) for _ in range(2)]; hubs=[cyl('thub',(0,0,0),(0,0,0.034),0.045,BOLT) for _ in range(2)]
    grips={s:cyl('tg'+s,(0,0,0),(0,0,0.12),RB,PAD) for s in 'LR'}; xb=cyl('txb',(0,0,0),(0,0,1),0.011,STEEL); hk=cyl('thk',(0,0,0),(0,0,1),0.009,STEEL)
    RH=[None]
    def pose(p):
        e=smooth(p); reset(); rot('pelvis',R(OPT.get('tb_hip',50)),'X'); move('pelvis',(0,YH,PZ)); rot('spine3',R(-4),'X'); rot('neck',R(-22),'X')
        for sgn,s in ((1,'L'),(-1,'R')): leg(s,sgn,(sgn*0.25,Y0-0.03,0.068),(sgn*0.45,-1,0.1),(sgn*0.20,-0.90,-0.36))
        shm=_shmid(); T2=tf('spine2'); low=Vector((0,shm.y-0.02,shm.z-OPT.get('tb_drop',0.555))); high=T2@Vector((0,-OPT.get('tb_hf',0.36),OPT.get('tb_hz',0.98)))
        if RH[0] is None: RH[0]=(low-P).length
        H=P+(low.lerp(high,e)-P).normalized()*RH[0]; d=(H-P).normalized(); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            g[s]=arm(s,sgn,H+Vector((sgn*OPT.get('tb_gx',0.075),0,0)),(sgn*0.45,1.0,0.3),Vector((-sgn,0,0)),sq=0.05,bar=tuple(d))
        return dict(g=g,H=H,d=d)
    def update(st_,p):
        H=st_['H']; d=st_['d']; n=Vector((1,0,0)).cross(d).normalized()
        if n.z<0: n=-n
        r0=RH[0]+0.17; setcyl(bar,P,P+d*r0); setcyl(slv,P+d*r0,P+d*(r0+0.30))      # handle just inside the collar, plates beyond it
        for k,(pl,hb) in enumerate(zip(plates,hubs)): a_=r0+0.03+k*0.034; setcyl(pl,P+d*a_,P+d*(a_+0.03)); setcyl(hb,P+d*(a_-0.002),P+d*(a_+0.032))
        for sgn,s in ((1,'L'),(-1,'R')): gp=st_['g'][s]; setcyl(grips[s],gp-d*0.06-n*0.0,gp+d*0.06)
        gl,gr=st_['g']['L'],st_['g']['R']; setcyl(xb,gl-n*0.035,gr-n*0.035); setcyl(hk,(gl+gr)/2-n*0.035,(gl+gr)/2+n*0.030)
    return dict(F=0.0,pose=pose,update=update,cam=((2.45,Y0-1.45,1.55),(0.0,Y0+0.05,0.62),40))

def _cr(keys,u):
    """Catmull-Rom through keyframes [(u, value-or-tuple), ...] (non-uniform u); returns a float or a tuple"""
    us=[k[0] for k in keys]; vs=[k[1] if isinstance(k[1],tuple) else (k[1],) for k in keys]
    if u<=us[0]: r=vs[0]
    elif u>=us[-1]: r=vs[-1]
    else:
        i=max(j for j in range(len(us)-1) if us[j]<=u); u0,u1=us[i],us[i+1]; t=(u-u0)/(u1-u0); h=u1-u0
        def tan(j):
            if j==0 or j==len(us)-1: return tuple(0.0 for _ in vs[j])
            return tuple((vs[j+1][c]-vs[j-1][c])/(us[j+1]-us[j-1]) for c in range(len(vs[j])))
        m0=tan(i); m1=tan(i+1); t2=t*t; t3=t2*t
        r=tuple((2*t3-3*t2+1)*vs[i][c]+(t3-2*t2+t)*h*m0[c]+(-2*t3+3*t2)*vs[i+1][c]+(t3-t2)*h*m1[c] for c in range(len(vs[i])))
    return r if len(r)>1 else r[0]

def _foot_vec(sgn,phi,out=0.06):
    """floor-flat foot (FOOT_FLAT) pitched by phi degrees (+ toes up, - heel up)"""
    a=-R(phi); y,z=-0.93,-0.36; return (sgn*out,y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a))

@ex
def farmers_walk():
    # Farmers_Walk: heavy dumbbells at the sides, tall posture, short quick steps. One gait cycle over p 0..1 (cyclic, walking in place:
    # the stance foot moves back under the body as on a treadmill); assembled with 'cycle' (frames in order, repeated)
    activate(('flexor digitorum superficialis','flexor carpi','descending part of&trapezius','rectus abdominis'),('gluteus medius','gluteus maximus','external oblique','vastus','soleus','gastrocnemius','brachioradialis'))
    dbs={s:dumbbell(0.065,0.065,0.075) for s in 'LR'}
    YF=Y0-OPT.get('fw_f',0.19); YB=Y0+OPT.get('fw_b',0.17)
    def gait(t):
        t=t%1.0
        if t<0.6:
            y=YF+(YB-YF)*t/0.6
            if t<0.5: return y,0.068,(10*(1-t/0.08) if t<0.08 else 0.0)
            h=(t-0.5)/0.1; return y,0.068+0.13*math.sin(R(30*h)),-30*h      # heel rises about the ball of the foot
        s=(t-0.6)/0.4; sm=s*s*(3-2*s)
        return YB+(YF-YB)*sm,0.068+0.065*(1-s)+0.05*math.sin(math.pi*s),-30+40*sm
    def pose(p):
        t=p%1.0; reset(); bob=0.012*(1-math.cos(4*math.pi*t))/2; sway=0.012*math.sin(2*math.pi*t)
        move('pelvis',(sway,Y0+0.0,OPT.get('fw_z',0.81)+bob)); rot('pelvis',R(2*math.sin(2*math.pi*t)),'Z'); spine(-3); rot('neck',R(-2),'X'); g={}
        for sgn,s,ph in ((1,'L',0.0),(-1,'R',0.5)):
            y,z,phi=gait(t+ph); leg(s,sgn,(sgn*0.11,y,z),(sgn*0.15,-1,0.2),_foot_vec(sgn,phi))
        for sgn,s in ((1,'L'),(-1,'R')):
            rot('clav'+s,R(sgn*4),'Z')      # shoulders pulled down by the load
            sh=PB['upper'+s].head.copy(); g[s]=arm(s,sgn,(sgn*OPT.get('fw_hx',0.30),sh.y+0.01,_hang_z(sh,sgn*OPT.get('fw_hx',0.30),sh.y+0.01)),(sgn*0.3,1,0),(-sgn,0,0),sq=0.06)      # heads clear of the thighs (0.25: 26 mm into the leg)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=upd_db(dbs),cam=((2.40,Y0-2.30,1.25),(0.0,Y0+0.0,0.85),38))

@ex
def box_jump():
    # Front_Box_Jump: countermovement with the arms swung back, jump, tuck, soft landing on the box, stand tall; then step down
    # backward one foot at a time (p 1..2). Rendered over p 0..2 with psbox.txt and assembled in order ('seq').
    BH=OPT.get('bj_h',0.40); FE=Y0-0.40; box('jbox',(0,FE-0.25,BH/2),(0.60,0.50,BH),GREY,None,0.012)
    activate(('gluteus maximus','rectus femoris','vastus','gastrocnemius','soleus'),('long head of biceps femoris','semitendinosus','clavicular part of&deltoid','rectus abdominis'))
    Ys=Y0-0.05; Yb=FE-0.22; T=BH+0.068
    PEL=[(0.00,(Ys,0.825,0)),(0.22,(Ys+0.10,0.63,40)),(0.36,(Ys-0.06,0.86,8)),(0.48,(Ys-0.28,1.06,22)),(0.62,(Yb+0.10,BH+0.64,30)),(0.74,(Yb+0.12,BH+0.57,38)),(1.00,(Yb,BH+0.825,0)),
         (1.25,(Yb+0.22,BH+0.43,18)),(1.50,(Ys-0.06,0.80,6)),(1.75,(Ys-0.04,0.79,4)),(2.00,(Ys,0.825,0))]
    ANK={'L':[(0.00,(Ys,0.068,0)),(0.22,(Ys,0.068,0)),(0.30,(Ys,0.075,-12)),(0.36,(Ys-0.02,0.158,-42)),(0.48,(Ys-0.22,0.62,-10)),(0.58,(Yb,T+0.06,5)),(0.62,(Yb,T,0)),(1.00,(Yb,T,0)),
              (1.50,(Yb,T,0)),(1.60,(Yb+0.12,T+0.07,-8)),(1.68,(FE+0.07,BH+0.17,-8)),(1.78,(Ys-0.02,0.17,-2)),(1.88,(Ys,0.075,4)),(2.00,(Ys,0.068,0))],
         'R':[(0.00,(Ys,0.068,0)),(0.22,(Ys,0.068,0)),(0.30,(Ys,0.075,-12)),(0.36,(Ys-0.02,0.158,-42)),(0.48,(Ys-0.22,0.62,-10)),(0.58,(Yb,T+0.06,5)),(0.62,(Yb,T,0)),(1.00,(Yb,T,0)),
              (1.08,(Yb+0.10,T+0.07,-8)),(1.20,(FE+0.08,BH+0.17,-10)),(1.38,(Ys,0.10,6)),(1.50,(Ys,0.068,0)),(2.00,(Ys,0.068,0))]}
    ARM=[(0.00,0),(0.22,-50),(0.36,115),(0.48,95),(0.62,70),(0.74,58),(1.00,8),(1.25,22),(1.50,12),(2.00,0)]
    def pose(p):
        reset(); py,pz,pt=_cr(PEL,p); rot('pelvis',R(pt),'X'); move('pelvis',(0,py,pz)); rot('neck',R(-0.5*pt),'X'); g={}
        for sgn,s in ((1,'L'),(-1,'R')):
            ay,az,phi=_cr(ANK[s],p); leg(s,sgn,(sgn*0.12,ay,az),(sgn*0.15,-1,0.15),_foot_vec(sgn,phi))
        th=R(_cr(ARM,p))
        for sgn,s in ((1,'L'),(-1,'R')):
            sh=PB['upper'+s].head.copy(); a=Vector((sgn*OPT.get('bj_ax',0.15),-math.sin(th),-math.cos(th))).normalized()      # hands clear of the thighs
            g[s]=arm(s,sgn,sh+a*0.54,(sgn*0.4,1,-0.2),Vector((-sgn,0,0)),grab=False)
        return dict(g=g)
    return dict(F=0.0,pose=pose,update=lambda st_,p:None,cam=((3.30,Y0-1.05,1.30),(0.0,Y0-0.35,0.95),32))
